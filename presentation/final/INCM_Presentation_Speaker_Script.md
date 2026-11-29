# INCM Final Research Presentation — Speaker Script & Timing Plan

**Project:** How Much Biological Detail Does a Neuron Model Need?  
**Course:** Introduction to Neural and Cognitive Modelling (IIIT Hyderabad)  
**Authors:** Ashish Beniwal (First Author) & Princy Patel (Second Author)  
**Total Slides:** 10  
**Word Count & Recalculated Delivery Time:** **`1,319` spoken words (`10 min 09 sec` continuous @ 130 WPM + `~36 sec` transitions = `10 min 45 sec` / `645 sec` — strictly below the 12-minute maximum)**

---

## Timing Summary (Recalculated from Exact Word Counts)

| Slide | Topic | Words | Target Time (@ ~130 WPM + Pauses) | Cumulative |
| :---: | :--- | :---: | :---: | :---: |
| 1 | Title and Research Question | 70 | 35 sec | 0:35 |
| 2 | Introduction, Motivation & Literature Survey | 133 | 65 sec | 1:40 |
| 3 | Problem Statement & Objectives | 121 | 55 sec | 2:35 |
| 4 | Dataset & Experimental Methodology | 129 | 65 sec | 3:40 |
| 5 | Proposed Solution: Three Levels of Neuronal Modelling | 117 | 60 sec | 4:40 |
| 6 | Results I: Quantitative Predictive Performance | 145 | 75 sec | 5:55 |
| 7 | Results II: Dynamical Behaviour & Limitations | 170 | 80 sec | 7:15 |
| 8 | Discussion & Interpretation | 163 | 75 sec | 8:30 |
| 9 | Novelty & Scientific Contributions | 131 | 65 sec | 9:35 |
| 10 | Individual Contributions & Conclusion | 140 | 70 sec | **10:45** |

---

## Slide-by-Slide Spoken Script

### Slide 1 — Title and Research Question (35 sec | ~70 words)
- **Key Concept:** Framing the model-reduction trade-off in computational neuroscience.
- **Spoken Script:** Good morning everyone. We are presenting our INCM research project from IIIT Hyderabad by Ashish Beniwal and Princy Patel: "How Much Biological Detail Does a Neuron Model Need?" Our central question is simple to state but hard to answer empirically: when we reduce a detailed conductance-based neuron model down to a two-variable FitzHugh–Nagumo model, which electrical behaviours survive and which ones break?
- **Transition:** Let's start with why this trade-off matters in the literature.

### Slide 2 — Introduction, Motivation & Literature Survey (65 sec | ~133 words)
- **Key Concept:** Positioning the study in the computational neuroscience literature and identifying the out-of-sample evaluation gap.
- **Spoken Script:** Neuron models sit along a broad spectrum. On one end, Hodgkin and Huxley's conductance framework—scaled up by Gouwens and colleagues at the Allen Institute into multi-compartment perisomatic NEURON models—tracks specific ion channels and dendritic morphology, at high computational and calibration cost. On the other end, FitzHugh and Nagumo showed that excitability can be collapsed into two planar variables, giving us clear phase-plane geometry. However, published comparisons rarely test both model tiers out-of-sample on the exact same real mammalian recordings across cortical layers. Meanwhile, cortical studies like Harris and Shepherd and Kim et al. remind us that laminar position does not uniquely identify a cell's projection class, and Benda and Herz showed that sustained spike-frequency adaptation typically demands a slower third variable.
- **Transition:** This motivated us to formulate a strict, held-out three-way benchmark.

### Slide 3 — Problem Statement & Objectives (55 sec | ~121 words)
- **Key Concept:** Clear problem formulation, four project objectives, and strict scope boundaries.
- **Spoken Script:** Our problem statement asks whether a single-sweep calibrated, eight-parameter dimensional FitzHugh–Nagumo model can match frozen detailed Allen models on unseen current-clamp sweeps, and where reduction breaks down. We pursued four concrete objectives: first, validating NWB unit integrity and executing the frozen NEURON models; second, formulating and calibrating a dimensional FHN model in physical units; third, evaluating both tiers out-of-sample across 109 held-out sweeps on spike detection, waveform RMSE, and subthreshold shape; and fourth, auditing the underlying Hopf bifurcations and first Lyapunov coefficients. Crucially, we enforce strict scope boundaries: each layer is represented by one specimen, and all reconstructions are dendrite-only, so we make no layer-wide statistical claims or axonal projection-class assignments.
- **Transition:** Next, let's look at the dataset and experimental workflow.

