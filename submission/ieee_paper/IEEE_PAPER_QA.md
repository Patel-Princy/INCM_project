# IEEE Paper Final QA

## Source and Output

- Scientific source: `../../results/phase5/FINAL_RESEARCH_REPORT.md`
- LaTeX source: `IEEE_paper.tex`
- PDF: `IEEE_paper.pdf`
- Intermediate source: `IEEE_paper_source.md`

## Format

- IEEE-compatible two-column conference layout using locally installed `IEEEtran`.
- The PDF is verified at exactly six pages.
- Pages 1--5 contain the main paper; page 6 contains the references.
- Compiled reproducibly twice with local IEEEtran support.
- Final text extraction shows no missing main section headings.
- All 30 bibliography entries have at least one corresponding in-text citation key.

## Scientific Consistency

The paper reports only frozen source values:

- 109 held-out sweeps.
- 40 biological, 24 detailed, and 44 FHN spiking sweeps.
- FHN sensitivity 92.5% and specificity 89.9%.
- Detailed sensitivity 60.0% and specificity 100%.
- Detailed and FHN step RMSE ranges of 4.15--8.30 mV and 12.36--23.73 mV.
- Population C final numerical threshold 360.03 pA.
- One specimen per layer and no measured projection identity.

## Figures

- `figures/fi_curves_comparison.png`
- `figures/waveform_fidelity_comparison.png`

Both are copied from existing Phase 4C repository outputs.

## Authorship and Citations

Ashish Beniwal (first author) and Princy Patel (second author), International Institute of Information Technology Hyderabad, Hyderabad, India, are the confirmed authors for the course *Introduction to Neural and Cognitive Modelling*. Individual contribution summaries and the public GitHub repository URL (`https://github.com/Patel-Princy/INCM_project`) are included in Section VI.

The bibliography retains 30 entries and caveats for Stage 1 references verified only through abstracts or public tables. Cross-area and cross-species sources are not presented as direct VISp evidence.
