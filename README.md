# How Much Biological Detail Does a Neuron Model Need?

**Course:** Introduction to Neural and Cognitive Modelling (INCM)  
**Institution:** International Institute of Information Technology Hyderabad (IIIT Hyderabad)  
**Repository:** `Patel-Princy/INCM_project` · **Submission branch:** `submission-final` *(branched from `disclosure-draft`; `main` preserved unchanged)*

---

## A. Project Overview

**Central Research Question:**
> *How much biological detail does a neuron model need to reproduce a real neuron's electrophysiological behaviour, and which behaviours are preserved or lost when a detailed conductance-based model is reduced to a FitzHugh–Nagumo (FHN) model?*

This study conducts an out-of-sample, three-way empirical comparison across four layer-defined spiny excitatory neuronal representatives from mouse primary visual cortex (`VISp`, Layers 4, 2/3, 5, and 6a; $n = 1$ per layer) in the Allen Cell Types Database. Somatic current-clamp recordings are compared against:
1. **Frozen detailed perisomatic multi-compartment models** simulated in NEURON (passive leak plus up to seven active conductances: $\mathrm{Na}_v$, $K_v$, $\mathrm{K_v3.1}$, $K_{\mathrm{slow}}$, $I_A$, $I_h$, and $\mathrm{Ca}$).
2. **Calibrated dimensional 8-parameter FitzHugh–Nagumo (FHN) models** integrated with 4th-order Runge–Kutta (RK4) and fitted on a single calibration sweep per population.

Understanding which neurocomputational properties survive planar reduction and which require higher-dimensional dynamics clarifies when simplified phenomenological models are appropriate for threshold screening and network simulation versus when biophysical or multi-timescale adaptive models are necessary.

---

## B. Research Methodology

