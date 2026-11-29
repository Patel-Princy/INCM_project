# Stage 2 Final Submission Readiness Audit

**Project:** How Much Biological Detail Does a Neuron Model Need?

**Repository:** `Patel-Princy/INCM_project`

**Branch:** `disclosure-draft`

**Status:** Final manuscript generation and quality-assurance pass complete; author sign-off remains required.

## Repository and Scientific Scope

The Stage 2 pass is documentary only. No experimental data, model parameters, source-code calculations, fitted values, held-out metrics, or scientific conclusions were changed.

The frozen scientific scope remains:

- Four Allen VISp specimens: `484564503`, `318808427`, `471129934`, and `471786879`.
- 109 held-out sweeps: 31, 18, 34, and 26 sweeps respectively.
- 97 unique specimen-amplitude pairs and 102 unique specimen/protocol-family/amplitude conditions.
- One specimen per cortical layer; no population-level projection or channel mechanism is inferred.
- Population C final stable-cycle extinction threshold: `360.03 pA`.

## Author Contributions and AI Use

The author-contribution and AI-use document is [`docs/AUTHOR_CONTRIBUTIONS_AND_DISCLOSURES.md`](../../docs/AUTHOR_CONTRIBUTIONS_AND_DISCLOSURES.md).

Its existing status remains draft and pending explicit author confirmation. Suggested author-specific statements are included for review, but no author approval or signature is represented.

The remaining declarations requiring confirmation are:

- Ashish Beniwal: personal scope of Phase 0–4 implementation, mathematical derivation, execution, scientific interpretation, and Phase 5 review.
- Princy Patel: personal scope of the student pipeline, literature drafts, README/disclosure drafts, and any manuscript-editing work.
- Both authors: accuracy of the joint responsibility statement, AI-tool declarations, and citation verification.

## Markdown Link Audit

The README and final report Markdown links were checked from the repository root.

- No `file:///` Windows links remain in the README or final report.
- The five Section 17.1 report links resolve relative to `results/phase5/`.
- The README link to `docs/AUTHOR_CONTRIBUTIONS_AND_DISCLOSURES.md` resolves.
- External DOI and publisher URLs remain unchanged.

## Citation Audit

The final report contains 60 numbered bibliography entries. Requested Stage 1 additions are present in the bibliography and reviewed for scope limitations.

The bibliography audit identifies these unresolved verification items:

- References available only from abstracts or metadata retain the existing verification limitations.
- Cross-area and cross-species literature remains explicitly caveated.
- Newly added or retained Stage 1 references remain marked for author confirmation in the existing disclosure/audit documents.
- No new references were fabricated or added by this Stage 2 documentation pass.

## Manuscript Export

The final report was rebuilt with `build_manuscript.py` using `FINAL_RESEARCH_REPORT.md` as source:

- HTML: `results/phase5/FINAL_RESEARCH_REPORT.html`
- PDF: `results/phase5/FINAL_RESEARCH_REPORT.pdf`

The final build process generated a 12-page PDF after layout tightening. Text extraction confirmed all required primary sections, and every rendered page was inspected as a rasterized image.

Visual inspection findings:

- Title page, abstract, methodology, equations, tables, references, and final reproducibility section were present.
- No visibly cropped equation, table, figure, or section heading was observed.
- Tables remain aligned and equations render legibly.
- The final 12-page layout has no unexpected blank page; page 12 contains the final reproducibility entries and test-suite status.

## Automated Validation

- `python -m pytest tests/ -q`: 451 tests passed.
- Markdown link targets: checked; all audited README/report targets exist.
- PDF output: successfully generated and text-extracted.
- Git branch: `disclosure-draft`.
- No commits, pushes, merges, branch changes, or experimental-result modifications were performed.