### Slide 4 — Dataset & Experimental Methodology (65 sec | ~129 words)
- **Key Concept:** Experimental design, four VISp specimens, and leakage-safe held-out split.
- **Spoken Script:** Here is our end-to-end workflow. We curated whole-cell current-clamp recordings sampled at 200 kilohertz from four adult mouse VISp spiny excitatory specimens in the Allen Cell Types Database: Population A in Layer 4, B in Layer 2/3, C in Layer 5, and D in Layer 6a. Note that Population B is marked `LAYER-ONLY` because `Nr5a1-Cre` is canonically L4-enriched and its L2/3 label rests on atlas registration. For each specimen, we designated exactly one suprathreshold COARSE sweep for calibrating our FHN model, and quarantined all remaining 109 sweeps—comprising 97 unique specimen–amplitude pairs and 102 unique specimen, protocol-family, and amplitude conditions—for out-of-sample testing. The published Allen perisomatic NEURON models were executed without any recalibration on those exact same 109 sweeps.
- **Transition:** Let's now compare the three modelling levels.

### Slide 5 — Proposed Solution: Three Modelling Levels (60 sec | ~117 words)
- **Key Concept:** Comparing the three tiers conceptually and keeping the two FHN implementations strictly separate.
- **Spoken Script:** Our proposed solution places three evidence tiers side by side. First, the biological patch-clamp recordings serve as ground truth. Second, the frozen Allen perisomatic NEURON models incorporate reconstructed dendritic morphology and up to seven active conductances; they capture sharp spike shapes and multi-second adaptation, though they remain sensitive to calibration biases. Third, our main-study reduced model is a dimensional eight-parameter FitzHugh–Nagumo system integrated with fourth-order Runge–Kutta at a 0.025-millisecond step. Every parameter carries physical units, allowing direct millivolt-by-millivolt comparison. Importantly, this main RK4 pipeline is kept strictly separate from Princy's standalone dimensionless forward-Euler teaching pipeline, which uses a different formulation on Layers 2/3 and 5 only.
- **Transition:** Now let's examine the held-out predictive results.

### Slide 6 — Results I: Quantitative Predictive Performance (75 sec | ~145 words)
- **Key Concept:** Quantitative three-way trade-off between spike detection sensitivity, waveform RMSE, and whole-sweep Pearson correlation.
- **Spoken Script:** Turning to our held-out results across all 109 sweeps, 40 biological sweeps fired spikes and 69 were silent. On binary spike detection, shown on the left, the dimensional FHN model achieved 92.5% sensitivity—correctly detecting 37 of the 40 spiking sweeps—with 89.9% specificity and 7 false positives. In contrast, the frozen detailed models had 100% specificity with zero false positives, but only 60.0% sensitivity, missing 16 spiking sweeps largely in Populations A and C. However, looking at the step-voltage RMSE and whole-sweep Pearson correlation $r$ on the right, the trade-off flips. Detailed NEURON models achieved 4.15 to 8.30 millivolts step RMSE and whole-sweep Pearson correlations $r$ between 0.8036 and 0.9699 across populations, whereas FHN's broad cubic relaxation spikes raised step RMSE to 12.36 to 23.73 millivolts with whole-sweep $r$ between 0.8352 and 0.8960. Neither model is universally superior: FHN excels at threshold gating, while detailed models excel at spike waveform fidelity.
- **Transition:** Let's look next at dynamical behaviours and model limitations.

