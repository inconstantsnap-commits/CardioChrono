# CardioChrono — Synthetic Trajectory Spec v0.2 (DRAFT)
Revised 2026-11-28 from v0.1 (the SYN-001 draft spec sent to Kalyani
2026-11-28), incorporating Kalyani's responses of 2026-11-28 to the six
open clinical questions and her architecture changes. All clinical
parameters below are PROPOSED SYNTHETIC PARAMETERS, subject to
independent clinician review — none is a clinical claim.

Use-case order (Kalyani, 2026-11-28, consistent with
CARDIOCHRONO-RESEARCH-SPEC.md): HF-001 (longitudinal HF phenotype
reclassification) is the PRIMARY scientific use case; SYN-001
(carfilzomib-associated cardiovascular evidence evolution) is the
SECONDARY / transfer use case specified here.

## 0. Scope and guardrails (unchanged from v0.1 unless noted)
- ONE exemplar patient first (SYN-001). Cohort generation is a separate
  decision. Do NOT generate a large synthetic cohort.
- Fully synthetic, no PHI, synthetic timelines only.
- Uncertainty rule: never force precise timestamps; every event carries
  earliest/latest bounds and may carry an open interval. Day offsets are
  illustrative spacing; the ORDER and the values are the fixed part.
- Three clocks minimum on every event (architecture change, v0.2):
  event time (when it happened), valid interval (the span the fact is
  about), and assertion availability (when this assertion became
  available to a given knowledge context). Knowledge time is never
  backdated to event time.

## 1. Knowledge contexts (NEW, v0.2)
Assertions are evaluated inside a knowledge context; the same event can
be available in one context and not another.
- Clinical context: what the treating team could know (chart availability).
- Public context: what the published/released record shows (dataset
  announce dates, publication dates).
- System context: what CardioChrono has actually ingested and processed.
Queries carry INDEPENDENT event-time and knowledge-time cutoffs per
context. Simulated availability (this spec) is explicitly distinguished
from real-source availability (CDDE-acquired records) and the two are
never silently mixed.

## 2. Exemplar patient SYN-001 — event table v0.2
Changes from v0.1 marked ▲. Fixed values from the tutorial example;
Kalyani's additions marked (K).

| # | Event | Chrono class | Fields & values | event_time | availability | Uncertainty |
|---|---|---|---|---|---|---|
| t−1 ▲(K) | Pre-treatment BNP | BiomarkerObservation | BNP 80 pg/mL (baseline, pre-therapy) | Day −2 | +1 day illustrative (lab lag, experimental parameter) | [date − 2d, date + 2d] |
| t0 | Therapy start | TreatmentExposure / CardioOncologyExposure | therapy = carfilzomib; dose/cycle TBD (clinician to set) | Day 0 | Day 0 (prescription record) | exact day, or [Day 0, Day +1] |
| t1 | BNP follow-up | BiomarkerObservation | BNP 320 pg/mL — a SEPARATE observation from t−1, not a threshold crossing (see §3.1) | Day +14 | +1 day illustrative | [date − 2d, date + 2d] |
| t2 | Troponin | BiomarkerObservation | troponin 0.012 ng/mL (12 ng/L); ▲ type, assay, upper reference limit = REQUIRED fields, currently UNSPECIFIED (§3.2) | Day +21 | +1 day illustrative | [date − 2d, date + 2d] |
| t3 | AF episode | OutcomeEvent (CV event) | AF, paroxysmal; ▲ clinician-confirmed ECG evidence; illustrative episode duration 2 hours, spontaneously terminating; onset / detection / confirmation times recorded SEPARATELY (§3.3) | Day +35 | detection + confirmation lag, illustrative | onset open interval: [last normal ECG, first AF ECG] |
| t4 | Echo result | ImagingObservation | LVEF 55% — a preserved-EF MEASUREMENT; no HFpEF inference (§3.4); guideline framework + version recorded as fields | Day +42 | +2 days illustrative (report lag) | [date − 2d, date + 2d] |
| t5 | HF hospitalization — ADMISSION | OutcomeEvent | per published endpoint definitions (§3.5): unscheduled admission, documented HF diagnosis, symptoms/signs, HF-directed treatment, length of stay recorded | Day +56 | admission record | exact admission date |
| t6 ▲(K) | HF diagnostic confirmation | ClinicalStateAssertion | HF diagnosis confirmed on the assembled evidence (t−1…t5); an INFERRED state, versioned, with its evidence dependencies listed (§4) | Day +57 | Day +57 | — |
| t7 ▲(K) | Hospitalization — DISCHARGE | OutcomeEvent | discharge, separate event from admission (§3.5) | Day +59 | discharge record | exact date |

## 3. The six open questions — Kalyani's proposed answers (2026-11-28)
All six remain subject to independent clinician review.

1. **BNP.** Retain 80 and 320 pg/mL as two separate observations. 320 is
   NOT a universal HF threshold. The rise supports a cardiovascular
   risk signal, not an HF diagnosis. The v0.1 wording "HF unlikely" is
   REPLACED: the supported state is "insufficient evidence to establish
   or exclude HF."
2. **Troponin.** Retain 0.012 ng/mL (12 ng/L). Add required fields:
   troponin type, assay, upper reference limit, interpretation. Until
   those are specified, myocardial injury is classified NOT EVALUABLE.
