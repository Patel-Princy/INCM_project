# INCM Final Research Presentation — Quality Assurance Report

**Deliverables:**
- `presentation/final/INCM_Final_Research_Presentation.pptx` (10 slides, 16:9 widescreen, editable native shapes/tables + embedded figures + speaker notes)
- `presentation/final/INCM_Final_Research_Presentation.pdf` (10 pages, exported natively via Microsoft PowerPoint COM)
- `presentation/final/INCM_Presentation_Speaker_Script.md`
- `presentation/final/INCM_Presentation_QA_Report.md`

---

## 1. Targeted Correction Pass Summary

1. **Slide 1 phase-plane illustration (`slide1_hero_phaseplane.png`):** Replaced `Membrane Potential (V)` and `Recovery Variable (w)` labels on the `−2 to +2` dimensionless plot with `Normalized Membrane Potential v (dimensionless)`, `Normalized Recovery Variable w (dimensionless)`, and title `Normalized FHN Excitability Phase Plane`.
2. **Presenter-neutral speaker script (Slides 1 & 10):** Replaced `"Today, Ashish and I are presenting..."` with `"We are presenting our INCM research project from IIIT Hyderabad by Ashish Beniwal and Princy Patel..."` and replaced `"I developed..."` in Slide 10 notes with explicit third-person attribution to **Princy Patel**.
3. **Slide 8 separation of spike detection vs. subthreshold behaviour:** Explicitly separated `92.5%` spike-detection sensitivity from subthreshold behaviour (`r² = 0.9249–0.9952` steady-state $I$–$V$ squared correlation with `~3×` amplitude underestimation) in both the slide body and speaker notes.
4. **Slide 10 AI disclosure aligned with `docs/AUTHOR_CONTRIBUTIONS_AND_DISCLOSURES.md`:** Preserved accurate disclosure of the five AI coding/debugging tools (**Kiro**, **Antigravity**, **Gemini**, **Qoder**, **Claude**) and replaced the unconfirmed `"both authors reviewed, validated, and take responsibility for all results"` claim with `"final Joint Statement of Responsibility remains pending explicit author sign-off"`.
5. **Slides 6 & 7 correlation distinction:** Slide 6 explicitly reports whole-sweep time-trace Pearson correlation $r$ (`0.80–0.97` Detailed vs. `0.84–0.90` FHN in Panel B), while Slide 7 explicitly labels `r² = 0.9249–0.9952` as mean-step-voltage squared Pearson correlation (steady-state $I$–$V$ linearity), distinct from whole-sweep trace $r$.
6. **Recalculated speaker-note timing:** Exact word count across all 10 slides is **`1,319` spoken words** (`10 min 09 sec` @ 130 WPM + `~36 sec` transitions = **`10 min 45 sec` / `645 sec`**), strictly under the 12-minute maximum.

---

## 2. Required Academic Sections & Timing Verification

| # | Required Course Section | Covered On | Words | Target Time |
|---|---|---|---:|---:|
| — | Title & Research Question | Slide 1 | 70 | 35 sec |
| 1 | Introduction / Motivation & Literature Survey | Slide 2 | 133 | 65 sec |
| 2 | Problem Statement | Slide 3 | 121 | 55 sec |
| 3 | Proposed Solution (Methodology + 3 Modelling Levels) | Slides 4–5 | 246 | 125 sec |
| 4 | Results (Quantitative Performance + Dynamical Behaviour) | Slides 6–7 | 315 | 155 sec |
| 5 | Discussion | Slide 8 | 163 | 75 sec |
| 6 | Novelty and Contribution | Slide 9 | 131 | 65 sec |
| 7 | Individual Contributions & Conclusion | Slide 10 | 140 | 70 sec |
| **Total** | **All 7 required sections covered** | **10 slides** | **1,319** | **10 min 45 sec** (`645 sec` < `720 sec`) |

---

## 3. Scientific & Numerical Verification

Preserved verbatim against frozen CSVs (`population_summary.csv`, `heldout_rheobase.csv`, `heldout_metrics.csv`, `fhn_calibration_metrics.csv`, `phase4c1_subthreshold_audit.csv`, `phase4c3_hopf_independent_checks.csv`) and `FINAL_RESEARCH_REPORT.md`:
- `109` held-out sweeps (`97` specimen–amplitude pairs, `102` conditions); `40` biological spiking sweeps, `69` silent.
- Detailed NEURON: `TP=24, FP=0, FN=16, TN=69` (`60.0%` sensitivity, `100.0%` specificity); Step RMSE `4.15–8.30 mV`; whole-sweep Pearson $r = 0.8036\text{--}0.9699$.
- Dimensional RK4 FHN: `TP=37, FP=7, FN=3, TN=62` (`92.5%` sensitivity, `89.9%` specificity); Step RMSE `12.36–23.73 mV`; whole-sweep Pearson $r = 0.8352\text{--}0.8960$; steady-state $I$–$V$ $r^2 = 0.9249\text{--}0.9952$ with `~3×` steady-state gain under-prediction.
- Hopf first Lyapunov coefficients ($l_1 > 0$): `+4.39e-5` (A), `+8.87e-5` (B), `+6.07e-5` (C), `+3.30e-5` (D); numerical extinction thresholds (`214.16`, `146.72`, `360.03`, `215.92 pA`).
- Pop A baseline offsets (`+12.66 mV` calibration delta, `+13.10 mV` held-out mean delta) vs. `13.25 mV` pre-stimulus RMSE; `+60 pA` rheobase overestimation in Pops A and C; separate student forward-Euler FHN (`fhn_simulation.py`).

---

## 4. Visual Rendering Inspection

All 10 slides of the regenerated presentation PDF were rendered to `tmp/pres_pages/slide_1.png`–`slide_10.png` and visually inspected with zero text overlap, zero card overflow, and corrected dimensionless labels on Slide 1.

---

## 5. Repository Safety & File Status

- No source code (`src/`, `scripts/`, `data_loader.py`, `fhn_simulation.py`, `evaluate_models.py`), datasets, `FINAL_RESEARCH_REPORT`, or `IEEE_paper` were modified, and nothing was committed or pushed.