### Slide 7 — Results II: Dynamical Behaviour & Limitations (80 sec | ~170 words)
- **Key Concept:** Dynamical findings—subcritical Hopf $l_1$, steady-state $I$–$V$ $r^2$ (distinct from whole-sweep $r$), adaptation limits, and Pop A baseline/rheobase audits.
- **Spoken Script:** Looking deeper into the dynamics on the left, the F–I curves show that biological neurons scale their firing and adapt across all 23 multi-cycle sweeps—with inter-spike intervals expanding up to 11.27 times in Layer 5—whereas FHN limit cycles become stationary within at most two cycles and collapse at high currents in Layer 2/3. Similarly, while FHN mean step voltages achieve high squared Pearson correlations—$r^2$ between 0.9249 and 0.9952—reflecting steady-state $I$–$V$ linearity, FHN under-predicts steady-state subthreshold deflections by roughly threefold because it was calibrated to a 10-millisecond test pulse. Mathematically, all four FHN models exhibit positive first Lyapunov coefficients, confirming local subcritical Hopf criticality, alongside numerical bistable coexistence intervals. Finally, the detailed models are not error-free: they overestimate biological COARSE rheobase by +60 picoamperes in Populations A and C, and Population A exhibits a +12.66 millivolt calibration-sweep baseline offset and +13.10 millivolt held-out mean offset, distinct from its 13.25 millivolt pre-stimulus RMSE.
- **Transition:** Let's synthesize what these findings mean.

### Slide 8 — Discussion & Interpretation (75 sec | ~163 words)
- **Key Concept:** Separating spike-detection performance from subthreshold voltage behaviour and evaluating model limitations.
- **Spoken Script:** So how do we answer our central question? Our results show that optimal model complexity depends directly on the scientific task. If the goal is macroscopic threshold gating, the two-variable dimensional FHN model achieved 92.5% spike-detection sensitivity. Separately, for subthreshold behaviour, its $I$–$V$ relationship showed high squared correlation against recorded mean step voltages, yet underestimated steady-state subthreshold voltage amplitude by approximately threefold. If the goal is step-voltage waveform fidelity, detailed NEURON models cut step RMSE roughly in half to threefold. And if the goal is sustained multi-second adaptation or decoupling delayed onset from firing rate—as in our Layer 5 and Layer 6a specimens—both the tested 2D FHN formulation and single-sweep detailed calibrations show clear limits, pointing toward three-variable adaptive models. Finally, biological detail does not immunize a model against calibration bias, and because we studied one dendrite-only specimen per layer, we treat ionic mechanisms like depolarization block in Population A as hypotheses rather than proven mechanisms.
- **Transition:** Next, let's clarify what is genuinely novel in our work.

### Slide 9 — Novelty & Scientific Contributions (65 sec | ~131 words)
- **Key Concept:** Framing project novelty honestly by separating established methods from project-specific design and findings.
- **Spoken Script:** To be completely transparent about novelty: we did not invent the FitzHugh–Nagumo equations, the Allen NEURON models, or the idea of comparing detailed and reduced models. Those belong to the established literature on the left. Instead, our contribution lies in the controlled experimental design and project-specific findings shown in the middle and right panels. Within the limits of this four-specimen study, our work provides an out-of-sample, multi-metric benchmark across 109 quarantined sweeps, showing quantitatively how spike-detection sensitivity and waveform RMSE trade off across model tiers. We also pair analytical subcritical Hopf and first Lyapunov coefficient checks with numerical extinction estimates, and resolve subtle provenance issues—such as distinguishing Population A's baseline offsets from its pre-stimulus RMSE and keeping our two FHN implementations separate.
- **Transition:** Now let's review individual contributions and conclude.

### Slide 10 — Individual Contributions & Conclusion (70 sec | ~140 words)
- **Key Concept:** Presenter-neutral division of individual contributions, accurate pending-sign-off AI disclosure, and concise answer to the central question.
- **Spoken Script:** To summarize our individual contributions: Ashish Beniwal led the research methodology, experimental design, scientific interpretation, and project integration, alongside the main 109-sweep NEURON and dimensional RK4 FHN pipeline, dynamical Hopf audits, 451-test suite, and final report. Princy Patel developed the separate standalone dimensionless forward-Euler FHN pipeline for Layers 2/3 and 5, generating the student Euler evaluation metrics and calibration-window voltage overlays, and contributed the supplementary layer literature drafts and repository documentation. As disclosed in our repository, five AI tools—Kiro, Antigravity, Gemini, Qoder, and Claude—assisted with coding and debugging, while final author sign-off on the Joint Statement of Responsibility remains pending explicit review. In conclusion, there is no single "best" level of biological detail: dimensional FHN is effective for threshold screening, whereas detailed or adaptive models are required for waveform fidelity and sustained adaptation. Thank you—we welcome your questions.