3. **AF.** Clinician-confirmed ECG evidence. Illustrative fixture: a
   two-hour episode terminating spontaneously. Onset uncertainty,
   detection time, and confirmation time are three separate fields.
4. **LVEF.** Retain 55% as a preserved-EF measurement. Do NOT
   automatically infer HFpEF. EF category and longitudinal HF phenotype
   are separate axes. Guideline framework and version are recorded
   fields (see §6 register), never assumed.
5. **Hospitalization.** Basis: published cardiovascular endpoint
   definitions (Hicks et al.). Required elements: unscheduled
   admission, documented HF diagnosis, relevant symptoms/signs,
   HF-directed treatment, duration of stay. Admission and discharge
   are separate events (t5, t7).
6. **Knowledge-time lags.** Retain NONZERO delays. They are
   experimental parameters for testing temporal reasoning, NOT
   measured clinical turnaround times, and are labelled as such.

## 4. States: observed vs inferred (architecture change, v0.2)
- Observed measurements (BNP values, troponin value, ECG, LVEF) are
  never rewritten. Inferred clinical states (risk signal, HF
  confirmation) are separate, versioned TemporalAssertions that cite
  their evidence dependencies.
- Risk-state chain for SYN-001: as of t2, the supported inferred state
  is "insufficient evidence to establish or exclude HF; BNP rising —
  monitor" (evidence: t−1, t0, t1, t2 only). After t6, that state is
  SUPERSEDED by the t6 confirmation state. The t2 state is never
  deleted and never relabelled false — it was the right answer with
  what was knowable then.
- Change taxonomy (must be distinguished in the model): biological
  progression, source correction, contradiction, supersession. The
  t2 → t6 transition is progression + supersession, NOT a contradiction.
- No causal inference from temporal sequence alone: "B followed A"
  never licenses "A caused B" (e.g., carfilzomib exposure and the AF
  episode are temporally ordered, not causally asserted).
- Every inferred relation carries a provenance tuple (source assertion
  + timestamps + rule/model step) and historical inference versions are
  preserved: replaying a past query date reproduces the past answer
  exactly.

## 5. Assertion / record shape (v0.2)
As v0.1 §3, with these changes:
- hasEventTime, hasValidInterval, hasAssertionAvailability recorded as
  three distinct fields; availability is per knowledge context (§1).
- availabilityKind: simulated | real-source (never mixed silently).
- hasEvidenceState: asserted → unknown (explicit abstention) →
  evidence-supported → corrected / superseded → contradicted.
- supersedes / contradicts / corrects links typed per the §4 taxonomy.
- GuidelineRecommendation cites an entry of the §6 guideline register
  (framework, version, publication date), never a bare "v1.0/v2.0".

## 6. Guideline register (NEW, v0.2)
Each entry: framework, version, publication date, rule definition,
implementation version. Initial entries (Kalyani, 2026-11-28):
- ESC Cardio-Oncology Guidelines, 2022. DOI 10.1093/eurheartj/ehac244.
- AHA/ACC/HFSA Heart Failure Guideline, 2022. DOI 10.1016/j.jacc.2021.12.012.
- ACC/AHA/ACCP/HRS Atrial Fibrillation Guideline, 2023. DOI 10.1016/j.jacc.2023.08.017.
- ESC Atrial Fibrillation Guidelines, 2024. DOI 10.1093/eurheartj/ehae176.
- Fourth Universal Definition of Myocardial Infarction, 2018. DOI
  10.1016/j.jacc.2018.08.1038 — historical framework; check subsequent
  versions before locking rules.
- Hicks et al., Cardiovascular and Stroke Endpoint Definitions for
  Clinical Trials. DOI 10.1016/j.jacc.2017.12.048 (basis for §3.5).
- Cornell et al., 2019, proteasome-inhibitor cardiac events. PMID
  31188726; PMCID PMC9798911 (clinical grounding for the SYN-001
  scenario).

## 7. Validation tests (v0.1 §4, carried forward + one addition)
1. Future-leakage: as-of-t2 query returns the t2 state; any use of
   t3–t7 evidence fails the run.
2. Stale-state: a post-t6 query must not return the t2 state as current.
3. Apparent conflict resolved by time: t2 state vs t6 state is
   supersession, not contradiction.
4. Uncertain-interval: [t−2d, t+2d] events still answer as-of queries
   correctly.
5. Guideline-version: recommendation context follows the register entry
   in force at the query date.
6. Provenance trace: one full trace producible for the t6 state.
7. ▲ Context separation: a query in the public context must not use
   assertions only available in the clinical or system context, and
   vice versa.

## 8. Deliberately NOT in this spec (unchanged)
Cohort generation parameters; the PRIDE-proteomics dataset-evidence
layer (PXD060431, PXD018678, PXD068397 human candidate, PXD045677 —
PXD068395 is rat, nonhuman comparator only, per the species-verified
CDDE source register); any real patient data or clinical thresholds
presented as fact.

## 9. Status
v0.2 DRAFT for the shared record. Next: Kalyani's assessment reply
(2026-11-28) is incorporated; specification locks after her review of
this revision and independent clinician review of §3. Generation of
even the single exemplar waits for the lock.
