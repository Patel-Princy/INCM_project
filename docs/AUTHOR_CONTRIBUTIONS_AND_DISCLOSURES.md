# Author Contributions, Codebase Provenance, and AI-Use Disclosures

**Project:** How Much Biological Detail Does a Neuron Model Need?  
**Course:** Introduction to Neural and Cognitive Modelling (INCM)  
**Repository:** `Patel-Princy/INCM_project` (`submission-final` branch)  
**Status:** **Joint project-document review and responsibility confirmation completed (29 November 2026); unrecovered per-script AI-tool attribution and unverified individual source citations remain explicitly qualified**

---

## 1. Dual FitzHugh–Nagumo Architecture & File Provenance

This repository hosts two distinct FitzHugh–Nagumo (FHN) pipelines committed under different author scopes. They must not be conflated:

| Dimension | Main Research Pipeline (`Ashish-Beniwal004`) | First-Year Student Pipeline (`Patel-Princy`) |
| :--- | :--- | :--- |
| **Core Source Files** | `src/models/fitzhugh_nagumo.py` (296 lines)<br>`src/calibration/fhn_calibration.py` (684 lines)<br>`scripts/`, `tests/` | `data_loader.py` (254 lines; 214 at `020a792`/`e6c6c73`)<br>`fhn_simulation.py` (330 lines; 302 at `020a792`/`e6c6c73`)<br>`evaluate_models.py` (358 lines after `disclosure-draft` bug fixes; 265 at `020a792`, 268 at `e6c6c73`)<br>*(3-script totals: 781 at `020a792`, 784 at `e6c6c73`, 942 current)* |
| **FHN Equations** | Dimensional 8-parameter conductance ODEs ($C_m, g_L, V_{\mathrm{rest}}, V_{\mathrm{th}}, V_{\mathrm{peak}}, k_v, \tau_w, a_w$) | Dimensionless 2-variable ODEs ($a=0.7, b=0.8$, grid-fitted $\gamma, \tau_{\mathrm{ms}}, \epsilon$, linear map $V_{\mathrm{rest}} + V_{\mathrm{scale}}(v + 1.2)$) |
| **Numerical Integrator** | 4th-order Runge–Kutta (`RK4`, $\Delta t = 0.025\text{ ms}$ eval / $0.1\text{ ms}$ opt) | Forward Euler ($\Delta t = 0.05\text{ ms}$) |
| **Populations Covered** | All 4: A (L4 `484564503`), B (L2/3 `318808427`), C (L5 `471129934`), D (L6a `471786879`) — 109 held-out sweeps | 2: L2/3 (`318808427`, 18 held-out) and L5 (`471129934`, 34 held-out) |
| **Output Artifacts** | `results/phase4a/`–`results/phase4c3/`, `results/phase5/FINAL_RESEARCH_REPORT.{md,html,pdf}` | `results/phase5/fhn_fitted_parameters_student.csv`, `l23_*.csv`, `l5_*.csv`, `student_euler_fhn_evaluation_metrics.csv`, `model_evaluation_metrics.csv`, `results/phase5/figures/l23_*`, `l5_*` |
| **Cross-Pipeline Note** | Authoritative source for all 109-sweep benchmarks in `FINAL_RESEARCH_REPORT.md` | In `evaluate_models.py`, `model_evaluation_metrics.csv` and `*_fi_curve.png` summarize `results/phase4c/fhn_detailed_comparison.csv` + `results/phase4b/fhn_calibration_metrics.csv` (Ashish NEURON + RK4 FHN), whereas `student_euler_fhn_evaluation_metrics.csv` and `*_voltage_comparison.png` evaluate Princy's Euler FHN |

---

## 2. Detailed Author Contributions (Pending Author Confirmation)

Based strictly on git history (`56` committed commits on `HEAD` prior to uncommitted `disclosure-draft` edits):

