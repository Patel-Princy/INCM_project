# Formatted References for Layer 2/3 and Layer 4 Contribution

**Document Review Record:** Reviewed by Ashish Beniwal and Princy Patel on **29 November 2026**. *(This confirms review of the reference document itself, not automatic verification of every cited paper. Every individual `Author Confirmation: NO` entry below remains unchanged until the relevant original paper and its cited claim have been personally checked.)*

This document formats literature references supporting the Layer 2/3 and Layer 4 contribution (`docs/L23_L4_contribution_draft.md`) and `docs/population_selection_rationale.md` in the exact bibliographic style of `results/phase5/FINAL_RESEARCH_REPORT.md` (§16 References).

> **Stage 1 Verification & Publication Gate Notice:**
> Every retained reference below was independently audited by the Stage 1 AI verification pass via official NCBI PMC full-text XML (`efetch`), EuropePMC metadata, and/or PubMed abstracts (**author confirmation remains pending [`NO`] across all newly reviewed entries**). No reference is marked author-verified (`Verified = yes`) prior to human author and supervisor sign-off in Stage 2. Entries already present in `FINAL_RESEARCH_REPORT.md` §16 are explicitly labeled.

---

## Group A — Newly Verified Primary Mouse V1, Cre-Line, and Biophysical References (`Stage 1 Audit Complete; Pending Author Confirmation`)

1. **Avermann, M., Tomm, C., Mateo, C., Gerstner, W., & Petersen, C. C. H.** (2012). Microcircuits of excitatory and inhibitory neurons in layer 2/3 of mouse barrel cortex. *Journal of Neurophysiology*, 107(11), 3116–3134. https://doi.org/10.1152/jn.00917.2011
   - *Stage 1 Verification:* AI-verified via PubMed abstract (`PMID 22402650`; full publisher text not open-access). Mouse S1 L2/3 caveat applies.
   - *Author Confirmation:* `NO` (pending author review) — *Decision:* `keep selectively` (P-2)

2. **Bianchi, D., Marasco, A., Limongiello, A., Marchetti, C., Marie, H., Tirozzi, B., & Migliore, M.** (2012). On the mechanisms underlying the depolarization block in the spiking dynamics of CA1 pyramidal neurons. *Journal of Computational Neuroscience*, 33(2), 207–225. https://doi.org/10.1007/s10827-012-0383-y
   - *Stage 1 Verification:* AI-verified via PubMed abstract (`PMID 22310969`; publisher full text behind paywall). CA1 model caveat applies; supports `[H]` context only.
   - *Author Confirmation:* `NO` (pending author review) — *Decision:* `keep for P-4 [H] context`

3. **Cossell, L., Iacaruso, M. F., Muir, D. R., Houlton, R., Sader, E. N., Ko, H., Hofer, S. B., & Mrsic-Flogel, T. D.** (2015). Functional organization of excitatory synaptic strength in primary visual cortex. *Nature*, 518(7539), 399–403. https://doi.org/10.1038/nature14182
   - *Stage 1 Verification:* AI-verified via NCBI PMC full-text XML (`PMC4843963`, `PMID 25652823`). Supports mouse V1 L2/3 recurrent network organization.
   - *Author Confirmation:* `NO` (pending author review) — *Decision:* `keep` (P-2, P-7)

4. **Fleidervish, I. A., Friedman, A., & Gutnick, M. J.** (1996). Slow inactivation of Na+ current and slow cumulative spike adaptation in mouse and guinea-pig neocortical neurones in slices. *The Journal of Physiology*, 493(Pt 1), 83–97. https://doi.org/10.1113/jphysiol.1996.sp021366
   - *Stage 1 Verification:* AI-verified via PubMed detailed numbered abstract (`PMID 8735696`; publisher full text not open-access). Supports P-4 `[H]` slow Na+ inactivation mechanism (`τ_on = 0.86–2.33 s`, `V_1/2 = -43.8 mV`).
   - *Author Confirmation:* `NO` (pending author review) — *Decision:* `keep for P-4 [H] context`

5. **Niell, C. M., & Stryker, M. P.** (2008). Highly selective receptive fields in mouse visual cortex. *Journal of Neuroscience*, 28(30), 7520–7536. https://doi.org/10.1523/JNEUROSCI.0623-08.2008
   - *Stage 1 Verification:* AI-verified via PubMed abstract (`PMID 18650330`; `PMC3040721` legacy archive lacks XML body). In vivo laminar physiology context only.
   - *Author Confirmation:* `NO` (pending author review) — *Decision:* `keep selectively` (P-2)

