# Detailed prompt — public patient-level longitudinal data search (webscraper build)

*Prepared 2026-11-27 for Dr. Kalyani Dhusia. Paste-ready: everything between the rules is one self-contained prompt for a coding assistant / developer.*

---

You are building a web scraper and data-harvesting pipeline for a biomedical research project called **CardioChrono** (NIH "It's About Time" Temporal Reasoning Challenge). Read the context carefully before writing any code.

## CONTEXT

CardioChrono is a bitemporal knowledge graph that reasons over how cardiovascular knowledge changes over time. Its evidence layer (CardioEnrich) currently holds only **dataset-level** proteomics metadata from ProteomeXchange/PRIDE — titles, keywords, announce dates for studies. What the project does **not** have, and what you are being asked to hunt for, is **patient-level longitudinal data**: the same patient observed repeatedly over time, where each observation has (a) a date or relative time, (b) a clinical value, and (c) a source we can cite.

The single most valuable data pattern is **heart-failure phenotype reclassification over time**: a patient whose ejection fraction is measured at several time points (e.g., LVEF 32% → 44% → 52%), because classifying such a patient (HFrEF vs HFimpEF vs HFpEF) requires reasoning over history, delayed reports, and corrections — exactly what the system is built to test. The secondary pattern is **cardio-oncology cardiotoxicity**: patients exposed to agents such as carfilzomib or daratumumab with serial cardiac monitoring (BNP/NT-proBNP, troponin, echo LVEF) before, during, and after therapy.

If genuinely usable public data exists, it will be used to build a small, fully provenanced evaluation set. If it does not, the project proceeds with synthetic data only — so an honest, well-documented "not found" per source is a fully acceptable and useful result. **Never** fill gaps by inventing records, and never present dataset-level study metadata as if it were patient-level data.

## DATA ELEMENTS TO LOOK FOR (per patient, per time point)

1. Patient/study identifier (de-identified public ID only) and cohort/study it belongs to.
2. Timestamp for every observation: absolute date preferred; relative day (e.g., "day 30", "month 6", "follow-up year 2") acceptable — record which form it is, plus its granularity (day / month / year).
3. LVEF (%) from echo or MRI, with modality.
4. BNP or NT-proBNP value + unit; troponin (hs-cTnT / cTnI) value + unit.
5. Therapy exposures with start/stop dates where available: drug name (especially carfilzomib, daratumumab, anthracyclines, trastuzumab), dose, cycle number.
6. Clinical events with dates: heart-failure hospitalization, atrial fibrillation episode, HF diagnosis, death.
7. Assigned phenotype labels with the date they were assigned (HFrEF / HFmrEF / HFpEF / HFimpEF), and any later **corrections, errata, or reclassifications** of earlier values or labels — corrections are as valuable as the original values.
8. Sex, age band, and HF etiology (ischemic / dilated / hypertrophic) where published.
9. For proteomics-linked cohorts: sample collection dates and the dataset accession (PXD…) the samples belong to.

## SOURCES TO SEARCH (in this order)

1. **PRIDE / ProteomeXchange sample-level metadata** — SDRF files and sample annotations attached to cardiac datasets (start from accessions PXD060431, PXD018678, PXD045677, PXD068395, PXD068397 — the last two are the same 19 patients pre/post LVAD, the only known longitudinal human cardiac proteomics design). Look for per-sample (not per-study) characteristics: sex, disease state, time point.
2. **GEO / ArrayExpress** — series and sample characteristics for longitudinal cardiac expression studies (time-course designs, pre/post treatment).
3. **PhysioNet** — only datasets under open licenses (e.g., open waveform / cardiology challenges). Note any dataset that requires credentialing (like MIMIC) in the report as "access-controlled — not scraped," do not attempt access.
4. **PMC / journal supplementary materials** — published longitudinal HF and cardio-oncology cohort papers whose supplements contain per-patient tables (search terms: "HFimpEF" cohort supplementary; "improved ejection fraction" patient-level; carfilzomib cardiotoxicity serial BNP; LVAD pre/post proteomics supplement).
5. **Zenodo, figshare, Dryad, OSF** — author-deposited per-patient datasets accompanying HF phenotyping and cardiotoxicity papers.
6. **ClinicalTrials.gov results + linked publications** — for trial cohorts with serial LVEF/biomarker reporting; results tables are aggregate, so record them as cohort-level context, not patient-level data.
7. **Guideline / registry publications** with published case-level appendices (rare; record if found).

## HARD RULES

- **Public data only.** No login walls, no credentialed datasets, no bypassing access controls, no scraping against a site's Terms of Service or robots.txt. Rate-limit politely (≥1s between requests) and identify the crawler honestly in the user agent.
- **No PHI.** Only de-identified, already-published data. If a source appears to expose identifiable information, stop, do not download it, and flag it in the report.
- **License capture is mandatory.** For every source, record the license or terms under which the data is published (CC-BY, CC0, PhysioNet license, "no license stated," etc.). Data with no stated license is reported as found-but-not-reusable.
- **Provenance on every record:** source URL, retrieval date, source publication (PMID/DOI) if any, and the exact file/table the record came from. A record without provenance is discarded.
- **Distinguish evidence levels explicitly** in the output: `patient_level`, `sample_level`, `cohort_level`, `dataset_level`. Never merge them silently.

## OUTPUT

1. One **JSONL file** of extracted records, one JSON object per observation, with fields:
   `record_id, evidence_level, patient_id (nullable), study_id, accession (nullable), field, value, unit (nullable), event_time, event_time_granularity, time_form (absolute|relative), source_type, source_url, source_publication (nullable), retrieved_date, license, notes`.
2. One **coverage report** (Markdown) with a section per source: what was searched (URLs/queries used), what was found (record counts by evidence level), 3–5 example records verbatim, the license position, and — if nothing usable was found — a plain statement of that with the reason (aggregate only / access-controlled / no timestamps / no license).
3. The scraper code itself, organized per source, with a README explaining how to re-run it and when it was last run.

## DEFINITION OF DONE

The deliverable succeeds if, for every source above, we can say one of: "usable patient-level longitudinal records found, N records, license X, file attached" — or "searched properly, nothing usable, here is why." A short, honest coverage report is worth more than a large, unverifiable dump.

---

*End of prompt. Context note for Kalyani: field names in the JSONL schema deliberately mirror the TemporalAssertion contract in the research specification, so anything the scraper finds can be adapted into the graph without re-modeling. Phase 2 planning is why license and provenance are hard requirements rather than nice-to-haves — Phase 2 evaluation must be reproducible from data we are entitled to use.*
