# CardioChrono — Research Specification v0.1

**Date:** 2026-11-27 · **Status:** Draft for joint review (Zac Furr / Kalyani Dhusia)
**Context:** NIH ODSS "It's About Time: Temporal Reasoning in Biomedical Knowledge Graphs" Challenge, Phase 1 due Jan 15, 2027.
**Lineage:** Supersedes the data-first progression in the 2026-11-25 concept outline. Adopts the corrections in Kalyani's 2026-11-27 review (ClaimsAudit A–C) and her CQ01–CQ12. Hypothesis-first ordering: reasoning failure → research questions → expected answers → ontology/logic → data generation and validation.

---

## 1. Research question

**Primary:** Can a provenance-aware, bitemporal biomedical knowledge graph improve the correctness and reproducibility of longitudinal cardiovascular phenotype inference under delayed, incomplete, conflicting and evolving clinical evidence?

**Sub-questions:**
- **RQ1 — Temporal correctness (primary experimental question):** Can the system prevent future evidence from influencing historical inferences?
- **RQ2 — State transitions:** Can the system distinguish genuine disease progression from contradictory observations?
- **RQ3 — Evidence uncertainty:** Can the system abstain appropriately when temporal or clinical evidence is insufficient?
- **RQ4 — Evidence evolution:** Can a previously inferred phenotype be revised while preserving its original reasoning history?
- **RQ5 — Generalizability:** Can the same temporal reasoning architecture operate across heart failure and cancer therapy-related cardiac dysfunction without changing its core semantics?

**Central hypothesis (falsifiable):** Explicit modeling of biological validity time, evidence-availability time and assertion provenance reduces temporally invalid cardiovascular inferences compared with static and event-time-only knowledge graph representations. No claim is made about predicting outcomes or improving survival.

## 2. Use cases

- **Primary — HF phenotype reclassification over time.** Phenotypes such as HFrEF and HFimpEF are inherently historical: HFimpEF cannot be assigned from a current measurement alone; it requires a prior reduced EF, a ≥10-point rise, and a follow-up EF above threshold. Published definitions differ between guideline frameworks, which also makes this a rule-versioning test.
- **Secondary / transfer — cardio-oncology cardiotoxicity classification** (e.g., carfilzomib/daratumumab exposure with serial biomarker and imaging evidence). Tests RQ5: same core semantics, different domain adapter.
- **Supporting demonstration — research-evidence assertions (CardioEnrich).** Shows the shared assertion contract operating over dataset-level research evidence as well as patient-level clinical observations. The two evidence types share an abstraction; they are **semantically distinct and never interchangeable** — a public proteomics dataset cannot establish a synthetic patient's clinical state.

## 3. Competency questions (drive the schema; nothing is frozen before these)

| ID | Question | Tests |
|----|----------|-------|
| CQ01 | What was the supported HF phenotype on January 20? | Historical inference |
| CQ02 | Can an April 10 measurement be used before its report is available? | Knowledge-time constraint |
| CQ03 | Does an EF improvement establish HFimpEF under the selected definition? | Historical dependency |
| CQ04 | Does a later improved EF invalidate the earlier HFrEF observation? | State transition |
| CQ05 | What if the baseline EF is missing? | Abstention |
| CQ06 | What if two imaging reports disagree on the same clinical state? | Conflict handling |
| CQ07 | What if a previously released imaging report is corrected? | Evidence revision |
| CQ08 | What if the imaging date is known only to the month? | Temporal uncertainty |
| CQ09 | Would the inference change under a different guideline definition? | Rule versioning |
| CQ10 | Which observations and reasoning steps produced the answer? | Inference provenance |
| CQ11 | Can a revised assertion be excluded from a query predating its revision? | Historical reproducibility |
| CQ12 | Can the same core reasoner handle time-dependent cardiotoxicity classification? | Transferability |

(These expand and supersede CQ1–CQ5 of the 2026-11-25 outline.)

## 4. Assertion schema v2 — TemporalAssertion

One contract, two subject families. Extends CardioEnrich's `EvidenceAssertion` (field, value, status, scope, confidence, evidence_text, source_type, source_url, extracted_by) rather than replacing it.

