# Stage 1 Scientific Audit and Evidence Verification Report

**Branch audited:** `disclosure-draft` (at `e1748b0`, tracking `https://github.com/Patel-Princy/INCM_project.git`)  
**Repository root:** `E:\INCM project\new incm project\INCM-Project`  
**Audit scope:** Independent, evidence-grounded Stage 1 scientific verification of P-1–P-7, primary repository provenance (`data/metadata/`, `results/`, NWB traces, fit JSONs), teammate literature drafts (`TEAMMATE_LAYER_L23_LITERATURE_REVIEW.md`, `TEAMMATE_LAYER_L5_LITERATURE_REVIEW.md`), and citation logs before any Stage 2 edits to `results/phase5/FINAL_RESEARCH_REPORT.md` or `README.md`.

---

## 1. Repository State and Scope Compliance

- **Active branch & remote verified:** `disclosure-draft` (`e1748b0`) on `origin` = `https://github.com/Patel-Princy/INCM_project.git`. Pushed branches inspected (`origin/main` at `b867006`, `origin/integrate-princy` at `0212a67`, `origin/prof-feedback-rationale` at `e6c6c73`, `origin/disclosure-draft` at `e1748b0`, `origin/Princy-work` at `020a792`, `origin/ashish-work` at `90bdbce`).
- **Working-tree boundaries preserved:** Untracked local study guides (`results/phase5/INCM_FINAL_EVALUATION_STUDY_GUIDE.{md,html,pdf}`) were left untouched. No source code, CSVs, NWB files, `FINAL_RESEARCH_REPORT.*`, `README.md`, or `main` branch history were modified. No commits, merges, pushes, or PRs were executed.
- **Stage 1 deliverables updated/created (4 files in `docs/` only):**
  1. `docs/L23_L4_contribution_draft.md`
  2. `docs/L23_L4_references_formatted.md`
  3. `docs/population_selection_rationale.md`
  4. `docs/STAGE1_SCIENTIFIC_AUDIT.md` (this report)

---

## 2. Verification Summary: Checked Sources and Evidence Quality

