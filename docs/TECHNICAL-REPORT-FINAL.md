# Technical Report: Two-Phase Flow Maldistribution & Passive Governor Mitigation

**Repository:** `passive-governor-two-phase-loop-poc`  
**Author / Principal Investigator:** Abhishek Singh (Independent Researcher, Madhya Pradesh, India)  
**ORCID:** https://orcid.org/0009-0004-6913-096X  
**GitHub:** https://github.com/Abhishek1033ubuntu  
**Contact:** abhishek1033@gmail.com | abhishek.s@live.in  
**License:** MIT License — Copyright (c) 2026 Abhishek Singh  

---

## 1. Executive Summary

This proof-of-concept study investigates **two-phase flow maldistribution, Ledinegg flow excursions, and fouling-induced instability** across a 4-channel parallel evaporator/condenser loop subjected to asymmetric heat flux (`0.7x` to `1.4x` nominal).

Key outcomes:
* **Uncontrolled + Bare Metal** loops begin at ~92% peak-to-valley flow spread and degrade past **120%** over 5 years.
* **Fixed Orifice + Bare Metal** creates a **crossover failure trap around Year 3.6**, eventually performing worse (~130%) than an uncontrolled loop due to accelerated fouling at hot orifice throats.
* **Passive Pressure-Balanced Spool Governor + F-DLC (Fluorinated Diamond-Like Carbon)** eliminates external sensors/actuators, reduces 0–5 year flow spread to **~17.5%–22%** (~3x reduction vs. baseline gain), and settles cleanly in **~1.0 second** during a sudden +40% heat-flux spike when damped at **ζ = 0.70**.

---

## 2. Passive Governor Architecture

Inspired by classical steam-engine feedback governors while avoiding pulsed rotary camshaft water-hammer risks, the proposed equalizer uses a **floating pressure-balanced spool** driven purely by differential fluid pressure (ΔP):

* **Mass Conservation:** ṁ<sub>1</sub> + ṁ<sub>2</sub> + ṁ<sub>3</sub> + ṁ<sub>4</sub> = ṁ<sub>total</sub>
* **Equal Branch Pressure Drop:** ΔP<sub>1</sub> = ΔP<sub>2</sub> = ΔP<sub>3</sub> = ΔP<sub>4</sub>
* **Stability Criterion:** Adding proportional control resistance steepens the channel pressure-drop curve (∂ΔP/∂ṁ > 0), removing the negative-slope Ledinegg instability region on high-flux branches.

---

## 3. Surface Material Screening & Discovery

Loose nanoparticle additives were rejected due to dry-out precipitation and orifice clogging risks. Bonded thin-film coatings (< 2–4 µm) were evaluated instead:

| Candidate Material | Friction (μ) | Hardness / Erosion | Verdict |
| :--- | :---: | :---: | :--- |
| **Bulk Fe-Si / Al-Si Alloy** | High | Moderate–High | Pruned (wettable, brittle, lowers heat transfer) |
| **F-SiO<sub>2</sub> Sol-Gel** | ~0.15 | Low–Moderate | Stationary orifice baseline only |
| **a-C:H:SiO (Si-DLC)** | ~0.05–0.08 | 15–22 GPa | Strong inert barrier for sliding spools |
| **F-DLC (Fluorinated DLC)** | **~0.03–0.06** | **12–18 GPa** | **Optimal overall** (lowest stiction + extreme oleophobicity) |
| **CrN + WS<sub>2</sub> Duplex** | ~0.03–0.05 | 25–30 GPa base | Alternative for abrasive mist impingement |

---

## 4. Gain Tuning & 5-Year Overhaul Lifecycle

Sweeping spool proportional gain from `2.5` to `45.0` demonstrated diminishing returns for pure proportional throttling near **~17.5%** at Year 5 (compared to ~57% at Gain = 2.5). Maintaining the loop within **17.5%–22%** across 5 years aligns cleanly with standard **4- to 5-year industrial plant turnaround overhauls**, avoiding unplanned mid-cycle shutdowns.

---

## 5. Dynamic Surge Verification

A 10-second second-order ODE simulation evaluated a sudden **+40% heat-flux spike** on Channel 4 (`q = 1.4x → 1.96x`) at `t = 2.0 s` with `Gain = 45.0` and F-DLC ultra-low stiction deadband (~0.005):
* **Underdamped (ζ = 0.25):** Noticeable overshoot and ringing/chatter.
* **Well-Damped (ζ = 0.70):** Optimal response; settles cleanly in **~1.0 s** with minimal overshoot.
* **Overdamped (ζ = 1.20):** Sluggish recovery with no overshoot.

---

## 6. Generated Figures

* `docs/fouling_and_ledinegg.png` — 0–5 yr crossover sweep & Ledinegg stability curve.
* `docs/spool_gain_sweep.png` — Proportional gain sweep (`2.5` → `45.0`) vs. ±10% tolerance.
* `docs/dynamic_surge_response.png` — 10-second +40% heat-flux transient & damping check.
