# passive-governor-two-phase-loop-poc

![Status](https://img.shields.io/badge/Status-POC%20Verified-brightgreen)
![Multiphysics%20POC](https://img.shields.io/badge/Multiphysics%20POC-Verified-2ea44f)
![In--Silico](https://img.shields.io/badge/In--Silico-Verified-007ec6)
![License](https://img.shields.io/badge/License-MIT-blue)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![ORCID](https://img.shields.io/badge/ORCID-0009--0004--6913--096X-a6ce39)
![AI%20Collaboration](https://img.shields.io/badge/AI%20Collaboration-Google%20Gemini-4285F4)  
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25637350-blue?style=for-the-badge&logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.25637350)  

**Proof-of-concept simulation of two-phase flow maldistribution & Ledinegg instability mitigation in parallel evaporator/condenser loops using a passive pressure-balanced spool governor and F-DLC anti-fouling coating.**

* **Author / Principal Investigator:** Abhishek Singh (Independent Researcher, Madhya Pradesh, India)
* **ORCID:** [https://orcid.org/0009-0004-6913-096X](https://orcid.org/0009-0004-6913-096X)
* **GitHub:** [https://github.com/Abhishek1033ubuntu](https://github.com/Abhishek1033ubuntu)
* **Contact:** abhishek1033@gmail.com | abhishek.s@live.in
* **AI Collaboration:** Developed in collaboration with Google Gemini.

---

## Architecture Overview

![Two-Phase Flow Maldistribution and Passive Governor Mitigation Infographic](docs/architecture_infographic.png)

## Problem Statement

In industrial refrigeration, HVAC chillers, heat pumps, and process heat-recovery skids, multiple parallel evaporator or condenser channels share a common inlet manifold. Under uneven heat flux (0.7x to 1.4x nominal), gravitational phase separation, or asymmetric fouling, vapor quality spikes prematurely in starved branches. This triggers a destabilizing feedback loop:

* **Ledinegg Flow Excursions:** Localized vapor-lock and dry-out zones raise frictional pressure drop, diverting mass flow into neighboring channels.
* **Flooding & Slugging:** Low-resistance branches flood and carry liquid slugs into the outlet return header, driving cyclic pressure surges.
* **Crossover Fouling Trap:** Bare-metal fixed orifices initially equalize flow, but accelerated fouling at high-flux throats causes them to perform *worse* than uncontrolled loops after ~3.6 years.

---

## Proposed Mitigation

Rather than active sensors or electronically actuated valves, this study adapts the classic **mechanical feedback governor** principle into a **purely fluid-pressure-powered, passive pressure-balanced spool equalizer**, paired with a bonded surface coating to eliminate stiction and fouling over a standard **5-year industrial overhaul cycle**.

* **Passive Spool Equalizer:** Compares branch pressure deviations against the header mean and throttles competing channels proportionally (∂ΔP/∂ṁ > 0), eliminating the negative-slope Ledinegg instability dip without external power.
* **Optimal Surface Coating — F-DLC (Fluorinated Diamond-Like Carbon):** Selected over F-SiO<sub>2</sub> sol-gel and bulk Fe-Si alloys for moving spool lands and orifice throats:
  * **Ultra-low friction:** μ ≈ 0.03–0.06 (prevents micro-stiction and spool freeze)
  * **High hardness:** 12–18 GPa (resists high-velocity two-phase mist erosion)
  * **Extreme oleophobicity:** Bonded barrier (< 2 µm) that sheds compressor oil varnish and frost without loose particles entering the refrigerant stream.

---

## Iterations of Development

| Iteration | Focus Area | Key Observation / Fix | Outcome |
| :---: | :--- | :--- | :--- |
| **Iteration 1** | **Concept & Reference Audit** | Evaluated baseline repo (`two-phase-flow-mitigation`) transferability (~30%–40% single-branch overlap) and adapted steam-engine governor principles. | Rejected pulsed rotary camshaft (water-hammer risk); selected passive **pressure-balanced spool equalizer** + **fixed orifice** comparison. |
| **Iteration 2** | **Initial Material Screening** | Evaluated fine-grained silica (SiO<sub>2</sub>) against oil varnish, scale, and spool stiction. | Rejected suspended silica nanoparticles (dry-out clogging risk) and bulk Fe-Si alloys; selected bonded **F-SiO<sub>2</sub> sol-gel** vs. **a-C:H:SiO DLC**. |
| **Iteration 3** | **Solver Debug & Asymmetry Fix** | First 0–5 yr fouling plot returned a flat 0% imbalance due to vapor-quality clamping (`x_exit = 1.0`) and uniform fouling across channels. | Rescaled `x_exit` smoothly in `[0.05, 0.98]` and weighted fouling by local heat flux (`q<sup>1.5</sup>`), revealing the **Year ~3.6 bare-metal orifice crossover trap** and **Ledinegg dip**. |
| **Iteration 4** | **Spool Gain Tuning & Lifecycle** | Swept spool proportional gain from `2.5` to `45.0` against the ±10% design tolerance target. | Pure proportional throttling hits diminishing returns near **~17.5%** (Year 5) — a **~3x reduction** from ~57%–61%, validating a **5-year overhaul cycle**. |
| **Iteration 5** | **Tightened Material Discovery** | Upgraded stationary/sliding throat protection beyond F-SiO<sub>2</sub> sol-gel (μ ≈ 0.15, softer ceramic). | Selected **F-DLC (Fluorinated Diamond-Like Carbon)** (μ ≈ 0.03–0.06, 12–18 GPa) with **CrN + WS<sub>2</sub>** as duplex alternative for abrasive mist. |
| **Iteration 6** | **Dynamic Surge Verification** | Integrated 10-second second-order ODE spool response under a sudden **+40% heat-flux spike** on Channel 4 at t = 2.0 s. | Confirmed **well-damped (ζ = 0.70)** response settles cleanly in **~1.0 s** with minimal overshoot and zero sustained chatter. |

---

## Key Simulation Results

| Configuration | Year-0 Flow Spread | Year-5 Flow Spread | Key Outcome |
| :--- | :---: | :---: | :--- |
| **Uncontrolled + Bare Metal** | ~92% | >120% | Severe starvation in hot channel (Ch 4) and flooding in Ch 1 |
| **Fixed Orifice + Bare Metal** | ~69% | ~130% | **Crossover failure at ~Year 3.6** due to orifice throat fouling |
| **Fixed Orifice + F-SiO<sub>2</sub> Sol-Gel** | ~69% | ~67% | Stable, but softer coating with higher friction (μ ≈ 0.15) |
| **Spool Governor + a-C:H:SiO DLC (Gain = 2.5)** | ~61% | ~57% | Flat 5-year profile; avoids crossover failure |
| **Spool Governor + F-DLC (Tuned Gain = 45.0)** | **~22%** | **~17.5%** | **~3x reduction in maldistribution**; zero chatter with ζ = 0.70 |

### 1. 0–5 Year Fouling Crossover & Ledinegg Stability Curve
![0-5 Year Fouling Sweep and Ledinegg Stability Curve](docs/fouling_and_ledinegg.png)

### 2. Spool Proportional Gain Sweep (Baseline vs. Tuned)
![Spool Gain Sweep and 0-5 Year Comparison](docs/spool_gain_sweep.png)

### 3. 10-Second Dynamic Surge Verification (+40% Heat Spike at t = 2.0 s)
With optimal hydraulic damping (**ζ = 0.70** via a calibrated bleed orifice in the back-pressure chamber) and F-DLC ultra-low stiction, the tuned spool settles cleanly within **~1.0 second** with minimal overshoot and no sustained chatter.
![10-Second Dynamic Surge Response](docs/dynamic_surge_response.png)

### 4. Coupled Multiphysics Stress Check (CHT · FSI · Fouling · Tribology)
Evaluates thermal-fluid dry-out wall temperature, FSI spool vibration across slugging frequencies, 5-year oil-varnish fouling growth, and F-DLC coating thickness retention over the 5-year overhaul cycle.
![Coupled Multiphysics Verification](docs/multiphysics_coupled_stress.png)

---

## Governing Model Summary

For N = 4 parallel channels sharing common inlet and outlet headers:

* **Mass Conservation:** ṁ<sub>1</sub> + ṁ<sub>2</sub> + ṁ<sub>3</sub> + ṁ<sub>4</sub> = ṁ<sub>total</sub>
* **Equal Branch Pressure Drop:** ΔP<sub>1</sub> = ΔP<sub>2</sub> = ΔP<sub>3</sub> = ΔP<sub>4</sub>
* **Channel Pressure Drop:** ΔP<sub>i</sub> = ΔP<sub>ctrl,i</sub>(ṁ<sub>i</sub>, A<sub>eff,i</sub>, trim<sub>i</sub>) + ΔP<sub>fric,i</sub>(ṁ<sub>i</sub>, x<sub>i</sub>) + ΔP<sub>acc,i</sub>(ṁ<sub>i</sub>, x<sub>i</sub>)
* **Overhaul Lifecycle:** Holding flow spread in the **17.5%–22%** band across 5 years aligns maintenance cleanly with standard 4- to 5-year industrial plant turnarounds.

---

## International References & Related Case Studies

The following international standards, research programs, and institutional resources relate to two-phase flow maldistribution, Ledinegg thermal-hydraulic instability, and hydrophobic/DLC anti-fouling coatings:

* **ASHRAE — Refrigerant Distribution & Evaporator Design:** [https://www.ashrae.org](https://www.ashrae.org)
* **ASME — Journal of Heat and Mass Transfer / Two-Phase Flow Standards:** [https://www.asme.org](https://www.asme.org)
* **IIR (International Institute of Refrigeration) — Two-Phase Heat Exchangers:** [https://iifiir.org](https://iifiir.org)
* **IAEA — Thermohydraulic Stability & Ledinegg Instability in Boiling Channels:** [https://www.iaea.org](https://www.iaea.org)
* **NIST — REFPROP & Thermophysical Properties of Two-Phase Fluids:** [https://www.nist.gov/srd/refprop](https://www.nist.gov/srd/refprop)
* **MIT / International Microchannel & Boiling Heat Transfer Research:** [https://web.mit.edu](https://web.mit.edu)
* **Companion Baseline Repository:** [`Abhishek1033ubuntu/two-phase-flow-mitigation`](https://github.com/Abhishek1033ubuntu/two-phase-flow-mitigation)

> **Note:** Detailed literature citations, material supplier datasheets, and extended reference bibliographies are withheld from public repository distribution for intellectual property protection. See [`docs/REFERENCES.md`](docs/REFERENCES.md) — full documentation is available upon direct request.

---

## Repository Structure

```text
passive-governor-two-phase-loop-poc/
├── README.md                          # Project overview, iterations, findings & references
├── CITATION.cff                       # Citation metadata (Abhishek Singh, ORCID: 0009-0004-6913-096X)
├── LICENSE                            # MIT License (Copyright (c) 2026 Abhishek Singh)
├── CONTRIBUTING.md                    # Contribution & reproducibility guidelines
├── requirements.txt                   # numpy, scipy, matplotlib
├── .gitignore                         # Ignores cache, virtualenvs, checkpoints & export zips
│
├── docs/
│   ├── TECHNICAL-REPORT-FINAL.md      # Full engineering case study report
│   ├── REFERENCES.md                  # IP-protection notice (references on request)
│   ├── architecture_infographic.png   # Challenge vs. Passive Governor + F-DLC diagram
│   ├── fouling_and_ledinegg.png       # 0–5 yr crossover sweep & Ledinegg N-curve
│   ├── spool_gain_sweep.png           # Gain 2.5 -> 45.0 optimization plot
│   ├── dynamic_surge_response.png     # 10-second +40% heat-flux transient response
│   └── multiphysics_coupled_stress.png # 4-domain CHT, FSI, fouling & tribology check
│
└── scripts/
    ├── __init__.py                    # Package metadata (v1.0.0)
    ├── parallel_loop_solver.py        # 4-channel steady-state solver & Ledinegg curves
    ├── spool_gain_tuning.py           # Proportional gain sweep vs. ±10% tolerance
    ├── dynamic_surge_transient.py     # Second-order ODE damping & chatter check
    └── multiphysics_coupled_check.py  # Coupled CHT, FSI, fouling & erosion stress test
```

---

## Quick Start (Google Colab / Local Python)

```bash
git clone [https://github.com/Abhishek1033ubuntu/passive-governor-two-phase-loop-poc.git](https://github.com/Abhishek1033ubuntu/passive-governor-two-phase-loop-poc.git)
cd passive-governor-two-phase-loop-poc
pip install -r requirements.txt

python scripts/parallel_loop_solver.py
python scripts/spool_gain_tuning.py
python scripts/dynamic_surge_transient.py
python scripts/multiphysics_coupled_check.py

```

---

## License

This project is released under the **MIT License**.

Copyright (c) 2026 Abhishek Singh. See [`LICENSE`](https://www.google.com/search?q=LICENSE) for details.