- **Dataset & Source:** Adult mouse `VISp` whole-cell patch-clamp recordings (`200 kHz` sampling, $34^\circ\text{C}$, Long Square `COARSE` and `FINEST` protocols) and published perisomatic models from the [Allen Cell Types Database](https://celltypes.brain-map.org/).
- **Selected Populations ($n = 1$ primary specimen per layer; `dendrite-only` reconstructions, no long-range axonal tracing):**

| Pop | Layer | Specimen ID | Model ID | Cre Line | Confidence / Notes | Calibration Sweep |
| :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **A** | L4 | `484564503` | `485591776` | `Rorb-IRES2-Cre` | `PROBABLE` (`Rorb` spans L4/L5a; morphological subtype unresolved) | Sweep 49 (`+370 pA`) |
| **B** | L2/3 | `318808427` | `473863035` | `Nr5a1-Cre` | `LAYER-ONLY` (`Nr5a1` is canonically L4-enriched; atlas-registered `VISp2/3`) | Sweep 40 (`+190 pA`) |
| **C** | L5 | `471129934` | `480624414` | `Rbp4-Cre_KL100` | `PROBABLE` (pan-L5 IT/PT driver; no projection class assigned) | Sweep 51 (`+410 pA`) |
| **D** | L6a | `471786879` | `480632594` | `Ntsr1-Cre_GN220` | `PROBABLE` (CT-selective at population level; no projection class assigned) | Sweep 42 (`+250 pA`) |

- **Data Split & Held-Out Isolation:** One `COARSE` sweep per population was used for calibration; **109 held-out sweeps** (A: 31, B: 18, C: 34, D: 26; 97 unique specimen–amplitude pairs; 102 unique specimen/protocol-family/amplitude conditions) were evaluated out-of-sample with frozen parameters.
- **Two Separate FHN Pipelines (Do Not Conflate):**
  1. **Main Study Dimensional RK4 FHN** (`src/models/fitzhugh_nagumo.py`, `src/calibration/fhn_calibration.py`): 8 physical parameters ($C_m, g_L, V_{\mathrm{rest}}, V_{\mathrm{th}}, V_{\mathrm{peak}}, k_v, \tau_w, a_w$) integrated with RK4 ($\Delta t = 0.025\text{ ms}$) across all 4 populations (109 held-out sweeps). Source of all main-study benchmarks.
  2. **Student Exploratory Forward-Euler FHN** (`data_loader.py`, `fhn_simulation.py`, `evaluate_models.py`): Standard dimensionless 2-variable FHN ($\mathrm{d}v/\mathrm{d}t = v - v^3/3 - w + I$, $\mathrm{d}w/\mathrm{d}t = \epsilon(v + a - bw)$, $a = 0.7, b = 0.8$) integrated with forward Euler ($\Delta t = 0.05\text{ ms}$) on L2/3 (`318808427`) and L5 (`471129934`) only.
- **Evaluation Metrics:** Binary spike detection (Sensitivity, Specificity), absolute spike-count error, first-spike latency error, step RMSE (`1020–2020 ms`), overall RMSE, Pearson $r$, $R^2$, and inter-spike-interval (ISI) adaptation ratios.

---

## C. Key Findings

Across **109 held-out sweeps**, biological recordings fired in **40 sweeps** (69 silent); detailed models fired in **24 sweeps** (**60.0% sensitivity**, **100.0% specificity**, 0 FP, 16 FN); dimensional FHN fired in **44 sweeps** (**92.5% sensitivity**, **89.9% specificity**, 37 TP, 7 FP, 3 FN, 62 TN).

### Population-Wise Held-Out Summary (`results/phase4c/population_summary.csv`)

| Pop (Layer) | Sweeps | Spiking (Rec / Det / FHN) | Det Step RMSE (mV) | FHN Step RMSE (mV) | Det Ovr RMSE (mV) | FHN Ovr RMSE (mV) | Det Mean $r$ | FHN Mean $r$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A (L4)** | 31 | 11 / 4 / 15 | 8.30 | 22.10 | 12.73 | 8.24 | 0.8036 | 0.8352 |
| **B (L2/3)** | 18 | 8 / 6 / 6 | 7.61 | 23.73 | 4.04 | 11.97 | 0.9570 | 0.8960 |
| **C (L5)** | 34 | 11 / 4 / 12 | 4.15 | 12.36 | 4.73 | 4.81 | 0.9610 | 0.8775 |
| **D (L6a)** | 26 | 10 / 10 / 11 | 5.89 | 23.56 | 2.23 | 9.03 | 0.9699 | 0.8889 |

### Preserved vs. Lost Behaviours

- **Preserved in Dimensional FHN:** Passive subthreshold response time course ($r^2 \ge 0.996$ on hyperpolarizing sweeps; $r^2 = 0.9249\text{--}0.9952$ on mutually subthreshold sweeps) and macroscopic threshold gating via a locally subcritical Hopf bifurcation ($l_1 > 0$) with numerical coexistence intervals $(I_{\mathrm{extinct}}, I_{H1})$: A `(214.16, 234.34) pA`, B `(146.72, 161.28) pA`, C `(360.03, 385.33) pA`, D `(215.92, 236.27) pA`.
- **Lost or Constrained in Dimensional FHN:**
  - **Steady-state subthreshold gain:** Calibrated to $10\text{ ms}$ test-pulse apparent $R_{\mathrm{in}}$, under-predicting $1000\text{ ms}$ steady-state deflections by $\sim 3\times$.
  - **Sustained spike-frequency adaptation (SFA):** Biological cells adapted across all 23 qualifying multi-cycle sweeps (median ISI expansion $1.97\times\text{--}3.45\times$, max $11.27\times$ in Pop C), whereas FHN limit cycles became stationary within $\le 2$ cycles.
  - **Action-potential waveform fidelity:** Broad cubic relaxation waves produced $12.36\text{--}23.73\text{ mV}$ step RMSE vs. $4.15\text{--}8.30\text{ mV}$ in detailed models.
  - **Hyperpolarization sag ($I_h$)** ($0.63\text{--}1.86\text{ mV}$ at $-110\text{ pA}$ in biology) and **Population D latency–rate decoupling** (matching $\ge 50\text{ ms}$ latency capped FHN at $\le 4$ spikes across 961 grid points).
- **Detailed Model Vulnerabilities:** Uncalibrated resting offset in Pop A (`+12.66 mV` on calibration sweep 49; `+13.10 mV` held-out 31-sweep mean; `13.25 mV` mean pre-stimulus RMSE, accounting for $92.3\%$ of overall MSE), `+60 pA` COARSE rheobase overestimation in Pops A and C, and overfiring at `+390–+430 pA` in Pop A where the biological cell ceased firing mid-step onto a `-46.8` to `-47.2 mV` plateau.

---

## D. Repository Structure

```text
INCM-Project/
├── README.md                          # Project overview, methodology, results, and guide
├── .gitignore                         # Excludes NWB/SWC/NPZ binaries, caches, logs, tmp/
├── requirements-student.txt           # Pinned dependencies for the 3-script student pipeline
├── build_manuscript.py                # Reproducible HTML/PDF builder for FINAL_RESEARCH_REPORT
├── data_loader.py                     # Student pipeline: NWB extraction (L2/3 & L5)
├── fhn_simulation.py                  # Student pipeline: dimensionless forward-Euler FHN
├── evaluate_models.py                 # Student pipeline: metrics & comparison figures
├── src/                               # Core research codebase (data_audit, models, calibration)
├── scripts/                           # Execution, evaluation, bifurcation, and audit scripts
├── tests/                             # Automated pytest suite (451 tests)
├── data/metadata/                     # Allen RMA inventory CSVs (raw NWB/SWC excluded)
├── docs/                              # Methodology, selection rationale, Stage 1 audit, disclosures
├── results/                           # Frozen Phase 0–5 CSVs, audit reports, figures, and final report
└── submission/ieee_paper/             # IEEE conference paper (.tex, .pdf, figures, QA)
```

---

## E. Installation and Environment

- **Verified Test Environment:** Python `3.14.0` (`pytest` `9.1+`) runs the full 451-test suite on Windows/Linux using the frozen CSVs and source modules.
- **Student Pipeline Dependencies** (`requirements-student.txt`, pinned on Python `3.12`): `numpy==2.4.4`, `pandas==3.1.1`, `h5py==3.16.0`, `matplotlib==3.11.1`.
- **Manuscript PDF Export** (`build_manuscript.py`): Requires `markdown` and `playwright` (Chromium).
- **Detailed NEURON Re-execution (Optional):** Phases 2C, 2G, and 3 require `NEURON 8.2.7` and `AllenSDK 2.16.2` in a Linux environment; all frozen Phase 3 outputs are already stored in `results/phase3*` for Windows/cross-platform analysis.

---

## F. Reproducibility

### 1. Automated Test Suite (Main Study)
```bash
python -m pytest tests/ -q
```
Verified output: `451 passed in 56.77s` (Python 3.14.0).

### 2. Student Exploratory Pipeline (`L2/3` and `L5`)
Run in order (auto-downloads missing NWB files into git-ignored `data/nwb_cache/`):
```bash
python data_loader.py
python fhn_simulation.py
python evaluate_models.py
```
- `evaluate_models.py` writes `results/phase5/model_evaluation_metrics.csv` (summarizing Phase 4C RK4 FHN & detailed NEURON), `results/phase5/student_euler_fhn_evaluation_metrics.csv` (student forward-Euler FHN), and 4 figures in `results/phase5/figures/`.

### 3. Main Research & Manuscript Scripts
- **Phase 0C inventory check:** `python src/data_audit/selected_model_readiness.py`
- **Main FHN calibration & held-out evaluation:** see `scripts/` (e.g., `scripts/run_phase4b_calibration.py`, `scripts/run_phase4c_heldout.py`, `scripts/audit_phase4c3_global_dynamics.py`).
- **Rebuild final report HTML/PDF:** `python build_manuscript.py`

---

## G. Results and Submission Artifacts

- **Final Research Report:**
  - Markdown: [`results/phase5/FINAL_RESEARCH_REPORT.md`](results/phase5/FINAL_RESEARCH_REPORT.md)
  - HTML: [`results/phase5/FINAL_RESEARCH_REPORT.html`](results/phase5/FINAL_RESEARCH_REPORT.html)
  - PDF (12 pages): [`results/phase5/FINAL_RESEARCH_REPORT.pdf`](results/phase5/FINAL_RESEARCH_REPORT.pdf)
- **IEEE Conference Paper:**
  - PDF (5+1 pages): [`submission/ieee_paper/IEEE_paper.pdf`](submission/ieee_paper/IEEE_paper.pdf)
  - LaTeX Source & QA: [`submission/ieee_paper/IEEE_paper.tex`](submission/ieee_paper/IEEE_paper.tex), [`submission/ieee_paper/IEEE_PAPER_QA.md`](submission/ieee_paper/IEEE_PAPER_QA.md)
- **Presentation Slides:** Not yet present in the repository (to be prepared by the authors for the <12-minute presentation).
- **Key Data & Figures:**
  - Held-out summary & comparison: [`results/phase4c/population_summary.csv`](results/phase4c/population_summary.csv), [`results/phase4c/fhn_detailed_comparison.csv`](results/phase4c/fhn_detailed_comparison.csv)
  - FHN parameters & bifurcation audits: [`results/phase4b/fhn_fitted_parameters.csv`](results/phase4b/fhn_fitted_parameters.csv), [`results/phase4c3/`](results/phase4c3/)
  - Figures: [`results/phase4c/figures/`](results/phase4c/figures/), [`results/phase4b/figures/`](results/phase4b/figures/), [`results/phase5/figures/`](results/phase5/figures/)

---

## H. Limitations

1. **Single specimen per layer ($n = 1$):** Establishes single-neuron dynamical regimes, not statistical population distributions across VISp layers.
2. **No confirmed axonal projection classes:** All reconstructions are `dendrite-only`; Cre lines (`Rorb-IRES2-Cre` L4/L5a, `Nr5a1-Cre` `LAYER-ONLY` in L2/3, `Rbp4-Cre_KL100` mixed IT/PT, `Ntsr1-Cre_GN220` CT-enriched at population level) do not assign single-cell projection class.
3. **Unresolved morphological & ionic mechanisms:** Population A's star-pyramidal vs. classic pyramidal subtype and mid-step firing cessation ($\ge +390\text{ pA}$, hypothesized `[H]` slow $\mathrm{Na}^+$ inactivation / depolarization block), as well as Population D's delayed-onset channel basis, remain unverified without pharmacology or full axonal tracing.
4. **Numerical vs. continuation boundaries:** Reported extinction thresholds ($I_{\mathrm{extinct}}$) are forward-integration bisection estimates ($\pm 0.01\text{ pA}$), not rigorous periodic-orbit continuation-derived folds or Floquet multiplier proofs.
5. **Cross-area/cross-species & baseline caveats:** S1/rat literature is contextual only; detailed-model `+60 pA` rheobase shifts and Pop A `+12.66 / +13.10 mV` offsets reflect single-sweep calibration artifacts; FHN was calibrated to $10\text{ ms}$ test-pulse $R_{\mathrm{in}}$ rather than steady-state $R_{\mathrm{in}}$; and action-potential upstroke kinetics remain provisional pending standardized filtering.

---

## I. Authors and Contributions

- **First Author — Ashish Beniwal (`Ashish-Beniwal004`):** Research methodology and experimental design, scientific interpretation and analysis of results, research coordination and project integration, plus the main-study pipeline (Phases 0–5F: Allen inventory, NWB validation, NEURON evaluations, dimensional 8-parameter RK4 FHN solver, Nelder–Mead calibration, bifurcation/Pareto audits, 451-test suite, and `FINAL_RESEARCH_REPORT`).
- **Second Author — Princy Patel (`Patel-Princy`):** Student exploratory pipeline (`data_loader.py`, `fhn_simulation.py`, `evaluate_models.py`, `requirements-student.txt`) for L2/3 and L5, supplementary literature drafts (`TEAMMATE_LAYER_L23_LITERATURE_REVIEW.md`, `TEAMMATE_LAYER_L5_LITERATURE_REVIEW.md`), and repository integration/documentation scaffolds.

Detailed per-phase commit provenance and AI-use disclosures (per the Teaching Assistant's clarification that AI coding/debugging assistance must be disclosed: **Kiro**, **Antigravity**, **Gemini**, **Qoder**, and **Claude** assisted with coding, debugging, synthesis, and documentation, with the authors remaining responsible for reviewing, validating, and explaining all code and results) are documented in [`docs/AUTHOR_CONTRIBUTIONS_AND_DISCLOSURES.md`](docs/AUTHOR_CONTRIBUTIONS_AND_DISCLOSURES.md).

---

## J. Licensing and Data Redistribution

- **Code & Manuscript License Status:** No root `LICENSE` file has been committed yet. Repository owners must explicitly select and commit an open-source license (e.g., MIT or BSD 3-Clause for original code; CC-BY 4.0 for original text) before public open-source redistribution.
- **Allen Institute Data & Excluded Assets:** Experimental recordings and morphological reconstructions originate from the Allen Cell Types Database and are governed by the [Allen Institute Terms of Use](https://alleninstitute.org/terms-of-use/). Raw NWB recordings (`*.nwb`), SWC morphologies (`*.swc`), and simulation trace archives (`*.npz`) are **strictly excluded** from this repository via `.gitignore` and must be retrieved directly via AllenSDK.
- **Derived Artifacts Notice:** Standalone public redistribution of derived CSVs and voltage-trace figures outside academic report/course submission remains unreviewed under Allen Terms of Use (see [`results/phase5/PHASE5D2_FALSE_NEGATIVE_AND_LICENSE_AUDIT.md`](results/phase5/PHASE5D2_FALSE_NEGATIVE_AND_LICENSE_AUDIT.md)).

---

## K. Citation

If referencing this repository or the underlying data, please cite:
- **Dataset:** Allen Institute for Brain Science (2015). *Allen Cell Types Database*. Available from: https://celltypes.brain-map.org/
- **Project:** Beniwal, A., & Patel, P. (2026). *How Much Biological Detail Does a Neuron Model Need? Evaluating Conductance-Based Multi-Compartment versus Dimensional FitzHugh–Nagumo Reductions Across Four Mouse Visual Cortex Populations.* INCM Course Project (`Patel-Princy/INCM_project`).
