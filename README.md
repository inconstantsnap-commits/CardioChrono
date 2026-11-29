# CardioChrono

**Context-aware temporal reasoning in cardiovascular biomedical knowledge graphs**

CardioChrono is a research software project investigating how longitudinal cardiovascular evidence can be represented, interpreted and revised without leaking future information into historical inferences. The primary use case is heart failure (HF) phenotype reclassification; cardio-oncology provides a secondary transfer use case. The project extends the evidence-aware, dataset-level metadata extraction work of CardioEnrich.

Developed by **Kalyani Dhusia and Zachary Furr** for the NIH Office of Data Science Strategy [It's About Time: Temporal Reasoning in Biomedical Knowledge Graphs Challenge](https://www.nih.gov/challenges/its-about-time-temporal-reasoning-biomedical-knowledge-graphs-challenge).

> Research prototype under active development. Not a clinical diagnostic, treatment recommendation or patient risk-prediction tool. The discovery engine and inherited metadata extraction module are implemented; the full temporal reasoning system and its comparative evaluation are planned, not yet demonstrated.

## Research question

Can a context-aware, provenance-preserving bitemporal knowledge graph improve the correctness, interpretability and reproducibility of longitudinal cardiovascular phenotype inference under incomplete, delayed, conflicting and evolving biomedical evidence?

The central hypothesis is that explicitly modeling biological validity, assertion-specific evidence availability and inference provenance will reduce temporally invalid conclusions compared with simpler knowledge graph representations. The incremental benefit over a conventional bitemporal baseline remains to be tested.

## Why time matters

Consider an illustrative, fully synthetic HF trajectory with an independently established HF diagnosis:

| Observation | Event date | Report available |
|---|---|---|
| LVEF 32% | Jan 10 | Jan 11 |
| LVEF 44% | Apr 10 | Apr 20 |
| LVEF 52% | Jun 10 | Jun 11 |

An as-of query on April 15 must not use the April 20 report, even though the measurement has already occurred. Later evidence may support a different phenotype under a selected HF guideline, but it must not erase earlier observations or historical inferences. The dates and values above describe a proposed test fixture, not a real patient or a generated dataset.

The system is designed to keep event time, valid interval, source availability, assertion availability and system extraction time distinct. Assertion availability is evaluated in the selected clinical, public or system knowledge context; an unknown clinical availability time must not be replaced with a publication date. Uncertain times retain bounds and granularity instead of artificial precision.

## Architecture and implementation status

```mermaid
flowchart TD
    A[Public repository metadata] --> B[CDDE: discovery and provenance]
    B --> C[Candidate screening and source verification]
    A --> D[CardioEnrich: dataset-level evidence]
    E[Verified longitudinal observations or labeled synthetic fixtures] --> F[TemporalAssertion contract]
    C --> E
    D --> F
    F --> G[Chrono Core: temporal filtering and deterministic rules]
    H[Versioned guidelines] --> G
    F --> I[OWL ontology and SHACL validation]
    G --> J[As-of answers, abstention and provenance]
    J --> K[Comparative temporal benchmark]
```

The diagram describes the target architecture, not an end-to-end system currently available. Patient, cohort, sample and dataset assertions share an intended contract but have distinct semantics; dataset-level evidence cannot establish an individual patient's clinical state.

| Component | Responsibility | Status at 2026-11-28 CT |
|---|---|---|
| CardioEnrich | Deterministic cardiovascular dataset metadata extraction and evidence states | Implemented; existing tests and demo available |
| CDDE | Public metadata retrieval, candidate identifiers, search logs, hashes and audits | Implemented; v0.1.1 cloud validated; v0.1.2 locally validated in [PR #3](https://github.com/inconstantsnap-commits/CardioChrono/pull/3) |
| Evidence screening | Source review, longitudinal linkage, clinical extraction and reuse checks | Planned / in progress; no validated patient benchmark released |
| TemporalAssertion | Context-aware time and provenance schema | Draft specification |
| Chrono Core | Deterministic temporal filtering, evidence revision and rule execution | Planned |
| Ontology / SHACL | Formal semantics and constraint validation | Planned |
| Comparative benchmark | Competency questions, reference answers and controlled comparison | Planned |

## Implemented: CardioChrono Data Discovery Engine (CDDE)

CDDE is a metadata-only discovery tool for Europe PMC, DataCite, Zenodo, NCBI GEO, ClinicalTrials.gov and PRIDE. It records source-specific candidate identifiers, query provenance, response hashes, retrieval times and file-integrity manifests. It does not automatically acquire patient records or verify clinical observations.

The v0.1.2 candidate adds Zenodo landing-page fallbacks, GEO ESearch/ESummary resolution to Series accessions, exact GSE59867 validation, per-HTTP-attempt provenance and a dual-profile cloud workflow. Local validation is documented in [PATCH-v0.1.2.md](discovery/PATCH-v0.1.2.md); see PR #3 and the repository's [tags](https://github.com/inconstantsnap-commits/CardioChrono/tags) for current release status.

### Quick start

Use Python 3.11 or later. The CDDE acquisition and audit scripts use the Python standard library.

```bash
git clone https://github.com/inconstantsnap-commits/CardioChrono.git
cd CardioChrono
python --version

# Optional Conda environment
conda env create -f discovery/environment.yml
conda activate cardiochrono-cdde
```

Run offline tests from the repository root:

```bash
python -m unittest discover -s tests -p 'test_cdde*.py' -v
python -m unittest discover -s tests -p test_cardioenrich.py -v
python tests/run_benchmark.py
```

Before live acquisition, configure a project contact email in the shell. Do not commit the address or any credentials to Git.

```bash
printf 'Crawler contact email: '
read -r CDDE_EMAIL
export CDDE_EMAIL
```

Run either or both search profiles, then audit the specific output directory. The following commands capture the printed run path and check that its manifest exists before auditing.

```bash
baseline=$(python discovery/search.py --profile baseline --out discovery/runs/baseline) && \
  test -f "$baseline/manifest.json" && \
  python discovery/scripts/audit_run.py "$baseline"

targeted=$(python discovery/search.py --profile targeted --out discovery/runs/targeted) && \
  test -f "$targeted/manifest.json" && \
  python discovery/scripts/audit_run.py "$targeted"
```

The original discovery window closes on **November 30, 2026 at 23:59 Central** (December 1, 05:59 UTC); after the configured cutoff the scraper starts no new requests. In-flight requests may finish later. The deadline is an internal research milestone, not the NIH submission deadline.

GitHub Actions uses the repository secret `CDDE_EMAIL`. Scheduled execution is best effort. The v0.1.2 workflow is intended to run baseline and targeted searches sequentially; verify both profiles and their manifests after deployment. Workflow success alone does not establish logical query success.

### Acquisition outputs

Each run writes an ignored local directory containing:

| File | Purpose |
|---|---|
| `candidates.csv` | Candidate metadata; blank fields mean unknown |
| `search_log.jsonl` | Query provenance, outcomes and response hashes |
| `manifest.json` | Version, Git revision, search configuration, counts and file checksums |

Review `failed_queries`, query coverage, metadata completeness, GEO resolution and integrity/privacy results separately. Hashes establish file integrity but do not recreate original provider responses. Candidate IDs are source-specific and may change with normalization; historical GEO UIDs require reconciliation with GSE accessions. Metadata dates and reported licenses do not establish assertion availability or reuse permission.

## Validation evidence

Snapshot of reported and archived results as of November 28, 2026 CT. The v0.1.2 results are local pre-merge experiments, not cloud or clinical benchmark results.

| Measure | v0.1.1 | v0.1.2 |
|---|---:|---:|
| CDDE unit tests | 12/12 | 23/23 |
| CardioEnrich regression tests | 17/17 | 17/17 |
| Existing metadata benchmark expectations | 32/32 | 32/32 |
| Baseline logical queries | 31/31 | 31/31 |
| Targeted logical queries | 11/11 | 11/11 |
| Baseline candidate rows | 991 | 991 |
| Targeted candidate rows | 464 | 365 |
| Targeted GEO candidate rows | 158 unresolved UID rows | 59 accepted Series rows |
| Missing baseline Zenodo source URLs | 125 | 0 |
| Local acquisition integrity audits | 2/2 | 2/2 |

The v0.1.2 targeted and baseline acquisitions recorded 13 and 31 HTTP attempts with JSON respectively. Both reported zero failed logical queries, no detected configured contact email or credential-bearing query parameters, and matching file checksums. The new GEO count reflects a normalization change, not evidence that 99 independent datasets were lost. The existing 32-expectation benchmark evaluates dataset metadata extraction only.

Validation artifacts: [`discovery/audit/`](discovery/audit/), [v0.1.1 release notes](discovery/PATCH-v0.1.1.md), [v0.1.2 candidate notes](discovery/PATCH-v0.1.2.md). Published source links still need independent spot checks; these results do not establish source exhaustion, reuse rights or clinical validity.

## In development: temporal reasoning and evaluation

- **Primary use case (HF-001):** HF phenotype reclassification over repeated LVEF measurements, delayed evidence, missing baseline measurements, corrections and differences between published guideline frameworks.
- **Transfer use case (SYN-001):** cardiovascular evidence evolution following carfilzomib exposure; biomarkers, rhythm events, imaging and hospitalization. Temporal association alone is not proof of drug causality.
- **Research-evidence demonstration:** CardioEnrich dataset-level assertions with the same provenance contract, kept separate from patient-level inference.

The planned evaluation compares four arms using equivalent source assertions and clinical definitions: static KG, event-time KG, conventional bitemporal KG and full CardioChrono. It will measure temporal correctness, abstention, conflict-versus-transition discrimination, evidence revision, historical replay and inference provenance. Reference answers require independent human review and applicable clinical input; AI-generated answers alone are not ground truth.

The ontology will describe semantics, SHACL will validate constraints, and deterministic rules will perform inference. The proposed query contract has independent event and knowledge cutoffs and an explicit knowledge context and guideline framework. Unknown availability, unsupported causal inference and rule leakage are intended negative controls.

Real public evidence, semi-synthetic stress tests and fully synthetic fixtures will be labeled and evaluated separately. The planned November 30 discovery freeze determines which real observations are usable; cohort generation is not authorized by the current draft exemplar specification.

## Roadmap and development process

| Milestone | Deliverable |
|---|---|
| CDDE v0.1.0 / v0.1.1 | Initial acquisition and API/provenance repairs; tagged |
| CDDE v0.1.2 | Metadata resolution and dual-profile scheduling; local validation complete, release/cloud gate tracked in PR #3 |
| November 30 discovery freeze | Deduplicated inventory, screening, source verification and real/semi-synthetic/synthetic decision |
| CDDE v0.2.0 | Bounded pagination, persistent registry and incremental discovery |
| CDDE v0.3.0 / v0.4.0 | Structured evidence extraction and temporal/FAIR validation |
| Chrono Core / ontology | Shared assertion contract, context-aware reasoner, OWL and SHACL |
| Temporal benchmark | Independently reviewed competency questions and four-arm evaluation |
| NIH Phase 1 | Concept document, ontology and reproducibility/compliance review |

Data discovery and Chrono Core development should proceed in parallel. The roadmap is proposed and may change after the discovery freeze. Use [GitHub Issues](https://github.com/inconstantsnap-commits/CardioChrono/issues), [pull requests](https://github.com/inconstantsnap-commits/CardioChrono/pulls) and version tags to track scope, acceptance criteria, review and release evidence. Do not commit credentials, unreviewed patient data or unrestricted raw acquisition outputs. Review rights and disclosure requirements before publishing derived data.

## Repository layout

```text
cardioenrich/               Inherited deterministic metadata extraction engine
data/seed/                  Ten real dataset records and two labeled synthetic records
data/manual/                Manual repository search inventories
discovery/                  CDDE search, merge, screening template and source register
discovery/scripts/          Acquisition scheduler and audit utility
discovery/audit/            Reviewed aggregate validation reports
discovery/runs/             Local generated acquisitions (ignored by Git)
docs/                       Research specification, design and evidence documentation
tests/                      Unit tests and inherited metadata benchmark
.github/workflows/          Benchmark and discovery workflows
demo.py                     CardioEnrich demonstration runner
cardioenrich_demo.ipynb      Original interactive demonstration
```

## Documentation

- [Plain-English CardioChrono guide](docs/CARDIOCHRONO-PLAIN-GUIDE.md)
- [Research specification (draft)](docs/CARDIOCHRONO-RESEARCH-SPEC.md)
- [CDDE usage and limitations](discovery/README.md)
- [Discovery source register](discovery/source-register.csv)
- [Muse screening prompt](discovery/MUSE-PROMPT.md)
- [CardioEnrich rule changes](docs/RULES_DIFF.md)
- [Original CardioEnrich README](docs/CARDIOENRICH-LEGACY-README.md) (preserved at the README migration)

## Attribution and license

CardioChrono was initialized from [CardioEnrich](https://github.com/kalyanidhusia/cardioenrich), authored by Kalyani Dhusia, and imported with its commit history on November 27, 2026. The divergence point is `fb084fcf88cd24c9d26945ae521c4105a7dba4b0`, tagged [`v0.0.0-base`](https://github.com/inconstantsnap-commits/CardioChrono/tree/v0.0.0-base). CardioEnrich builds on the [pxEnrich architecture](https://github.com/kalyanidhusia/pxenrich_AIagent).

The current CardioChrono repository includes an [MIT LICENSE](LICENSE) naming Zachary Furr and Kalyani Dhusia. This software license does not grant rights to third-party articles, repository records or derived patient evidence; verify their terms independently. Original source attribution and commit history remain preserved.
