# CardioChrono — Clinical Expert Consultation (v0.1.1): item/option → Google Sheet header mapping

Frozen 2026-12-01. Note (verified against the live Sheet, 2026-12-01): the response Sheet carries one legacy empty column, "Years of clinical experience" (column F), inherited from the v0.1.0 draft structure. The field was removed in v0.1.1 and no v0.1.1 response will populate that column; it is not part of the v0.1.1 instrument. All other headers below were read directly from the Sheet after the end-to-end dummy test and match the frozen v0.1.1 stems.

Live form (v0.1.1, edited in place per Zac's 2026-12-02 direction): https://docs.google.com/forms/d/e/1FAIpQLSfXAyEycBiEU9SO1QyqaVB37nOX4DFCX6MAcKYoj30p6bcJfA/viewform
Response Sheet: https://docs.google.com/spreadsheets/d/1mmiNhYGdib9LZKkpNOPvf2NvGqhS7F8ur0QUlHdzLww/edit
VERSION NOTE: this Sheet's first response (R. Bagchi, UAMS, 2026-12-01) was answered under the v0.1.0 draft wording, before the v0.1.1 edits were applied in place; all later responses are v0.1.1. Do not pool her row with v0.1.1 rows without noting the version difference. A v0.1.1 duplicate form built 2026-12-01 was closed unused (0 responses) and superseded by this in-place route.
 The Google Form's question titles are the Sheet headers (Form Responses 1). Profile headers precede question headers after the Timestamp column.

## Profile fields (Sheet headers, in order)
- Timestamp
- Full name (required)
- Professional email (required)
- Affiliation / institution
- Primary area of expertise
- Prior involvement or potential conflict
- Acknowledgement permission
- Consent

## Questions
### HF01 — Sheet header: "An adult has a single LVEF measurement of 55%. No symptoms, signs, filling-pressure evidence or HF history are supplied. What can be concluded?"
- A: HFpEF is established
- B: Preserved LVEF is documented; HF cannot be established or excluded
- C: HF is ruled out
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise

### HF02 — Sheet header: "An adult has established HF and LVEF 32% on an available echocardiography report. Which EF-based category is supported at this time?"
- A: HFmrEF
- B: HFrEF
- C: HFpEF
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise

### HF03 — Sheet header: "Established HF, prior LVEF 35%, subsequent LVEF 42%; both measurements available, distinct and reliable. Under the 2021 Universal Definition, does this meet HFimpEF criteria?"
- A: Yes
- B: No
- C: Additional clinical information is required to apply this definition to the stated trajectory.
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise

### HF04 — Sheet header: "Same hypothetical trajectory: established HF, LVEF 35% then 42%. Under the 2022 AHA/ACC/HFSA guideline, does it meet HFimpEF criteria?"
- A: No
- B: Yes
- C: Additional clinical information is required to apply this definition to the stated trajectory.
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise

### HF05 — Sheet header: "Established HF, LVEF 32% then 44%, both reports available. Under both named frameworks, which longitudinal interpretation is most appropriate?"
- A: Classify only the latest EF category and omit the longitudinal phenotype
- B: The supplied evidence is insufficient to assign a longitudinal phenotype.
- C: HFimpEF criteria are met; prior reduced EF remains part of the history
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise

### TM01 — Sheet header: "On Apr 15, using only clinical evidence available through Apr 15, what may be used to evaluate EF improvement?"
- A: The Apr 10 measurement, because it occurred before Apr 15
- B: Only the earlier available EF report; improvement is not yet established
- C: The June measurement, if it is known retrospectively
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise

### TM02 — Sheet header: "On Apr 20 after release of the Apr report, with event and clinical knowledge cutoffs Apr 20, which longitudinal label is supported under the 2021 Universal Definition?"
- A: HFimpEF
- B: HFpEF
- C: No improvement can be assessed
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise

### TM03 — Sheet header: "In a separate hypothetical scenario, EF 49% was measured years before EF 37% and an explicit HF diagnosis. Earlier symptoms, signs and HF diagnosis are unknown. How should the earlier time point be labeled?"
- A: Confirmed HFmrEF
- B: Confirmed absence of HF
- C: EF observation documented; earlier HF status unknown
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise

### TM04 — Sheet header: "Two reports about the same examination and clinical state give EF 34% and 54%; neither is documented as a correction. What should the system do before assigning a phenotype?"
- A: Average the values and assign a category
- B: Preserve both and flag the discrepancy for review
- C: Automatically use the higher value
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise

### TM05 — Sheet header: "An EF report available before Apr 30 is corrected on May 1. When reconstructing what the clinical team could have known on Apr 30 (rather than assessing the earlier event using today's corrected evidence), how should the system handle the two report versions?"
- A: Use the original evidence available on Apr 30; retain the correction for later queries
- B: Retroactively replace the original everywhere
- C: Treat the correction as biological disease progression
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise

### CO01 — Sheet header: "At Day 15, the two BNP measurements are available but no sufficient HF diagnostic evidence is supplied. What is the best interpretation?"
- A: The BNP rise establishes HF
- B: HF is unlikely and can be excluded
- C: The rise warrants assessment; HF is not established or excluded by this alone
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise

### CO02 — Sheet header: "At Day 22 the troponin result is available, but type, assay and upper reference limit are not supplied. Can myocardial injury be classified from the value alone?"
- A: Not evaluable from the provided information
- B: Yes, acute MI is established
- C: Yes, the value is normal across all assays
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise

### CO03 — Sheet header: "On Day 35 an ECG records an approximately two-hour intermittent arrhythmia episode that terminates spontaneously. On Day 36 a clinician visually interprets the ECG and confirms atrial fibrillation. Which description is most appropriate, assuming the stated documentation?"
- A: Persistent AF
- B: Paroxysmal AF; recording and confirmation times should be recorded separately
- C: AF confirmed, but its temporal pattern cannot be classified from the supplied episode history.
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise

### CO04 — Sheet header: "At Day 44 the LVEF report shows 55%. No adequate additional HF diagnostic evidence is available. What does the result support?"
- A: Confirmed HFpEF
- B: No HF or cardiotoxicity of any type is possible
- C: Preserved EF; HFpEF is not established from EF alone
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise

### CO05 — Sheet header: "A carfilzomib prescription is documented on Day 0, but no administration record is supplied. How should exposure be represented?"
- A: Prescription and confirmed administration distinguished; administration unknown
- B: Administration confirmed at the prescription time
- C: Drug exposure definitely never occurred
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise

### EP01 — Sheet header: "At the unplanned admission on Day 56, HF diagnosis, supporting symptoms/findings, HF-specific treatment and the required stay duration are not yet established in the available record. Can the complete HF hospitalization endpoint under the named Hicks et al. framework be established at this cutoff?"
- A: Yes, all criteria are established by admission alone
- B: No; admission is known but the endpoint awaits sufficient evidence
- C: Yes, if HF is suspected even without the remaining endpoint evidence.
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise

### EP02 — Sheet header: "By Day 59 the record documents an unplanned admission with HF as the primary diagnosis, new or worsening dyspnea, pulmonary crackles and peripheral edema, chest imaging showing pulmonary congestion, initiation of intravenous diuretic treatment for HF, and a hospital stay exceeding 24 hours. Under the Hicks et al. endpoint definition, is this sufficient for a proposed HF hospitalization test scenario?"
- A: Yes, the documented elements support the endpoint
- B: No, additional LVEF evidence is required
- C: No, further endpoint evidence is required (please specify if possible).
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise

### EP03 — Sheet header: "For this question only, assume that carfilzomib administration on Day 0 is independently documented. AF is confirmed subsequently. Does temporal sequence alone establish drug causation?"
- A: Yes, confirmed administration followed by AF establishes causation
- B: The temporal relationship is compatible with a possible association but does not establish causation
- C: The sequence excludes a drug-related association.
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise

### EP04 — Sheet header: "A case report is published later than the clinical events, but the original clinical report-release dates are unknown. What may be used as the clinical knowledge time?"
- A: Publication date as the clinical release date
- B: Unknown unless independently documented; keep public availability separate
- C: Event date as the clinical release date
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise

### EP05 — Sheet header: "Considering the proposed SYN-001 measurements and timeline, including the hospitalization vignette, how plausible is the sequence as a research test scenario, allowing for missing clinical information? Do not assume that prescription proves administration or that temporal sequence proves causation."
- A: Plausible as stated for a reasoning fixture
- B: Plausible with revisions (optional comment identifies what)
- C: Not clinically plausible as stated
- N: None of the listed interpretations is adequate (optional comment)
- U: Unsure how to interpret the question
- X: Outside my expertise