6. **Scala, F., Kobak, D., Shan, S., Bernaerts, Y., Laturnus, S., Cadwell, C. R., Hartmanis, L., Froudarakis, E., Castro, J. R., Tan, Z. H., Papadopoulos, S., Patel, S. S., Sandberg, R., Berens, P., Jiang, X., & Tolias, A. S.** (2019). Layer 4 of mouse neocortex differs in cell types and circuit organization between sensory areas. *Nature Communications*, 10(1), 4174. https://doi.org/10.1038/s41467-019-12058-z
   - *Stage 1 Verification:* AI-verified via NCBI PMC full-text XML (`PMC6744474`, `PMID 31519874`). Primary empirical demonstration that `99.1%` (`573/578`) of adult mouse V1 L4 excitatory cells are pyramidal/star-pyramidal (`0.9%` spiny stellate) vs. `76.6%` spiny stellate in S1 L4.
   - *Author Confirmation:* `NO` (pending author review) — *Decision:* `keep` (P-1, P-7)

7. **Tasic, B., Menon, V., Nguyen, T. N., Kim, T. K., Jarsky, T., Yao, Z., Levi, B., Gray, L. T., Sorensen, S. A., Dolbeare, T., Bertagnolli, D., Goldy, J., Shapovalova, N., Parry, S., Lee, C., Smith, K., Bernard, A., Madisen, L., Sunkin, S. M., Hawrylycz, M., Koch, C., & Zeng, H.** (2016). Adult mouse cortical cell taxonomy revealed by single cell transcriptomics. *Nature Neuroscience*, 19(2), 335–346. https://doi.org/10.1038/nn.4216
   - *Stage 1 Verification:* AI-verified via NCBI PMC full-text XML (`PMC4985242`, `PMID 26727548`). Verifies VISp `Rorb` L4/L5a distribution and `Nr5a1`/`Ntsr1` scRNA-seq vs. ISH detection.
   - *Author Confirmation:* `NO` (pending author review) — *Decision:* `keep` (P-1, P-3)

8. **Tasic, B., Yao, Z., Graybuck, L. T., Smith, K. A., Nguyen, T. N., Bertagnolli, D., Goldy, J., Garren, E., Economo, M. N., Viswanathan, S., et al.** (2018). Shared and distinct transcriptomic cell types across neocortical areas. *Nature*, 563(7729), 72–78. https://doi.org/10.1038/s41586-018-0654-5
   - *Stage 1 Verification:* AI-verified via NCBI PMC full-text XML (`PMC6456269`, `PMID 30382198`). Verifies `Nr5a1-Cre` labeling of `L4-IT-VISp-Rspo1` and `Rbp4-Cre_KL100` pan-L5 (except NP) coverage.
   - *Author Confirmation:* `NO` (pending author review) — *Decision:* `keep` (P-1, P-3, L5 audit)

---

## Group B — Pre-Existing Draft References Audited for Exact Scope (`Pending Author Confirmation`)

9. **Kasper, E. M., Larkman, A. U., Lübke, J., & Blakemore, C.** (1994). Pyramidal neurons in layer 5 of the rat visual cortex. I. Correlation among cell morphology, intrinsic electrophysiological properties, and axon targets. *Journal of Comparative Neurology*, 339(4), 459–474. https://doi.org/10.1002/cne.903390402
   - *Stage 1 Verification:* AI-verified via PubMed abstract (`PMID 8144741`; truncated at 400 words; Wiley full-text PDF paywalled). Supports L5 rat visual cortex thick-tufted bursting (corticotectal) vs. slender non-bursting (`higher R_in`, `longer τ_m`; callosal/IT) contextual comparison only; not valid for L2/3, L4, sag, rheobase, or adaptation values.
   - *Author Confirmation:* `NO` (pending author review) — *Decision:* `keep for contextual comparison`

10. **Lefort, S., Tomm, C., Floyd Sarria, J.-C., & Petersen, C. C. H.** (2009). The excitatory neuronal network of the C2 barrel column in mouse primary somatosensory cortex. *Neuron*, 61(2), 301–316. https://doi.org/10.1016/j.neuron.2008.12.020
    - *Stage 1 Verification:* AI-verified via PubMed abstract (`PMID 19186171`) and cross-referenced Table 1 metrics (`P18–21` juvenile mouse C2 barrel column `V_m`, `R_in`, `τ`, AP threshold/amplitude, rheobase across L2–L6; Elsevier full text behind subscription gate). Does NOT support regular-spiking taxonomy, sag, or adaptation index claims; cross-area (`S1`) and developmental (`P18–21`) caveats mandatory.
    - *Author Confirmation:* `NO` (pending author review) — *Decision:* `keep selectively` (P-1, P-2)