| Evidence layer | Exact files / external records verified | Key outcome |
|---|---|---|
| **Primary repository metadata** | `data/metadata/cell_inventory.csv`, `results/dataset_inventory/four_v1_selected_candidates.csv`, `results/dataset_inventory/four_population_candidates.csv`, `docs/DATASET_AND_MODEL_SELECTION.md` | Verified Cre-line laminar distributions (`76` VISp `Nr5a1-Cre` cells; `151` VISp `Rorb-IRES2-Cre` cells) and exact cascade selection reasons for Pop A–D. |
| **Calibration, held-out, & adaptation CSVs** | `results/phase4b/fhn_calibration_metrics.csv`, `results/phase3b/heldout_metrics.csv`, `results/phase3b/heldout_rheobase.csv`, `results/phase4c/fhn_detailed_comparison.csv`, `results/phase4c1/phase4c1_rmse_decomposition.csv`, `results/phase4c3/phase4c3_biological_adaptation_scope.csv` | Resolved every Pop A baseline/offset figure to 4 decimal places; verified Table 1 and `population_selection_rationale.md` measured values. |
| **Primary NWB traces & Allen fit JSONs** | `484564503.nwb`, `318808427.nwb`, `tmp/fit_cache/497237137.json` (Pop A), `tmp/fit_cache/497237588.json` (Pop B) | Verified Pop A high-current plateau (`-46.78` to `-47.15 mV`) + post-step recovery (`-75.22` to `-75.49 mV`), Pop B all-sweep baselines, and `gbar_Ih = 0.028478` S/cm² root cause of `-61.071 mV` active rest in `485591776`. |
| **Authoritative L5/L6a & QA docs** | `results/phase5/PHASE5F_L5_L6A_LITERATURE_REVIEW.md`, `PHASE5F_LITERATURE_EVIDENCE_MATRIX.md`, `PHASE5F_REFERENCE_VERIFICATION.md`, `PHASE5F1_INDEPENDENT_SCIENTIFIC_AUDIT.md`, `PHASE5F2_FINAL_CORRECTION_REPORT.md` | Confirmed `PHASE5F_L5_L6A_LITERATURE_REVIEW.md` remains the authoritative L5/L6a reference; `TEAMMATE_LAYER_L5_LITERATURE_REVIEW.md` stays supplementary / unintegrated. |
| **Peer-reviewed full-text XMLs (NCBI PMC)** | `PMC6744474` (Scala 2019), `PMC4091307` (Harris 2014), `PMC4985242` (Tasic 2016), `PMC6456269` (Tasic 2018), `PMC8078853` (Gouwens 2019), `PMC4889215` (Harris & Shepherd 2015), `PMC3872013` (Gerfen 2013), `PMC4688126` (Kim 2015), `PMC4843963` (Cossell 2015), `PMC2551735` (Prescott 2008) | Directly extracted section-level evidence, counts, LJP (`-14 mV`), Cre-line specificity, and V1 vs. S1 L4 pyramidal vs. stellate morphology ratios. |
| **PubMed abstracts / Table 1 / non-XML records** | `Lefort et al. (2009)` (`PMID 19186171` + Harvard Table 1 extract), `Mason et al. (1991)` (`PMID 1846012`), `Mason & Larkman (1990)` (`PMID 2332788`), `Kasper et al. (1994)` Part I (`PMID 8144741`), `Fleidervish et al. (1996)` (`PMID 8735696`), `Bianchi et al. (2012)` (`PMID 22310969`), `Niell & Stryker (2008)` (`PMID 18650330`), `Avermann et al. (2012)` (`PMID 22402650`), `Markram et al. (1997)` (`PMID 9147328`) | Verified bibliographic metadata and abstracts; paywalled/scanned full-text limits explicitly recorded; no unverified numerical claims admitted. |

---

## 3. Core Audit Corrections & Quantitative Findings

### 3.1 Exact Resolution of Population A (`484564503`) Baseline Figures (P-5)
All four inconsistent numbers appearing across manuscript and Phase 4/5 documents were reconciled against `fhn_calibration_metrics.csv`, `heldout_metrics.csv`, and `phase4c1_rmse_decomposition.csv`:
1. **`+12.66 mV`** (`+12.6630 mV`): Calibration Sweep 49 (`+370 pA`) baseline delta (`-61.0710 - (-73.7340) mV`). Valid for calibration comparison (fixes minor typo `+12.65 mV` in `PHASE4B_CALIBRATION_REPORT.md:169`).
2. **`+13.10 mV`** (`+13.0959 mV` mean, `+13.1140 mV` median; sweep range `+12.263` to `+13.962 mV`): True mean baseline delta (`baseline_simulated_mv - baseline_recorded_mv`) across all 31 held-out sweeps in `heldout_metrics.csv`.
3. **`+13.25 mV`** (`13.2462 mV`): **Error identified.** Across the 31 held-out sweeps of Pop A, **`13.2462 mV` (`13.25 mV`) is the mean pre-stimulus RMSE (`det_rmse_pre_mv` in `phase4c1_rmse_decomposition.csv` / `rmse_pre_stimulus_mv` in `heldout_metrics.csv`; `det_rmse_post_mv` mean = `13.0219 mV`, sample-weighted non-step RMSE mean = `13.0562 mV`)**. `PHASE5_CROSS_POPULATION_SYNTHESIS.md:264` cited `13.25 mV` as non-step RMSE, and line `147` plus `FINAL_RESEARCH_REPORT.md` §9.1 (`L286`) mislabeled it as `"ΔV_baseline = +13.25 mV"`. Stage 2 must replace that label.
4. **`+13.6 mV`** (Abstract, `§12.3`): Introduced in `PHASE4C1_INDEPENDENT_RESULTS_AUDIT.md:74` via `-61.1 - (-74.7) mV` (reflecting individual high-current sweeps ~45–50 at `-74.66` to `-75.03 mV`; 11 spiking sweeps have mean `det_rmse_pre_mv = 13.636 mV` and mean `baseline_delta_mv = +13.484 mV`), not the calibration sweep (`+12.66 mV`) or 31-sweep mean (`+13.10 mV`). Stage 2 should unify Abstract and `§12.3` around `+12.66 mV` (calibration) and `+13.10 mV` (31-sweep held-out mean).