### 2.1 Ashish Beniwal (`Ashish-Beniwal004`) — 36 commits (`80fa12e`–`90bdbce`)
- **Dataset & Readiness (Phases 0–0C):** `src/data_audit/`, Allen inventory of 1,588 VISp cells, units-aware filtering, 16-candidate selection, core docs in `docs/`.
- **Detailed NEURON Validation (Phases 1–3C):** NWB unit validation (`results/phase1/`), single-cell & axon-branch audits (`results/phase2/`), and 109-sweep held-out NEURON runs across 4 primary specimens (`results/phase3/`, `results/phase3b/`, `results/phase3c/`).
- **Dimensional FHN & Dynamical Theory (Phases 4A–4C.3.1):** RK4 dimensional solver, Nelder–Mead single-sweep calibration, 109-sweep held-out comparison, Pop D 625/961-point grid scans, Hopf $l_1 > 0$, limit-cycle fold $I_{\mathrm{fold}}$, open bistability intervals, biological adaptation census, and `tests/` suite (`451` tests).
- **Synthesis & Manuscript (Phases 5A–5F.2):** Cross-population synthesis, Layer 5 & Layer 6a literature review (`PHASE5F_L5_L6A_LITERATURE_REVIEW.md`), provenance/QA audits, and `FINAL_RESEARCH_REPORT.{md,html,pdf}`.
- **`[ASHISH TO CONFIRM OR EDIT]`:** *Specify which components were personally designed, coded, derived, executed, and verified.*

### 2.2 Princy Patel (`Patel-Princy` / `Princy-Patel`) — 20 commits (`a6ade3a`, `020a792`–`e1748b0`)
- **Student Modelling Pipeline:** `data_loader.py` (254 lines; 214 at `020a792`/`e6c6c73`), `fhn_simulation.py` (330 lines; 302 at `020a792`/`e6c6c73`), `evaluate_models.py` (358 lines after `disclosure-draft` fixes; 265 at `020a792`, 268 at `e6c6c73`), `requirements-student.txt`, student CSVs and L2/3 & L5 figures in `results/phase5/`.
- **Literature Drafts & Provenance Cleanup:** `TEAMMATE_LAYER_L23_LITERATURE_REVIEW.md` and `TEAMMATE_LAYER_L5_LITERATURE_REVIEW.md` (marked supplementary / not integrated in `0212a67`; unverified attributions removed in `772aacd`).
- **Integration & Disclosure Documentation:** `README.md` status/file-map/run-guide/disclosure drafts; scaffolds and explicit incompletion markers for `docs/L23_L4_contribution_draft.md`, `docs/population_selection_rationale.md`, and `docs/L23_L4_references_formatted.md`.
- **`[AUTHOR TO CONFIRM OR CORRECT]`:** *Confirm accuracy of summary and resolve open `README.md` placeholders.*

### 2.3 Completion Sprint (`disclosure-draft` working tree — uncommitted)
- Authored `docs/STAGE1_SCIENTIFIC_AUDIT.md`, completed Stage 1 evidence/citation drafts (`docs/L23_L4_contribution_draft.md`, `docs/L23_L4_references_formatted.md`, `docs/population_selection_rationale.md`), fixed bugs in `evaluate_models.py` (10× duration bug on calibration voltage overlays, Pop C calibration detailed spike count `9 -> 8`, COARSE/FINEST separation, companion `student_euler_fhn_evaluation_metrics.csv`), integrated L2/3–L4 biology & provenance corrections into `results/phase5/FINAL_RESEARCH_REPORT.{md,html,pdf}`, and corrected figure captions/ordering.
- **Confirmation Gate:** Newly audited Stage 1 literature citations retain `Verified by author = NO` pending human review and approval prior to merge/publication.

### 2.4 Suggested Joint Responsibilities (Not Yet Approved)
Both authors should confirm or revise the following statements before signature:

- **Shared research responsibility:** The authors jointly evaluated the research question, four-specimen study design, evidence limitations, and whether the manuscript accurately distinguishes measured observations, model predictions, analytical results, numerical estimates, and literature hypotheses.
- **Software and implementation:** Princy's contribution scope includes the student NWB extraction and dimensionless forward-Euler FHN pipeline for the Layer 2/3 and Layer 5 specimens. Ashish's contribution scope includes the repository's main dimensional RK4 FHN implementation, NEURON execution and held-out evaluations, calibration and bifurcation analyses, and associated regression tests.
- **Data analysis and scientific interpretation:** The authors should specify separately in their confirmations whether they personally performed or verified each analysis listed under the two implementation scopes. Neither the project history nor this draft should be interpreted as confirming personal execution for every artifact.
- **Writing and manuscript preparation:** Phase-level synthesis, Stage 1 scientific audit drafts, literature-review drafts, the final report, and disclosure documents are recorded as repository contributions. The final wording, citations, numerical claims, and disclosure accuracy require personal review and explicit author approval.