11. **Mason, A., Nicoll, A., & Stratford, K.** (1991). Synaptic transmission between individual pyramidal neurons of the rat visual cortex in vitro. *Journal of Neuroscience*, 11(1), 72–84. https://doi.org/10.1523/JNEUROSCI.11-01-00072.1991
    - *Stage 1 Verification:* AI-verified via PubMed abstract (`PMID 1846012`; `PMC6575189` scanned PDF lacks XML body). Confirms rat V1 L2/3 resting potential (`-74 ± 5 mV`, mean ± SD) and synaptic time-constant correlation; quantitative `R_in` tables and firing patterns unverified from primary XML text here.
    - *Author Confirmation:* `NO` (pending author review) — *Decision:* `keep selectively` (P-2)

---

## Group C — Authoritative Manuscript References Already Present in `FINAL_RESEARCH_REPORT.md` §16 (`Cross-Checked in Stage 1`)

- **Connors, B. W., & Gutnick, M. J.** (1990). *Trends Neurosci.*, 13(3), 99–104 (`§16` #9; RS adaptation, `I_AHP`, `I_M`, IB firing).
- **Crandall, S. R., Cruikshank, S. J., & Connors, B. W.** (2015). *Neuron*, 86(3), 768–782 (`§16` #10; L6 corticothalamic circuit function).
- **Dembrow, N. C., Chitwood, R. A., & Johnston, D.** (2010). *J. Neurosci.*, 30(50), 16922–16937 (`§16` #11; projection-specific L5 sag/physiology).
- **Douglas, R. J., & Martin, K. A. C.** (2004). *Annu. Rev. Neurosci.*, 27, 419–451 (`§16` #13; canonical cortical circuit).
- **Ermentrout, B.** (1998). *Neural Comput.*, 10(7), 1721–1729 (`§16` #14; F-I linearization via adaptation).
- **Gerfen, C. R., Paletzki, R., & Heintz, N.** (2013). *Neuron*, 80(6), 1368–1383 (`§16` #16; PMC XML verified: `Rbp4_KL100` pan-L5 PT/IT, `Ntsr1_GN220` CT).
- **Gong, S., et al.** (2007). *J. Neurosci.*, 27(37), 9817–9823 (`§16` #17; BAC-Cre generation).
- **Gouwens, N. W., et al.** (2019). *Nat. Neurosci.*, 22(7), 1182–1195 (`§16` #19; PMC XML verified: VISp morpho-electric taxonomy, `-14 mV` LJP, `Nr5a1` L4-Rspo1).
- **Harris, J. A., et al.** (2014). *Front. Neural Circuits*, 8, 76 (`§16` #21; PMC XML verified: L4/L5/L6 Cre lines).
- **Harris, J. A., et al.** (2019). *Nature*, 575(7781), 195–202 (`§16` #22; Abstract/PMC verified: Cre-defined cortical hierarchy).
- **Harris, K. D., & Shepherd, G. M. G.** (2015). *Nat. Neurosci.*, 18(2), 170–181 (`§16` #24; PMC XML verified: IT/PT/CT circuit framework).
- **Hattox, A. M., & Nelson, S. B.** (2007). *J. Neurophysiol.*, 98(6), 3330–3340 (`§16` #25; Abstract verified: L5 projection-specific physiology in mouse cortex).
- **Kim, E. J., et al.** (2015). *Neuron*, 88(6), 1253–1267 (`§16` #31; PMC XML verified: mouse V1 L5 CC/IT vs. CS/PT `R_in` and sag).
- **Mason, A., & Larkman, A.** (1990). *J. Neurosci.*, 10(5), 1415–1428 (`§16` #39; Abstract verified: rat V1 L2/3 vs. L5 physiology).
- **Olsen, S. R., et al.** (2012). *Nature*, 483(7387), 47–52 (`§16` #41; Abstract verified: L6 `Ntsr1-Cre` visual gain control).
- **Pospischil, M., et al.** (2008). *Biol. Cybern.*, 99(4–5), 427–441 (`§16` #42; minimal HH models including `I_M`/`I_AHP` adaptation).
- **Prescott, S. A., De Koninck, Y., & Sejnowski, T. J.** (2008). *PLoS Comput. Biol.*, 4(10), e1000198 (`§16` #43; PMC XML verified: Class I/II/III dynamics & quiescence).
- **Sheets, P. L., et al.** (2011). *J. Neurophysiol.*, 106(5), 2216–2231 (`§16` #44; Abstract verified: HCN/sag specificity in corticospinal vs. IT neurons).

---

## Excluded / Removed Citation

- **REMOVED:** **Markram, H., Lübke, J., Frotscher, M., Roth, A., & Sakmann, B.** (1997). Physiology and anatomy of synaptic connections between thick tufted pyramidal neurones in the developing rat neocortex. *The Journal of Physiology*, 500(Pt 2), 409–440. https://doi.org/10.1113/jphysiol.1997.sp022031
  - *Exclusion reason:* Uni- and bi-synaptic EPSP physiology in developing (`P14–16`) rat S1 thick-tufted L5 pyramidal pairs; does not establish intrinsic properties of mouse V1 L2/3 or L4 neurons.
