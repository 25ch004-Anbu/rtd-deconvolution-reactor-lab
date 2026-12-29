# `B-03` — Residence Time Distribution (RTD) Deconvolution & Non-Ideal Reactor Diagnostic Tool

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Reaction Engineering & Reactors | **Tier:** Intermediate | **Priority Score:** 7.66/10 (Rank #49)  
> **Contribution Class:** `Standard Implementation` | **Data Provenance:** `synthetic_pulse_tracer`

## Engineering Problem
Real reactors suffer channeling, bypassing, dead zones, and stagnant pockets; assuming ideal PFR/CSTR mispredicts conversion by 15–40%, yet tracer pulses in lab/plant data are noisy and non-ideal (not perfect Dirac deltas).

## Scope & Implementation Summary
Residence Time Distribution (RTD) E(t)/F(t) analysis, mean/variance/skewness moments, Tanks-in-Series (N) and Dispersion (Pe) model fitting, and segregated-flow vs max-mixedness conversion bounds.

## Mathematical Model & Governing Equations
- RTD normalization: $E(t) = \frac{C(t)}{\int_0^\infty C(t)\,dt},\ \bar{t}=\int_0^\infty tE(t)\,dt$
- Tanks-in-Series: $N = \frac{\bar{t}^2}{\sigma^2}$, Dispersion (open-closed): $\frac{\sigma^2}{\bar{t}^2} = \frac{2}{Pe} - \frac{2}{Pe^2}(1 - e^{-Pe})$

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/rtd-deconvolution-reactor-lab.git
cd rtd-deconvolution-reactor-lab
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m rtd_lab.cli --out-dir results
```

## Repository Layout
```text
rtd-deconvolution-reactor-lab/
├── src/rtd_lab/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- Levenspiel, O. (1999). *Chemical Reaction Engineering* (3rd ed.). Wiley.

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/rtd-deconvolution-reactor-lab`.