**Identity and subject**
- `assertion_id`
- `subject_id` + `subject_type` ∈ {Patient, Dataset, Cohort, Sample} — patient-level and dataset-level assertions share the contract but keep distinct semantics, scopes and inference roles.

**Content**
- `field` — for dataset assertions, CardioEnrich's 11 `EVIDENCE_FIELDS`; for patient assertions, a clinical observation set (lvef_percent, bnp, nt_probnp, troponin, therapy_exposure incl. agent/dose, rhythm_event, hospitalization, hf_phenotype, …).
- `value`, `status` ∈ {asserted, unknown, mixed, conflicting, abstained, not_evaluable} (inherited unchanged — abstention is a first-class answer), `confidence`, `evidence_text`, `source_type`, `source_url`, `extracted_by` (rule id + version, or curator).

**Time — five distinct stamps (ClaimsAudit A)**
- `event_time` — when the observation/event occurred (for a sample: collection date).
- `valid_interval` — the interval over which the asserted state holds, with **earliest/latest bounds and granularity** for uncertain times (CQ08); never force a precise timestamp the evidence does not support.
- `source_availability_time` — when the *source* became available (for a dataset, its announce_date — a dataset-level anchor only).
- `assertion_availability_time` — when *this specific assertion* became available (annotation added, report released, correction published). **This is the knowledge-time used for leakage gating.**
- `system_extraction_time` — when our pipeline ingested/extracted it.

**Relations and provenance**
- `supports` / `refines` / `contradicts` / `supersedes` → assertion_ids. Evidence evolution exists **only** where an explicit relation over a shared proposition is asserted — never inferred from chronology alone (ClaimsAudit B).
- Derived assertions carry an **inference provenance tuple**: source assertion_ids + rule identifier/version + the timestamps used, sufficient to replay the derivation exactly (CQ10).

## 5. Temporal reasoning contract

- **As-of semantics:** every query is `answer(question, as_of_event_time, as_of_knowledge_time)`. Only assertions with `assertion_availability_time ≤ as_of_knowledge_time` may be used. Any use of later-available evidence is a **leakage violation** (CQ02, CQ11).
- **Invariants (pass/fail):** future-information leakage = 0; inference provenance completeness = 100%; historical replay reproducibility = 100%; ontology logical consistency = pass.
- **Abstention:** when evidence is missing, insufficient, or irreconcilably conflicting, the system returns the appropriate abstention status with its provenance — it never guesses (CQ05).
- **Conflict vs transition:** contradictory observations about the *same* state/interval = conflict; sequential change across valid intervals = transition. A later improved EF does **not** invalidate an earlier HFrEF observation (CQ04, CQ06).
- **Revision without erasure:** corrections are new assertions linked by `supersedes`; originals are never overwritten, and queries predating the correction exclude it (CQ07, CQ11).
- **Rule versioning:** phenotype definitions are versioned objects (guideline framework + version); every derived assertion records the rule version used (CQ09).
- **Boundary contract:** the OWL ontology carries semantics; a deterministic rule engine carries inference; SHACL carries validation. No unconstrained LLM inference in the reasoning path.

## 6. Baselines and evaluation

Four arms over **equivalent source assertions and clinical definitions**:

| Arm | Event time | Knowledge time | Full Chrono reasoning |
|-----|:---:|:---:|:---:|
| A. Static KG | — | — | — |
| B. Event-time KG | ✓ | — | — |
| C. Conventional bitemporal baseline | ✓ | ✓ | — |
| D. Chrono | ✓ | ✓ | ✓ |

Arm C is the honest test: if plain bitemporal filtering matches Chrono, Chrono's extra machinery has not earned its place. At least one arm should be formulated with an established temporal reasoner / standard temporal logic for comparison.

**Metrics:** the three invariants above (pass/fail), plus measured-and-reported (not pass/fail): temporal inference correctness, correct abstention, conflict-vs-transition discrimination, evidence-revision correctness — all against reference answers — and the incremental benefit of D over C.

**Independent validation (anti-circularity):** AI may generate scenarios, ontology code and draft rules; it must **not** be the sole author of reference answers. Reference answers are reviewed independently (Kalyani; clinician advisors — Dr. Bagchi / cardio-oncology contact — for the clinical cases). An AI-use log is maintained from day one for the challenge's disclosure fields.

