# CDDE v0.1.2 candidate — metadata resolution and scheduled coverage

Base: cdde-v0.1.1, merge commit c128e24740d5d0f1c18af4fdbc628673ac0c3e27.
Status: candidate; offline validation only until local live runs are documented.

## Changes and rationale

- Zenodo: use a valid record landing page from `links.html` or `links.self_html`; otherwise construct a DOI resolver URL from the record DOI, or a record landing URL from its numeric record ID. Missing identifiers remain unknown. No concept DOI substituted for a record DOI.
- GEO: retain ESearch first-page retrieval, request ESummary for retrieved UIDs, and accept only Series (`GSE`) with titles. For the GSE59867 lookup, require the exact accession, not a related platform, curated dataset or other series. A missing exact accession is a query failure, not evidence of absence. Keep all UID resolution decisions (including unresolved or filtered UIDs) in the parent search log. Partial resolution is counted as a non-successful logical query, while valid resolved candidates are retained.
- GEO candidate identifiers change from Entrez UIDs to GSE accessions. Keep historical outputs unchanged; the logged UID/accession mapping supports a future reconciliation step. Do not interpret count differences across versions as new independent datasets.
- Every actual HTTP attempt, including retries and ESummary, is nested in its parent logical query log with stage, redacted URL, timestamp, status and response hash if available. GEO candidate rows reference the ESummary hash; the parent retains the ESearch hash. The `http_attempts` count is distinct from `executed_queries`; an HTTP response with parseable JSON is not necessarily a successful logical search.
- The audit checks nested request URLs and HTTP-attempt counts, reports GEO resolution outcomes, missing titles/URLs, and distinguishes checking a configured email from not having one available to check.
- Cloud workflow runs baseline and targeted sequentially, with separate output folders, and audits file integrity before artifact upload. It still runs on a best-effort schedule. Logical API failures and incomplete coverage must be reviewed independently of workflow success.
- No changes to CardioEnrich or clinical inference. No patient-level acquisition, synthetic data generation, pagination, or persistent registry.

## Local acceptance criteria (pending live validation)

- Both offline CDDE test modules pass; existing CardioEnrich tests and benchmark remain unchanged.
- Baseline: 31 logical queries; targeted: 11. Actual HTTP attempts may be higher because of ESummary and retries.
- Zenodo: 5 logical queries succeed; no missing Zenodo URLs among returned records with valid identifiers. Verify sampled links resolve to the intended record; fallback URLs are constructed, not independently live-verified by the parser.
- GEO: targeted exact lookup resolves GSE59867 with a title; every accepted GEO record has a GSE accession and a title. Review unresolved/filtered UIDs and any partial or failed queries. A zero-result broad search is not a failure by itself.
- Both output integrity audits pass; configured contact email absent; no credential-bearing query parameters in persisted request URLs.
- Cloud: after merge and secret configuration, verify both profiles produce separate audited artifacts before relying on scheduled execution.

## Known limitations

First-page only, no source exhaustion claim. Metadata-reported dates and rights are not verified assertion availability or reuse permission. UID/accession mappings cover only resolved UIDs from this run; no retrospective migration. GSE classification is based on provider-reported accession, not verification of human subject linkage or longitudinal clinical data. ESummary fixtures are mocked, not live payloads. No raw response archival; hashes do not recreate provider responses. All candidates remain unreviewed. External schedules and network calls are best effort; in-flight calls may outlast the freeze.

## References

- NCBI GEO programmatic access: https://www.ncbi.nlm.nih.gov/geo/info/geo_paccess.html
- NCBI GEO search fields: https://www.ncbi.nlm.nih.gov/geo/info/qqtutorial.html
- NCBI GEO accession links: https://www.ncbi.nlm.nih.gov/geo/info/linking.html
- Zenodo API documentation: https://developers.zenodo.org/

## Live validation evidence

Pending local execution. Append actual run IDs, metrics and known failures; do not replace this section with expected results.

## Local validation — 2026-11-28 CT

### Offline validation

- Python 3.11.18
- CDDE unit tests: 23/23 passed
- CardioEnrich regression tests: 17/17 passed
- Existing benchmark: 32/32 expectations passed
- False assertion rate: 0.0
- No detected CardioEnrich regression

### Targeted acquisition

Run ID: 20261129T044855Z-f51014fd

- Logical queries: 11/11 successful
- HTTP attempts with JSON: 13/13
- Candidate rows: 365
- Unique candidate IDs: 353
- Accepted GEO Series rows: 59
- Exact GSE59867 accession recovered
- Missing titles: 0
- Missing source URLs: 0
- Integrity and configured-email privacy audits passed

### Baseline acquisition

Run ID: 20261129T045703Z-a3e4ac9f

- Logical queries: 31/31 successful
- HTTP attempts with JSON: 31/31
- Candidate rows: 991
- Unique candidate IDs: 939
- Zenodo queries: 5/5 successful
- Missing titles: 0
- Missing source URLs: 0
- Integrity and configured-email privacy audits passed

### Provenance

Base commit:
c128e24740d5d0f1c18af4fdbc628673ac0c3e27

Search code SHA-256:
0c886ab7a3bbe8face0e5438c6b0e53a85a6f83fd97c805dcdbb9a0535bb3b72

Both acquisitions used the same candidate implementation.
The working tree was correctly reported as dirty.
These are pre-commit validation experiments.

### Remaining limitations

- First-page acquisition only.
- No claim of exhaustive discovery.
- Persistent deduplication not implemented.
- GEO identifier migration requires reconciliation
  with earlier numeric Entrez UID inventories.
- Source URLs populated but not individually
  verified for accessibility or reuse permissions.
- Clinical observations remain unvalidated.
- Cloud execution of both profiles remains unverified.
- Existing CardioEnrich benchmark is not a
  clinical temporal reasoning benchmark.
