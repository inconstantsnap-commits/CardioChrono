# CDDE v0.1.1 candidate patch — local validation required

Baseline: PR #1 merge 5a18e985d571125e3d3b97faf2d22b7096214703; inspected main 27f4ac8dabb0bd289c2ad88ebe60b83640a41b41.

## CDDE-P01 — API, provenance, privacy
- Zenodo anonymous page size 25 (https://blog.zenodo.org/2025/11/25/2025-11-14-search-api-updates/).
- Remove contact and credential query parameters from stored request URLs; redact configured email in stored errors and candidate fields. This is not a general PHI detector.
- Require crawler contact before a live run; deadline guard applies to each request attempt; 2.1 seconds between tasks within one process. No guarantee across concurrent processes, redirects or in-flight requests.
- Record local git revision, dirty state, search code hash, profile, planned/executed counts and query-config hash; record reported total hits where available. Coverage remains first page only.
- Run offline discovery tests in GitHub Actions before acquisition.

## CDDE-P02 — corrected seed list and targeted profile
- Baseline profile: 31 requests (original 30 plus PXD068672).
- Targeted profile: 11 requests (3 focused clinical literature searches, 2 GEO searches, 6 PRIDE accessions).
- PXD068395 retained as nonhuman comparator, never a patient trajectory. See source-register.csv for verification status.
- Source register is metadata only. Zigong restricted: public documentation only. MIMIC-IV demo and MUSIC are ODbL; access does not imply permission to redistribute every derivative under a different license.
- No file-level sample counts, no synthetic generation, no automated patient extraction.
- Additional source: current SDRF human template https://sdrf.quantms.org/templates/human.html defines optional characteristics[sampling time].

## Local acceptance
Run `python -m unittest discover -s tests -p test_cdde.py -v`. Then set CDDE_EMAIL without committing it, run each profile locally to a separate output directory, and audit each run with `python discovery/scripts/audit_run.py RUN_DIRECTORY`. Review failed queries separately; integrity pass does not imply API success or clinical eligibility. A dirty Git state is expected before commit and must be recorded. Keep all raw files local.

No live requests were executed by the patch author. No GitHub write was performed. Pagination, persistent state, full text, direct repository file lists, and extraction modules remain future work. No inference of absence of public clinical evidence is justified by this search.

## Local live validation — 2026-11-27

### Offline validation

- Python 3.11.18
- CDDE unit tests: 12/12 passed
- CardioEnrich regression tests: 17/17 passed
- Existing benchmark: 32/32 expectations passed
- Existing benchmark false assertion rate: 0.0
- No detected CardioEnrich regression

### Baseline acquisition

Run ID: 20261128T044238Z-fa9a9b7c

- Planned requests: 31
- Successful requests: 31
- Failed requests: 0
- Candidate rows: 991
- Unique candidate IDs: 937
- Zenodo requests: 5/5 successful
- File integrity audit: passed
- Configured contact-email detection: negative

### Targeted acquisition

Run ID: 20261128T044833Z-17b23c66

- Planned requests: 11
- Successful requests: 11
- Failed requests: 0
- Candidate rows: 464
- Unique candidate IDs: 452
- GEO candidate rows: 158
- File integrity audit: passed
- Configured contact-email detection: negative

### Combined inventory

- Total candidate rows: 1455
- Unique source-specific candidate IDs: 1335
- Shared IDs between profiles: 54
- Additional IDs from targeted profile: 398
- Additional Europe PMC IDs: 241
- Additional GEO IDs: 157

### Provenance

Both acquisitions were executed against base commit
27f4ac8dabb0bd289c2ad88ebe60b83640a41b41
with the candidate v0.1.1 patch applied.

The working tree was correctly reported as dirty.
These are pre-commit validation experiments.

### Known limitations

- First-page acquisition only.
- Search coverage is not exhaustive.
- All 125 Zenodo candidate rows lack source_url.
- GEO results require ESummary enrichment and
  accession/record-type validation.
- All candidates remain unreviewed.
- Candidate IDs are source-specific.
- License metadata does not establish reuse permission.
- Clinical trajectories require independent verification.
- No clinical temporal reasoning benchmark is claimed.

### Next release

v0.1.2:
- Repair Zenodo URL normalization.
- Enrich GEO identifiers with ESummary.
- Validate exact accession and record type.