### 3.2 Confirmation of Population B (`318808427`) `V_rest` Provenance (P-6)
- Verified that `-78.96 mV` (Allen session biological `V_rest` shortly after break-in) and `-75.9007 mV` (COARSE Calibration Sweep 40 pre-stimulus baseline `= FHN V_rest`; detailed model `-75.933 mV`) are both genuine measurements from `318808427.nwb`. Across all 99 sweeps, Long Square sweeps (`25–46`) rest at `-76.60` to `-74.39 mV` (mean `-75.54 mV`), Short Square (`74–80`) near `-80.3` to `-80.4 mV`, and Ramp/Noise (`82–95`) near `-60.0` to `-61.9 mV`. Phase 5F.2's dual-reporting fix in Table 1 and §9.2 is confirmed valid.

### 3.3 `Nr5a1-Cre` & `Rorb-IRES2-Cre` Laminar / Candidate Audit (P-1, P-3)
- **`Rorb-IRES2-Cre` (`n = 151` VISp in `cell_inventory.csv`):** `79` L4 (`52.3%`), `51` L5 (`33.8%`), `12` L2/3 (`7.9%`), `9` L6a (`6.0%`) -> L4-enriched / L4–L5a biased (`Tasic et al. 2016`), not L4-exclusive.
- **`Nr5a1-Cre` (`n = 76` VISp in `cell_inventory.csv`):** `53` L4 (`69.7%`), **`20` L2/3 (`26.3%`, including `4` PASS spiny)**, `3` L5 (`3.9%`). Because VISp2/3 has only `6` eligible spiny+perisomatic PASS cells total (`4` `Nr5a1-Cre`, `1` `Cux2-CreERT2` [`487661754`, recon mismatch], `1` `Slc17a6-IRES-Cre` [`477127614`, recon mismatch]), Cascade Priority 3 & 4 selected all four `Nr5a1-Cre` L2/3 candidates (`318808427`, `476087653`, `485468180`, `382982932`), all properly constrained to **`LAYER-ONLY`** confidence (`UNRESOLVED` Cre-layer match in `four_population_candidates.csv`).

### 3.4 Population A High-Current Cessation Audit (P-4)
- Confirmed directly in `484564503.nwb` that Sweeps 50–52 (`+390`, `+410`, `+430 pA`) exhibit `9`, `13`, `12` spikes followed by sustained mid-step silence over a steady depolarized plateau (`-47.15`, `-46.97`, `-46.78 mV`), preceded by AP peak attenuation (`~30 → ~24.7 mV`) and ISI expansion, with full post-step recovery (`-75.49` to `-75.22 mV`). Mechanistic explanations (`Fleidervish et al. 1996` slow Na+ inactivation; `Bianchi et al. 2012` depolarization block; `I_M`/`I_AHP` adaptation) remain strictly labeled **`[H]`**.

---

## 4. Audit & Resolution of Teammate Layer Literature Reviews

### 4.1 `results/phase5/TEAMMATE_LAYER_L23_LITERATURE_REVIEW.md`
Previously unverified draft (explicitly flagged in its own disclaimer at line 14). Every claim and `Literature Expectation` was audited below:

| Draft section & claim | Verification finding | Recommended resolution (Stage 2) |
|---|---|---|
| **§1 L2/3 Circuit Roles** (4 uncited bullets: L4 input, L2/3 horizontal + L5/L6 feedforward, long-range IT to LM/AL/RL/PM/AM & contralateral cortex, top-down/neuromodulatory integration) | **Partially verified in concept; uncited and lacks `LAYER-ONLY` caveat.** Supported qualitatively for canonical V1 L2/3 (`Harris & Shepherd 2015`; `Cossell et al. 2015`; `Niell & Stryker 2008`; `Harris et al. 2019`; `Gerfen et al. 2013`), except `Harris & Shepherd (2015)` emphasize dense L2/3 `->` L5A/B descending projection rather than strong L2/3 `->` L6; also L4 input in adult mouse V1 comes predominantly from pyramidal/star-pyramidal rather than spiny stellate cells (`Scala et al. 2019`). | **Rewrite with verified citations** (`Harris & Shepherd 2015`, `Cossell et al. 2015`, `Harris et al. 2019`, `Scala et al. 2019`) and add `[A]` caveat that Specimen `318808427` is `Nr5a1-Cre` `LAYER-ONLY` with unmeasured projections. |
| **§2.1 `V_rest` Expectation:** `-70 to -80 mV` | **Plausible range, uncited.** Aligns with `Mason et al. (1991)` rat V1 (`-74 ± 5 mV`) and `Lefort et al. (2009)` S1 (`-72.0` / `-71.4 mV`); Specimen `318808427` session `-78.96 mV` / calib `-75.901 mV` fits qualitatively. | **Replace generic range** with cited cross-area/species values (`Lefort 2009` S1; `Mason 1991` rat V1) + `Gouwens et al. (2019)` (-14 mV LJP note). |
| **§2.2 `R_in` Expectation:** `70–150 MΩ, often lower than L4 cells` | **UNSUPPORTED & contradicted by both literature and repo.** `Lefort et al. (2009)` L2/3 is `188–193 MΩ` (`lower than S1 L4 302 MΩ`), whereas Specimen `318808427` has `217.5 MΩ` step (`80.34 MΩ` test pulse), **higher** than Pop A (`134.4 MΩ` step, `44.29 MΩ` test pulse). The `70–150 MΩ` bound has no cited source. | **Remove `70–150 MΩ` and "lower than L4" claim;** report Specimen `318808427` step vs. test-pulse `R_in` `[M]` and cross-area context (`Lefort 2009` S1 `[L-S1]`, `Gouwens 2019` `[L]`). |
| **§2.3 `Rheobase` Expectation:** `100–160 pA in mouse V1 in vitro` | **Uncited specific bound (`100–160 pA`);** happens to sit near `Lefort et al. (2009)` P18–21 S1 L2/3 (`126 ± 3` / `132 ± 4 pA`) and Specimen `318808427` (`[110, 130] pA`, `120 pA` midpoint), but adult VISp L2/3 varies with recording/holding protocol (`Gouwens et al. 2019`). | **Remove uncited `100–160 pA` mouse V1 claim;** cite `Lefort et al. (2009)` strictly with S1/P18–21 caveat (`126–132 pA`) and report `[110, 130] pA` for `318808427`. |
| **§2.4 Sag & SFA Expectation:** `Minimal sag (low Ih); RS with moderate SFA (typically 2–3x increase in ISI) driven by I_AHP and I_M` | **Mixed:** Low sag & RS adaptation via `I_AHP`/`I_M` are qualitatively grounded (`Connors & Gutnick 1990`; `Pospischil et al. 2008`; `Gouwens et al. 2019`), **but the numeric `"2–3x increase in ISI"` expectation is uncited** (Specimen `318808427` shows `1.45–3.97` ISI ratio, median `2.57`, `-110 pA` sag `1.13 mV`). | **Remove uncited `2–3x` cutoff;** cite `Connors & Gutnick (1990)`, `Mason & Larkman (1990)`, `Gouwens et al. (2019)` qualitatively and label exact ionic contributions `[H]`. |
| **§3 F–I Table:** `+190 pA -> Expected 15–25 Hz`; `+250–270 pA -> Expected 25–35 Hz` | **UNSUPPORTED / FABRICATED-APPEARING EXPECTATIONS.** No cited V1 paper specifies `15–25 Hz` at `+190 pA` or `25–35 Hz` at `+250–270 pA` (note `Gouwens et al. 2019` aligns F–I curves to rheobase `+ 100 pA`, rarely exceeding `30 spikes/s` there, not fixed pA levels). | **Remove §3 Expected Range column entirely** in manuscript integration; use direct `318808427` F–I measurements `[M]` (`19` spikes at `+190 pA`, `27–29` spikes at `+250–270 pA`). |