### 2.5 Suggested Statements for Author-Specific Confirmation

**Princy Patel — suggested confirmation statement**
> “I confirm that the following work accurately describes my contribution: the data-loading, dimensionless forward-Euler FHN, student-pipeline evaluation, literature-draft, README/disclosure, and any explicitly identified manuscript-edit contributions. I have personally reviewed the relevant code, outputs, limitations, and citations attributed to me, or I have removed/changed items that are not accurate.”

**Ashish Beniwal — suggested confirmation statement**
> “I confirm that the following work accurately describes my contribution: the Allen-data readiness and NEURON execution work, dimensional RK4 FHN implementation and calibration, held-out and bifurcation analyses, test suite, manuscript synthesis, and any explicitly identified literature or export work. I have personally reviewed the relevant derivations, code, numerical outputs, limitations, and citations attributed to me, or I have removed/changed items that are not accurate.”

---

## 3. Comprehensive AI-Use & Human-Verification Matrix

*(Course policy clarification from the Teaching Assistant: AI usage must be explicitly disclosed for coding work. Five AI tools—**Kiro**, **Antigravity**, **Gemini**, **Qoder**, and **Claude**—were used during the project for coding, debugging, synthesis, and documentation assistance, not merely grammar checking. Both authors remain responsible for understanding, reviewing, validating, and explaining all code and results.)*

| Phase / Artifact Scope | Tool(s) Evidenced in Repo / Drafts | Author Review & Verification Status |
| :--- | :--- | :--- |
| Phases 0–4C.3.1 (`src/`, `scripts/`, `tests/`, `results/phase0–4c3/`) | AI coding/debugging assistance across the 5 project tools (exact per-script tool split not logged in commit metadata) | `[ASHISH TO CONFIRM OR EDIT: specify per-script tool involvement and personal verification performed]` |
| Phase 5A / 5A.1 Handoff | Kiro | `[ASHISH TO CONFIRM OR EDIT: personal verification of handoff metrics/caveats]` |
| Phase 5B–5E.3 Synthesis, Report & QA | Antigravity (`Gemini 3.8 Flash`) & Independent Antigravity Verification Agent | `[ASHISH TO CONFIRM OR EDIT: personal review of FINAL_RESEARCH_REPORT, code, tests]` |
| Phase 5F L5/L6a Literature & Recovery | Qoder (initial pass + `tmp/phase5f/`), Antigravity (`PHASE5F_QODER_HANDOFF_AUDIT.md`, `PHASE5F1`, `PHASE5F2`) | `[ASHISH TO CONFIRM OR EDIT: personal verification of L5/L6a papers, Table 1/3, PDF/HTML]` |
| Student Pipeline & `disclosure-draft` Commits | Claude (Anthropic), Antigravity | `[PRINCY TO CONFIRM: personal review of 3 scripts, paper content verification, diff review]` |
| Completion Sprint (`disclosure-draft` / `submission-final`) | Antigravity & Gemini Sprint/Audit Agents (NCBI PMC/PubMed verification, numeric/code/figure audits, manuscript & PDF rebuild) | `[ASHISH & PRINCY TO SIGN OFF]: Confirm P-1–P-7 text, mark Verified by author = YES only for personally inspected papers` |

- **Per-script tool attribution (`data_loader.py`, `fhn_simulation.py`, `evaluate_models.py`, `src/`, `scripts/`):** Exact per-file tool breakdown cannot be reconstructed solely from project records and remains explicitly qualified rather than guessed.

---

## 4. Joint Author Review and Responsibility Confirmation — 29 November 2026

We, **Ashish Beniwal** and **Princy Patel**, confirm that we have reviewed the project documentation describing the research, our respective contributions, methodology, reported results and limitations, and AI-use disclosures.

We confirm that the contribution descriptions are accurate to the best of our knowledge and accept responsibility for the work and disclosures attributed to us in this submission.

Any per-script AI-tool attribution that cannot be reconstructed from project records remains explicitly qualified rather than guessed.

- **Ashish Beniwal** — Confirmed (typed name) — **29 November 2026**
- **Princy Patel** — Confirmed (typed name) — **29 November 2026**
