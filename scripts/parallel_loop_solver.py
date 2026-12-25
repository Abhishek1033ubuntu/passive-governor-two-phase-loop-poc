"""
parallel_loop_solver.py
4-channel parallel evaporator/condenser steady-state solver,
0-5 year fouling crossover sweep, and Ledinegg stability curve generator.

Author: Abhishek Singh
ORCID: https://orcid.org/0009-0004-6913-096X
GitHub: https://github.com/Abhishek1033ubuntu
License: MIT (Copyright (c) 2026 Abhishek Singh)
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import least_squares

# --- System Parameters ---
N = 4
m_dot_total = 1.0
q_flux = np.array([0.7, 1.0, 1.1, 1.4])  # Asymmetric heat flux multipliers
A0 = 1e-4

coatings = {
    "Bare Metal":    {"foul_rate": 0.09,  "stiction": 0.12},
    "F-SiO2 SolGel": {"foul_rate": 0.03,  "stiction": 0.06},
    "a-C:H:SiO DLC": {"foul_rate": 0.012, "stiction": 0.015},
}

def two_phase_dp(m_i, q_i):
    """Realistic N-shaped Ledinegg pressure drop curve (kPa-equiv)."""
    x_exit = np.clip(0.08 + 0.12 * q_i / (m_i + 0.04), 0.05, 0.98)
    dp_single = 80.0 * (m_i ** 2)
    dp_2phi   = 110.0 * (m_i ** 1.2) * (x_exit ** 1.6)
    dp_grav   = 8.0 * np.exp(-6.0 * m_i) * q_i
    return dp_single + dp_2phi + dp_grav

def solve_loop(mode, coating_name, t_years):
    c = coatings[coating_name]
    # Fouling scales with local heat flux (hot channels clog faster)
    foul_vec = np.clip(c["foul_rate"] * t_years * (q_flux ** 1.5), 0.0, 0.65)
    A_eff_vec = A0 * (1.0 - foul_vec) ** 2

    def residuals(vars):
        m = vars[:N]
        dP_common = vars[N]
        res = np.zeros(N + 1)
        for i in range(N):
            dp_core = two_phase_dp(m[i], q_flux[i])
            if mode == "Uncontrolled":
                dp_ctrl = 12.0 * (m[i] ** 2) * ((A0 / A_eff_vec[i]) ** 2 - 1.0)
            elif mode == "Fixed Orifice":
                dp_ctrl = 45.0 * (m[i] ** 2) * ((A0 / A_eff_vec[i]) ** 2)
            elif mode == "Spool Governor":
                trim = np.clip(1.0 + 2.5 * (m[i] - m_dot_total / N) - c["stiction"], 0.35, 1.8)
                dp_ctrl = 45.0 * (m[i] ** 2) * ((A0 / A_eff_vec[i]) ** 2) * trim
            res[i] = (dp_core + dp_ctrl) - dP_common
        res[N] = np.sum(m) - m_dot_total
        return res

    x0 = np.array([m_dot_total / N] * N + [30.0])
    bounds = (np.array([0.05] * N + [1.0]), np.array([0.85] * N + [1500.0]))
    sol = least_squares(residuals, x0, bounds=bounds)
    return sol.x[:N]

def main():
    years = np.linspace(0, 5, 26)
    configs = [
        ("Uncontrolled", "Bare Metal", "tab:red", "--"),
        ("Fixed Orifice", "Bare Metal", "tab:orange", ":"),
        ("Fixed Orifice", "F-SiO2 SolGel", "tab:blue", "-."),
        ("Spool Governor", "a-C:H:SiO DLC", "tab:green", "-"),
    ]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

    for mode, coat, color, ls in configs:
        spreads = []
        for t in years:
            flows = solve_loop(mode, coat, t_years=t)
            imbalance = (np.max(flows) - np.min(flows)) / (m_dot_total / N) * 100
            spreads.append(imbalance)
        ax1.plot(years, spreads, label=f"{mode} + {coat}", color=color, linestyle=ls, linewidth=2.2)

    ax1.axhline(10.0, color="gray", linestyle="--", linewidth=1, label="±10% Design Tolerance")
    ax1.set_title("0–5 Year Flow Imbalance vs. Fouling Time")
    ax1.set_xlabel("Operating Time [Years]")
    ax1.set_ylabel("Peak-to-Valley Flow Spread [%]")
    ax1.grid(True, alpha=0.3)
    ax1.legend(fontsize=8.5)

    m_range = np.linspace(0.05, 0.55, 200)
    q_hot = 1.4
    dp_uncontrolled = [two_phase_dp(m, q_hot) for m in m_range]
    dp_fixed_orifice = [two_phase_dp(m, q_hot) + 45.0 * (m ** 2) for m in m_range]
    dp_spool_gov = [
        two_phase_dp(m, q_hot) + 45.0 * (m ** 2) * np.clip(1.0 + 2.5 * (m - 0.25) - 0.015, 0.35, 1.8)
        for m in m_range
    ]

    ax2.plot(m_range, dp_uncontrolled, label="Uncontrolled Core (Ledinegg Dip)", color="tab:red", linestyle="--", linewidth=2.2)
    ax2.plot(m_range, dp_fixed_orifice, label="Core + Fixed Orifice (Clean)", color="tab:blue", linestyle="-.", linewidth=2.2)
    ax2.plot(m_range, dp_spool_gov, label="Core + Passive Spool Governor", color="tab:green", linewidth=2.2)
    ax2.axvline(0.25, color="black", linestyle=":", linewidth=1, label="Nominal Flow (0.25 kg/s)")

    ax2.set_title("Ledinegg Stability Curve (High-Flux Ch 4, q=1.4x)")
    ax2.set_xlabel("Channel Mass Flow Rate [kg/s]")
    ax2.set_ylabel("Total Channel Pressure Drop [kPa-equiv]")
    ax2.grid(True, alpha=0.3)
    ax2.legend(fontsize=8.5)

    plt.tight_layout()
    out_path = Path(__file__).resolve().parent.parent / "docs" / "fouling_and_ledinegg.png"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out_path}")

if __name__ == "__main__":
    main()