### 4.2 `results/phase5/TEAMMATE_LAYER_L5_LITERATURE_REVIEW.md`
**Status:** Explicitly marked **`Supplementary literature draft. Not integrated into the main manuscript`** in its header; `results/phase5/PHASE5F_L5_L6A_LITERATURE_REVIEW.md` is the **authoritative** L5/L6a document. Stage 1 audit confirms it must **remain unintegrated / supplementary**, because every `Literature Expectation` in §1–§3 contains factual errors or uncited ranges:

| Teammate L5 draft claim | Verification finding against PMC / repo evidence | Recommendation |
|---|---|---|
| **§1 `Rbp4-Cre_KL100` "specifically enriches for L5 pyramidal tract and associative projection neurons"** | **FALSE (`[L]`).** `Gerfen et al. (2013)` (Results & Table 1, `PMC3872013`) explicitly prove `Rbp4_KL100` is a **pan-L5** line labeling **both PT and IT** corticostriatal neurons, and `Tasic et al. (2018)` confirm it labels all L5 types except L5 NP. | **Do not use.** Retain `PHASE5F_L5_L6A_LITERATURE_REVIEW.md` formulation. |
| **§2.1 `V_rest` Expectation:** `-67 to -75 mV` | **Uncited range;** contrasts with `Lefort et al. (2009)` S1 L5 (`-62.8 to -63.0 mV`). Specimen `471129934` is `-68.62 mV` (calib `-69.336 mV`). | **Discard uncited range.** |
| **§2.2 `R_in` Expectation:** `25–55 MΩ` ("due to large dendritic arbors") | **UNSUPPORTED & contradicted by adult mouse V1 data.** `Kim et al. (2015)` (`PMC4688126`, mouse V1 L5) measured mean `R_in = 120.91 ± 6.68 MΩ` (`Tlx3` CC), `146.37 ± 14.53 MΩ` (`Glt25d2` CS/PT), and `263.37 ± 52.72 MΩ` (`Efr3a` CC-NS); Specimen `471129934` has `90.6 MΩ` step (`31.29 MΩ` test pulse). | **Discard `25–55 MΩ` expectation.** |
| **§2.3 `Rheobase` Expectation:** `300–450 pA` ("due to low R_in") + specimen value conflict | **UNSUPPORTED & contradicted.** Specimen `471129934` COARSE rheobase is `[270.0, 290.0] pA` (`280.0 pA` midpoint in `heldout_rheobase.csv`, NOT `130 pA`), and `300–450 pA` is uncited (`Lefort 2009` S1 L5 is `68–98 pA`). | **Discard `300–450 pA` expectation.** |
| **§2.4 `Sag & SFA` Expectation:** `"prominent Ih sag... strong adaptation"` | **Ignores L5 IT vs. PT dichotomy (`[L]`).** `Kim et al. (2015)` showed L5 `Tlx3` CC/IT neurons have low sag (`6.57 ± 0.88%`) vs. `Glt25d2` CS/PT (`22.19 ± 1.34%`). Specimen `471129934` has the **smallest** `-110 pA` sag across A–D (`0.63 mV`). | **Do not integrate;** use `PHASE5F_L5_L6A_LITERATURE_REVIEW.md` IT/PT heterogeneity analysis. |
| **§3 F–I Table:** uncited expected ranges (`8–15 Hz`, `>30 Hz`, etc.) | **UNSUPPORTED / uncited.** `471129934` reaches max `11` spikes at `+430 pA` (`fhn_detailed_comparison.csv`). | **Keep excluded / supplementary only.** |

