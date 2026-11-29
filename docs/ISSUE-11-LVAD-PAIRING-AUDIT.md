# Issue #11 — LVAD molecular sample-pairing audit

**Date:** 2026-11-29. **Status:** Investigator-reported source audit; independent cross-review pending.
**Scope:** Human longitudinal molecular eligibility, not clinical phenotype adjudication or reuse approval.

## Verdicts

| Accession | Reported assay/design | Human pre/post pairing verdict | Evidence and limitation |
|---|---|---|---|
| PXD068397 | Human TMT proteomics; post-LVAD responder/non-responder comparison | Indeterminate at file/channel level; not eligible for paired pre/post analysis | Martin et al., Methods/Results, Fig. 1E: 9 per group reported in investigator audit; no verified subject-to-channel mapping. |
| PXD068672 | Human TMT phosphoproteomics; post-LVAD responder/non-responder comparison | Indeterminate at file/channel level; not eligible for paired pre/post analysis | Investigator inspected the archive and MaxQuant `proteinGroups.txt`/`summary.txt`; 18 reporter-channel columns per reported channel family, no explicit subject-to-channel key identified. Publication Fig. 3A supports a post-LVAD comparison. Channel count alone cannot establish biological N. |
| PXD068395 | Rat ventricular cardiomyocyte experiment | Not eligible for human pairing; nonhuman comparator | Publication Fig. 5A–E and repository species information. Nonhuman status does not imply absence of pairing within animal experiments. |

The investigator audit of Data S1 reports 41 paired biobank subjects (10 responders, 9 nonresponders, 22 intermediate responders), but the overarching cohort design must not be propagated to each omics modality. The reported paired RNA-seq cohort is a separate candidate, PRJNA1312133; verify sample-to-subject/timepoint mapping before use. No accession is approved as paired longitudinal human proteomics evidence.

## Evidence locations

- Primary publication: Martin et al., *Circulation*, DOI [10.1161/CIRCULATIONAHA.125.075789](https://doi.org/10.1161/CIRCULATIONAHA.125.075789), [PMC12778997](https://pmc.ncbi.nlm.nih.gov/articles/PMC12778997/), Methods/Results, Figs. 1E, 3A, 5A–E.
- Supplement: `NIHMS2129755-supplement-Data_S1.xlsx` (Data S1), paired clinical biobank records.
- [PXD068397](https://www.ebi.ac.uk/pride/archive/projects/PXD068397), [PXD068672](https://www.ebi.ac.uk/pride/archive/projects/PXD068672), [PXD068395](https://www.ebi.ac.uk/pride/archive/projects/PXD068395).
- [PRJNA1312133](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1312133), candidate follow-up only.

The supplied detailed audit reports no SDRF or sample-to-channel key for PXD068672 and a 97-column proteinGroups schema. The actual raw manifests, file hashes, supplementary workbook and MaxQuant tables were not supplied to this review. The absence claim applies only to the inspected snapshot; do not equate missing SDRF with absence of pairing. Exact manifest paths, retrieval dates, and checksums for each accession should be retained locally for cross-review. Do not publish patient/sample linking keys or raw data before reuse review.

## Repeatable SOP

1. Inventory repository files and capture accession/version, retrieval UTC, paths and SHA-256 of reviewed files.
2. Read primary methods and results per modality; record experiment design, group counts and explicit collection stages.
3. Inspect authorized supplementary sample metadata for same-subject timepoint linkage; separate biobank, assay and analyzed subsets.
4. Inspect SDRF or search-engine outputs (e.g. `summary.txt`, `proteinGroups.txt`); distinguish raw files, fractions, experiments, TMT channels, reference channels and biological individuals. Match the reported sample mapping rather than infer it from a channel count.
5. Record separate design and mapping verdicts. Mark `verified paired` only when the same subject is explicitly linked across distinct relevant collection timepoints; otherwise record `not paired` or `indeterminate` with a reason. A post-only design is not a pre/post assay; a nonhuman experiment is out of human scope.
6. Preserve aggregate evidence and source locations, log unresolved discrepancies, and obtain independent review before closing.

**Freeze recommendation:** retain the two human proteomics accessions as supporting post-LVAD comparisons, not longitudinal human paired trajectories. Retain the rat accession only as nonhuman supporting evidence. Keep PRJNA1312133 pending. Source reuse review is tracked separately in #15.