**Synthetic suite:** 40 trajectories = 8 categories × 5 (normal progression; delayed evidence; conflicting observations; missing/incomplete; corrections/revisions; uncertain timing; rule-version changes; cardio-oncology transfer). Start with ONE trajectory (HF-001, §7) plus its counterexamples; expand only after the reasoning contract is stable. The suite is a reasoning test suite, **not** clinical validation.

## 7. Worked example — HF-001 (to be built first)

Synthetic patient with an independently established HF diagnosis:

| Date | Event | Available to the system |
|------|-------|-------------------------|
| Jan (t0) | Echo: LVEF 32% | Report released promptly |
| Apr 10 | Echo performed: LVEF 44% | **Report not released until later** — must not be used by any query dated before its release (CQ02) |
| Jun (t1) | Echo: LVEF 52% | Report released promptly |

- Query "phenotype as of Jan 20" → **HFrEF** (only the 32% observation is available).
- Query "phenotype as of Jun 1, knowledge as of Jun 1" → **HFimpEF** under the simplified definition (prior EF ≤40%, rise ≥10 points, follow-up EF >40%) — with the not-yet-available observations explicitly excluded and the exclusion shown in the provenance trace.
- Counterexamples to ship with it: baseline EF missing (→ abstain, CQ05); the Apr report corrected after release (→ revision path, CQ07/CQ11); imaging date known only to the month (→ bounded interval, CQ08).

## 8. Phase 2 forward-compatibility (decided now, not later)

- Phase 2 judging is participant-computed evaluation against a defined static-KG baseline — the four-arm design and reference-answer suite are built to that shape from the start, so Phase 1 artifacts carry forward instead of being rebuilt.
- The assertion contract and as-of query semantics are the stable API; adapters (CardioEnrich, synthetic generator, any public-data adapter) plug in underneath it.
- A parallel public-data search (see the scraper prompt, separate document) hunts for real patient-level longitudinal data with reusable licensing. If found and licensable, it enters through the same contract; if not, the program proceeds synthetic-only — the architecture does not depend on the outcome.

## 9. Schedule (Nov 27, 2026 – Jan 15, 2027)

- **Nov 27 – Dec 3:** Freeze this specification — research question, use cases, CQs, IP/compliance assumptions. *(Dec 5 checkpoint: confirm the two-person team can carry the ontology work.)*
- **Dec 4 – 10:** Temporal ontology — assertion semantics, valid/availability time, revision, uncertainty, reasoning rules.
- **Dec 11 – 18:** First working demonstration — HF-001 replay + representative failure cases.
- **Dec 19 – 27:** Comparative validation — four arms, independently reviewed reference answers, adversarial temporal tests.
- **Dec 28 – Jan 5:** Transferability (cardio-oncology) + ontology audit — reasoner pass, provenance review, reproducibility checks.
- **Jan 6 – 10:** Submission draft complete (10-page PDF + ontology file) — internal target.
- **Jan 11 – 15:** Independent review, written-rule verification, final submission buffer. **Hard deadline Jan 15, 2027, 11:59 PM ET.**

## 10. Open items

- **Adversarial novelty search** (bitemporal semantic reasoning prior art). Preliminary competitors already identified: Temporal Cohort Logic (2023), Advanced Cohort Engine (2021), InfEHR (2025), longitudinal congenital heart disease KG (2026), longitudinal HFpEF phenotyping (2026), LLM-enabled HF decision support with case replay (2026). Contribution claim, if any, is the *integration and formal evaluation* — a candidate claim, not an established one.
- **IP / ownership / compliance checklist:** CardioEnrich ownership (personal vs institutional), authorization for the imported history (given by Kalyani 2026-11-27, with MIT chosen for CardioChrono), prize-eligibility and distribution under the written rules, federal-funds firewall (all challenge effort nonfederal, evenings, personal equipment — confirmed by Kalyani 2026-11-26), AI-use disclosure.
- **Ontology lead:** none named; Dec 5 checkpoint decides whether the two-person team carries it.