---

## 5. Reference Accessibility & Unresolved Items Log

1. **Full-text verified in Stage 1 (`10` NCBI PMC XMLs):** `Scala et al. (2019)`, `Harris et al. (2014)`, `Tasic et al. (2016)`, `Tasic et al. (2018)`, `Gouwens et al. (2019)`, `Harris & Shepherd (2015)`, `Gerfen et al. (2013)`, `Kim et al. (2015)`, `Cossell et al. (2015)`, `Prescott et al. (2008)`.
2. **PubMed-abstract / public Table verified only (full publisher PDF/XML inaccessible):**
   - `Lefort et al. (2009)` (*Neuron*, `10.1016/j.neuron.2008.12.020`): PubMed abstract + `harvard.edu` indexed Table 1 verified; Elsevier full text gated. Cannot confirm adaptation/sag/bursting rates from Table 1 alone.
   - `Mason et al. (1991)` (*J. Neurosci.*, `PMC6575189`): PubMed abstract verified (`-74 ± 5 mV` rat V1 L2/3); scanned PMC archive lacks XML body, so internal `R_in`/`τ` tables remain unverified at full-text level here.
   - `Kasper et al. (1994)` Part I (*J. Comp. Neurol.*, `10.1002/cne.903390402`): PubMed abstract verified (truncated at 400 words); Wiley PDF paywalled; L5 rat contextual comparison only.
   - `Fleidervish et al. (1996)`, `Bianchi et al. (2012)`, `Avermann et al. (2012)`, `Niell & Stryker (2008)`, `Mason & Larkman (1990)`, `Hattox & Nelson (2007)`, `Olsen et al. (2012)`, `Crandall et al. (2015)`, `Ermentrout (1998)`, `Douglas & Martin (2004)`, `Harris et al. (2019)` (PMC metadata/abstract verified).
3. **Removed citation:** `Markram et al. (1997)` (*J. Physiol.* 500(Pt 2):409–440, `PMID 9147328`) — rat S1 P14–16 L5 synaptic EPSP physiology; invalid for mouse V1 L2/3–L4 intrinsic properties.
4. **Remaining Open / Unresolved Items Requiring Stage 2 / Author Sign-off:**
   - **Human author verification sign-off:** Every retained reference in `docs/L23_L4_contribution_draft.md` and `docs/L23_L4_references_formatted.md` remains marked `Verified by author = NO` until reviewed and signed off by the authors before Stage 2 manuscript editing.
   - **Specimen-level biological ambiguities (`[A]`, `[H]`):**
     - Exact laminar projection identity (`IT`, `PT`/`ET`, `CT`) for all four specimens (`n = 1` per layer; unmeasured in slice dataset).
     - Exact morphological subtype of Specimen `484564503` (`VISp4`, `dendrite-only` reconstruction; pyramidal vs. star-pyramidal unresolved).
     - Biological origin of `Nr5a1-Cre` expression in `VISp2/3` for Population B (`318808427` — L2/3–L4 border spread vs. sparse deep-L3 expression; unresolved without normalized pia-to-WM depth or transcriptomics).
     - Ionic mechanism of Specimen `484564503` mid-step firing cessation at `>= +390 pA` onto a `-46.8` to `-47.2 mV` plateau (working `[H]` hypothesis: slow Na+ inactivation / depolarization block +/- slow K+ adaptation; unverified without channel pharmacology).
     - Exact Stage 2 edits to `results/phase5/FINAL_RESEARCH_REPORT.md` (P-1–P-7 integration, `+13.25 mV` `ΔV_baseline` mislabel fix, `+13.6 mV` unification, L2/3–L4 §6.1 role cells, and §16 reference additions) and `README.md` remain **unapplied in Stage 1** per workflow gate.
