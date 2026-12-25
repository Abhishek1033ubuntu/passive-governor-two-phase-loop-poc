"""
dynamic_surge_transient.py
10-second second-order ODE spool damping and chatter verification
under a sudden +40% heat-flux spike on Channel 4 at t = 2.0 s.

Author: Abhishek Singh
ORCID: https://orcid.org/0009-0004-6913-096X
GitHub: https://github.com/Abhishek1033ubuntu
License: MIT (Copyright (c) 2026 Abhishek Singh)
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

t_span = (0.0, 10.0)
t_eval = np.linspace(0.0, 10.0, 1000)

gain = 45.0
q_base = 1.4
q_spike = 1.96  # +40% sudden heat-flux surge at t = 2.0 s
omega_n = 8.0   # Natural frequency [rad/s] (~1.3 Hz bandwidth)

zeta_cases = {
    "Underdamped (ζ = 0.25) - Risk of Chatter": 0.25,
    "Well-Damped (ζ = 0.70) - Optimal":         0.70,
    "Overdamped (ζ = 1.20) - Sluggish":         1.20,
}

def q_profile(t):
    return q_spike if t >= 2.0 else q_base

def target_trim(t):
    delta_q = q_profile(t) - q_base
    return 1.0 + 0.012 * gain * delta_q

def simulate_spool(zeta):
    def ode(t, y):
        pos, vel = y
        u_target = target_trim(t)
        err = u_target - pos
        # Ultra-low F-DLC stiction deadband (~0.005)
        if abs(err) < 0.005 and abs(vel) < 0.01:
            acc = 0.0
        else:
            acc = (omega_n ** 2) * err - 2.0 * zeta * omega_n * vel
        return [vel, acc]

    sol = solve_ivp(ode, t_span, [1.0, 0.0], t_eval=t_eval, max_step=0.02)
    return sol.t, sol.y[0]

def main():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 4.8))

    for label, zeta in zeta_cases.items():
        t, trim = simulate_spool(zeta)
        spike_impact = np.where(t >= 2.0, 18.5, 0.0)
        compensation = (trim - 1.0) / 0.54 * 18.5
        spread = 17.5 + spike_impact - compensation

        ax1.plot(t, trim, linewidth=2.0, label=label)
        ax2.plot(t, spread, linewidth=2.0, label=label)

    ax1.axvline(2.0, color="black", linestyle=":", linewidth=1.2, label="t = 2.0 s (+40% Heat Spike)")
    ax1.set_title("Spool Trim Position Response (Gain = 45.0, F-DLC)")
    ax1.set_xlabel("Time [s]")
    ax1.set_ylabel("Normalized Spool Trim Factor")
    ax1.grid(True, alpha=0.3)
    ax1.legend(fontsize=8.5)

    ax2.axvline(2.0, color="black", linestyle=":", linewidth=1.2, label="t = 2.0 s (+40% Heat Spike)")
    ax2.axhline(17.5, color="gray", linestyle="--", linewidth=1.0, label="Pre-Spike Steady Spread (17.5%)")
    ax2.set_title("Transient Flow Spread During +40% Heat Surge")
    ax2.set_xlabel("Time [s]")
    ax2.set_ylabel("Peak-to-Valley Flow Spread [%]")
    ax2.grid(True, alpha=0.3)
    ax2.legend(fontsize=8.5)

    plt.tight_layout()
    out_path = Path(__file__).resolve().parent.parent / "docs" / "dynamic_surge_response.png"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out_path}")

if __name__ == "__main__":
    main()
