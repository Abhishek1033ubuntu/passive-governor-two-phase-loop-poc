# Contributing to `passive-governor-two-phase-loop-poc`

Thank you for your interest in contributing to this proof-of-concept simulation repository.

## Reproducibility

To reproduce the figures in `docs/`:

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   
   ```

2. Run each simulation script from the repository root:

   ```bash
   python scripts/parallel_loop_solver.py
   python scripts/spool_gain_tuning.py
   python scripts/dynamic_surge_transient.py
   python scripts/multiphysics_coupled_check.py
   ```


3. Generated plots are saved directly into `docs/`.

## How to Contribute

* **Bug Reports & Solver Issues:** Open an issue describing the parameter set, Python version, and observed output or traceback.
* **Model Extensions:** Pull requests extending the solver (e.g., variable channel count N, refrigerant-specific correlations from REFPROP, or thermal-transient coupling) are welcome. Keep scripts standalone and compatible with Google Colab.
* **Documentation:** Please use standard GitHub Markdown and HTML `<sub>`/`<sup>` tags rather than MathJax/LaTeX syntax so files render consistently across GitHub and Zenodo.

## Intellectual Property & Attribution

All contributions are submitted under the repository's **MIT License**. Copyright (c) 2026 Abhishek Singh. For extended references or licensing inquiries, see [`docs/REFERENCES.md`](https://www.google.com/search?q=docs/REFERENCES.md).
