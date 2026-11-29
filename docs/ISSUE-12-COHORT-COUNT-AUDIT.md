# Issue #12 — Cohort and file count reconciliation

**Date:** 2026-11-29. **Status:** Community-annotation counts reported by investigator; final sample-to-publication reconciliation unresolved; independent review pending.

## Community SDRF audit

The investigator inspected `PXD045677_community_annotated.sdrf.tsv` and `PXD060431_community_annotated.sdrf.tsv`, reported as generated via sdrf-skills v0.2.0 / SDRF v1.1.0. These are community annotations, not verified by the original submitters. The local TSVs, their exact upstream revision and hashes were not supplied to this review, so the following are reported snapshot counts, not independently recomputed here.

| Accession | SDRF rows | Unique data files | Unique annotated individuals | Annotated groups |
|---|---:|---:|---:|---|
| PXD045677 | 175 | 175 | 61 | HFpEF: 142 rows/48 individuals; non-failing control: 24 rows/11 individuals; unavailable: 9 rows/3 individuals |
| PXD060431 | 30 | 30 | 30 | 10 non-failing donor controls, 10 HFpEF, 10 HFrEF |

For PXD045677, subgroup counts sum to 62 memberships but 61 distinct individuals because one individual spans the control and unavailable labels. The 175 rows sum correctly. Fractions and subcellular file types (cyto/myo/nuc) may account for repeated file rows; they are not longitudinal observations. Preserve the conflicting annotation until verified against the sample key. No subject IDs are reproduced here.

## Comparison with the primary article

Jani et al., *Myocardial Proteome in Human Heart Failure With Preserved Ejection Fraction*, JAHA 2025, [DOI 10.1161/JAHA.124.038945](https://doi.org/10.1161/JAHA.124.038945), [PMID 40079330](https://pubmed.ncbi.nlm.nih.gov/40079330/), [PMC12132713](https://pmc.ncbi.nlm.nih.gov/articles/PMC12132713/).

- Data Availability assigns DDA-MS to PXD045677 and DIA-MS to PXD060431.
- The published abstract reports DDA: 10 HFpEF and 10 controls; DIA: 44 HFpEF and 5 controls. Methods reports 46 HFpEF and 5 controls for DIA before the reported final analysis count; exact exclusion mapping remains to be verified.
- The [ProteomeXchange PXD060431 description](https://proteomecentral.proteomexchange.org/?pxid=PXD060431) reports DDA: 10 HFpEF and 9 controls, DIA: 44 HFpEF and 5 controls. Treat this as a source-specific discrepancy rather than overwrite the article values.
- Community annotation counts above do not establish the published analyzed cohort. In particular, the reported 10 HFrEF community labels for PXD060431 are not an HFrEF subgroup established by the article's reported primary HFpEF/control analysis.

Sources for community annotations: [PXD045677](https://www.ebi.ac.uk/pride/archive/projects/PXD045677), [PXD060431](https://www.ebi.ac.uk/pride/archive/projects/PXD060431), [community SDRF project](https://github.com/bigbio/sdrf-annotated-datasets). The upstream TSV paths surfaced through repository metadata, but the direct fetch at the advertised master ref did not resolve in this review. Pin the actual downloaded local revision/hash rather than assume the current upstream is identical.

## Reconciliation and decision

- [x] Record supplied community SDRF counts separately from published analysis counts.
- [x] Document the overlapping subgroup annotation and row/file/individual distinction.
- [x] Record the article/repository counting discrepancy and preserve provenance.
- [ ] Match each relevant SDRF source/sample/run to the publication supplement Data S1 and file manifests; account for missing labels, extra runs, fractions, exclusions and cross-accession overlap.
- [ ] Independently verify the mapping and approve any final cohort counts.

Until verified, keep both accessions as cross-sectional supporting molecular candidates, not longitudinal patient evidence. No final pooled or unique biological N is asserted. The freeze may carry forward the explicit unresolved conflict, subject to reviewer acceptance; this does not claim that the final mapping was resolved. Reuse is separate (#15).
