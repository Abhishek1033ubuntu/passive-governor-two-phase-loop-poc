"""
spool_gain_tuning.py
Proportional gain sweep (2.5 to 45.0) for the passive pressure-balanced
spool governor evaluated against a ±10% design tolerance target.

Author: Abhishek Singh
ORCID: https://orcid.org/0009-0004-6913-096X
GitHub: https://github.com/Abhishek1033ubuntu
License: MIT (Copyright (c) 2026 Abhishek Singh)
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import least_squares

N = 4
m_dot_total = 1.0
q_flux = np.array([0.7, 1.0, 1.1, 1.4])
A0 = 1e-4

coatings = {
    "a-C:H:SiO DLC": {"foul_rate": 0.012, "stiction": 0.015},
    "F-SiO2 SolGel": {"foul_rate": 0.03,  "stiction": 0.06},
}

def two_phase_dp(m_i, q_i):
    x_exit = np.clip(0.08 + 0.12 * q_i / (m_i + 0.04), 0.05, 0.98)
    dp_single = 80.0 * (m_i ** 2)
    dp_2phi   = 110.0 * (m_i ** 1.2) * (x_exit ** 1.6)
    dp_grav   = 8.0 * np.exp(-6.0 * m_i) * q_i
    return dp_single + dp_2phi + dp_grav

def solve_spool_gain(gain, coating_name="a-C:H:SiO DLC", t_years=5.0, K_ctrl=45.0):
    c = coatings[coating_name]
    foul_vec = np.clip(c["foul_rate"] * t_years * (q_flux ** 1.5), 0.0, 0.65)
    A_eff_vec = A0 * (1.0 - foul_vec) ** 2

    def residuals(vars):
        m = vars[:N]
        dP_common = vars[N]
        res = np.zeros(N + 1)
        for i in range(N):
            dp_core = two_phase_dp(m[i], q_flux[i])
            trim = np.clip(1.0 + gain * (m[i] - m_dot_total / N) - c["stiction"], 0.15, 3.5)
            dp_ctrl = K_ctrl * (m[i] ** 2) * ((A0 / A_eff_vec[i]) ** 2) * trim
            res[i] = (dp_core + dp_ctrl) - dP_common
        res[N] = np.sum(m) - m_dot_total
        return res

    x0 = np.array([m_dot_total / N] * N + [30.0])
    bounds = (np.array([0.05] * N + [1.0]), np.array([0.85] * N + [2000.0]))
    sol = least_squares(residuals, x0, bounds=bounds)
    return sol.x[:N]

def main():
    gains = np.linspace(2.5, 45.0, 40)
    spreads_dlc = []
    spreads_fsol = []

    for g in gains:
        m_dlc = solve_spool_gain(g, "a-C:H:SiO DLC", t_years=5.0)
        m_fsol = solve_spool_gain(g, "F-SiO2 SolGel", t_years=5.0)
        spreads_dlc.append((np.max(m_dlc) - np.min(m_dlc)) / (m_dot_total / N) * 100)
        spreads_fsol.append((np.max(m_fsol) - np.min(m_fsol)) / (m_dot_total / N) * 100)

    hits = [g for g, s in zip(gains, spreads_dlc) if s <= 10.0]
    opt_gain = hits[0] if hits else gains[-1]
    print(f"Minimum Spool Gain for <=10% Spread at Year 5 (a-C:H:SiO DLC): {opt_gain:.1f}")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 4.8))

    ax1.plot(gains, spreads_dlc, color="tab:green", linewidth=2.2, label="Spool + a-C:H:SiO DLC (Year 5)")
    ax1.plot(gains, spreads_fsol, color="tab:blue", linestyle="-.", linewidth=2.2, label="Spool + F-SiO2 Sol-Gel (Year 5)")
    ax1.axhline(10.0, color="gray", linestyle="--", linewidth=1.2, label="±10% Design Tolerance")
    if hits:
        ax1.axvline(opt_gain, color="tab:green", linestyle=":", linewidth=1.2, label=f"Target Gain = {opt_gain:.1f}")
    ax1.set_title("Year-5 Flow Spread vs. Spool Proportional Gain")
    ax1.set_xlabel("Spool Proportional Gain (trim / [kg/s])")
    ax1.set_ylabel("Peak-to-Valley Flow Spread [%]")
    ax1.grid(True, alpha=0.3)
    ax1.legend(fontsize=8.5)

    years = np.linspace(0, 5, 26)
    spreads_low_g = [
        (np.max(solve_spool_gain(2.5, "a-C:H:SiO DLC", t)) - np.min(solve_spool_gain(2.5, "a-C:H:SiO DLC", t))) / 0.25 * 100
        for t in years
    ]
    spreads_opt_g = [
        (np.max(solve_spool_gain(opt_gain, "a-C:H:SiO DLC", t)) - np.min(solve_spool_gain(opt_gain, "a-C:H:SiO DLC", t))) / 0.25 * 100
        for t in years
    ]

    ax2.plot(years, spreads_low_g, color="tab:orange", linestyle="--", linewidth=2, label="Gain = 2.5 (Initial Baseline)")
    ax2.plot(years, spreads_opt_g, color="tab:green", linewidth=2.2, label=f"Gain = {opt_gain:.1f} (Tuned Spool)")
    ax2.axhline(10.0, color="gray", linestyle="--", linewidth=1.2, label="±10% Design Tolerance")
    ax2.set_title("0–5 Year Flow Imbalance: Baseline vs. Tuned Spool")
    ax2.set_xlabel("Operating Time [Years]")
    ax2.set_ylabel("Peak-to-Valley Flow Spread [%]")
    ax2.grid(True, alpha=0.3)
    ax2.legend(fontsize=8.5)

    plt.tight_layout()
    out_path = Path(__file__).resolve().parent.parent / "docs" / "spool_gain_sweep.png"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out_path}")

if __name__ == "__main__":
    main()
