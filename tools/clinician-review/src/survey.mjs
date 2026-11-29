export default {
  "id": "cardiochrono-clinician-review",
  "version": "0.1.0-draft",
  "title": "CardioChrono | Clinical review",
  "references": {
    "UHF21": {
      "label": "Universal Definition of Heart Failure (2021)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33663906/"
    },
    "AHA22": {
      "label": "AHA/ACC/HFSA HF guideline (2022)",
      "url": "https://doi.org/10.1016/j.jacc.2021.12.012"
    },
    "ESC22": {
      "label": "ESC cardio-oncology guideline (2022)",
      "url": "https://doi.org/10.1093/eurheartj/ehac244"
    },
    "AF23": {
      "label": "ACC/AHA/ACCP/HRS AF guideline (2023)",
      "url": "https://doi.org/10.1016/j.jacc.2023.08.017"
    },
    "AF24": {
      "label": "ESC AF guideline (2024)",
      "url": "https://doi.org/10.1093/eurheartj/ehae176"
    },
    "MI18": {
      "label": "Fourth Universal Definition of MI (2018; historical framework)",
      "url": "https://doi.org/10.1016/j.jacc.2018.08.1038"
    },
    "END18": {
      "label": "Hicks et al., cardiovascular endpoint definitions",
      "url": "https://doi.org/10.1016/j.jacc.2017.12.048"
    }
  },
  "pages": [
    {
      "title": "Heart failure definitions",
      "intro": "Consider the stated published frameworks, not necessarily the most recent clinical guidance. All scenarios are hypothetical review vignettes, not actual patients.",
      "references": [
        "UHF21",
        "AHA22"
      ],
      "questions": [
        {
          "id": "HF01",
          "prompt": "An adult has a single LVEF measurement of 55%. No symptoms, signs, filling-pressure evidence or HF history are supplied. What can be concluded?",
          "options": [
            {
              "id": "A",
              "label": "HFpEF is established"
            },
            {
              "id": "B",
              "label": "Preserved LVEF is documented; HF cannot be established or excluded"
            },
            {
              "id": "C",
              "label": "HF is ruled out"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "HF02",
          "prompt": "An adult has established HF and LVEF 32% on an available echocardiography report. Which EF-based category is supported at this time?",
          "options": [
            {
              "id": "A",
              "label": "HFmrEF"
            },
            {
              "id": "B",
              "label": "HFrEF"
            },
            {
              "id": "C",
              "label": "HFpEF"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "HF03",
          "prompt": "Established HF, prior LVEF 35%, subsequent LVEF 42%; both measurements available, distinct and reliable. Under the 2021 Universal Definition, does this meet HFimpEF criteria?",
          "options": [
            {
              "id": "A",
              "label": "Yes"
            },
            {
              "id": "B",
              "label": "No"
            },
            {
              "id": "C",
              "label": "The definition cannot distinguish this pattern"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "HF04",
          "prompt": "Same hypothetical trajectory: established HF, LVEF 35% then 42%. Under the 2022 AHA/ACC/HFSA guideline, does it meet HFimpEF criteria?",
          "options": [
            {
              "id": "A",
              "label": "No"
            },
            {
              "id": "B",
              "label": "Yes"
            },
            {
              "id": "C",
              "label": "Only if a third EF measurement exceeds 50%"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "HF05",
          "prompt": "Established HF, LVEF 32% then 44%, both reports available. Under both named frameworks, which longitudinal interpretation is most appropriate?",
          "options": [
            {
              "id": "A",
              "label": "The earlier HFrEF observation was necessarily incorrect"
            },
            {
              "id": "B",
              "label": "HFpEF replaces all prior HF history"
            },
            {
              "id": "C",
              "label": "HFimpEF criteria are met; prior reduced EF remains part of the history"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        }
      ]
    },
    {
      "title": "Timing, progression and revision",
      "intro": "Assume a hypothetical HF-001 timeline: established HF; Jan 10 echo EF 32%, report Jan 11; Apr 10 echo EF 44%, report Apr 20; Jun 10 echo EF 52%, report Jun 11. Treat these dates as exact illustrative days. Questions specify the query cutoff.",
      "references": [
        "UHF21",
        "AHA22"
      ],
      "questions": [
        {
          "id": "TM01",
          "prompt": "On Apr 15, using only clinical evidence available through Apr 15, what may be used to evaluate EF improvement?",
          "options": [
            {
              "id": "A",
              "label": "The Apr 10 measurement, because it occurred before Apr 15"
            },
            {
              "id": "B",
              "label": "Only the earlier available EF report; improvement is not yet established"
            },
            {
              "id": "C",
              "label": "The June measurement, if it is known retrospectively"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "TM02",
          "prompt": "On Apr 20 after release of the Apr report, with event and clinical knowledge cutoffs Apr 20, which longitudinal label is supported under the 2021 Universal Definition?",
          "options": [
            {
              "id": "A",
              "label": "HFimpEF"
            },
            {
              "id": "B",
              "label": "HFpEF"
            },
            {
              "id": "C",
              "label": "No improvement can be assessed"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "TM03",
          "prompt": "In a separate hypothetical scenario, EF 49% was measured years before EF 37% and an explicit HF diagnosis. Earlier symptoms, signs and HF diagnosis are unknown. How should the earlier time point be labeled?",
          "options": [
            {
              "id": "A",
              "label": "Confirmed HFmrEF"
            },
            {
              "id": "B",
              "label": "Confirmed absence of HF"
            },
            {
              "id": "C",
              "label": "EF observation documented; earlier HF status unknown"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "TM04",
          "prompt": "Two reports about the same examination and clinical state give EF 34% and 54%; neither is documented as a correction. What should the system do before assigning a phenotype?",
          "options": [
            {
              "id": "A",
              "label": "Average the values and assign a category"
            },
            {
              "id": "B",
              "label": "Preserve both and flag the discrepancy for review"
            },
            {
              "id": "C",
              "label": "Automatically use the higher value"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "TM05",
          "prompt": "A source corrects an erroneous EF report on May 1. What is the appropriate treatment of a historical clinical query with knowledge cutoff Apr 30?",
          "options": [
            {
              "id": "A",
              "label": "Use the original evidence available on Apr 30; retain the correction for later queries"
            },
            {
              "id": "B",
              "label": "Retroactively replace the original everywhere"
            },
            {
              "id": "C",
              "label": "Treat the correction as biological disease progression"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        }
      ]
    },
    {
      "title": "Cardio-oncology transfer scenario",
      "intro": "Hypothetical SYN-001 draft: Day −2 BNP 80 pg/mL; Day 0 carfilzomib prescription; Day 14 BNP 320 pg/mL; Day 21 troponin 0.012 ng/mL (12 ng/L), report Day 22; Day 35 ECG-documented AF, confirmation Day 36; Day 42 LVEF 55%, report Day 44. These values and delays are proposed review parameters, not measured clinical turnaround times.",
      "references": [
        "ESC22",
        "AF23",
        "AF24",
        "MI18"
      ],
      "questions": [
        {
          "id": "CO01",
          "prompt": "At Day 15, the two BNP measurements are available but no sufficient HF diagnostic evidence is supplied. What is the best interpretation?",
          "options": [
            {
              "id": "A",
              "label": "The BNP rise establishes HF"
            },
            {
              "id": "B",
              "label": "HF is unlikely and can be excluded"
            },
            {
              "id": "C",
              "label": "The rise warrants assessment; HF is not established or excluded by this alone"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "CO02",
          "prompt": "At Day 22 the troponin result is available, but type, assay and upper reference limit are not supplied. Can myocardial injury be classified from the value alone?",
          "options": [
            {
              "id": "A",
              "label": "Not evaluable from the provided information"
            },
            {
              "id": "B",
              "label": "Yes, acute MI is established"
            },
            {
              "id": "C",
              "label": "Yes, the value is normal across all assays"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "CO03",
          "prompt": "A clinician confirms AF on ECG on Day 36; the episode is reported to last two hours and terminate spontaneously. Is the proposed description of a paroxysmal AF episode clinically reasonable, assuming the stated documentation?",
          "options": [
            {
              "id": "A",
              "label": "No, AF must last at least 24 hours"
            },
            {
              "id": "B",
              "label": "Yes, as an illustrative episode; onset and confirmation remain distinct"
            },
            {
              "id": "C",
              "label": "No, spontaneous termination excludes AF"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "CO04",
          "prompt": "At Day 44 the LVEF report shows 55%. No adequate additional HF diagnostic evidence is available. What does the result support?",
          "options": [
            {
              "id": "A",
              "label": "Confirmed HFpEF"
            },
            {
              "id": "B",
              "label": "No HF or cardiotoxicity of any type is possible"
            },
            {
              "id": "C",
              "label": "Preserved EF; HFpEF is not established from EF alone"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "CO05",
          "prompt": "A carfilzomib prescription is documented on Day 0, but no administration record is supplied. How should exposure be represented?",
          "options": [
            {
              "id": "A",
              "label": "Prescription and confirmed administration distinguished; administration unknown"
            },
            {
              "id": "B",
              "label": "Administration confirmed at the prescription time"
            },
            {
              "id": "C",
              "label": "Drug exposure definitely never occurred"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        }
      ]
    },
    {
      "title": "Endpoints and clinical plausibility",
      "intro": "Continue the proposed SYN-001 scenario: unplanned admission Day 56; HF diagnostic confirmation Day 57; discharge Day 59. Availability is separate from event time. Answer as a clinical reviewer of a research reasoning fixture, not as a treating clinician.",
      "references": [
        "END18",
        "ESC22",
        "UHF21",
        "AHA22"
      ],
      "questions": [
        {
          "id": "EP01",
          "prompt": "At admission (Day 56), HF confirmation, HF-directed treatment and completed length of stay are not yet documented. Can the complete adjudicated HF hospitalization endpoint be established?",
          "options": [
            {
              "id": "A",
              "label": "Yes, all criteria are established by admission alone"
            },
            {
              "id": "B",
              "label": "No; admission is known but the endpoint awaits sufficient evidence"
            },
            {
              "id": "C",
              "label": "No; all hospitalizations must be elective"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "EP02",
          "prompt": "By Day 59, unplanned admission, a documented HF diagnosis, relevant symptoms/signs, HF-directed treatment and a stay over 24 hours are all documented. Is this an appropriate proposed HF hospitalization endpoint fixture, subject to the exact published definition?",
          "options": [
            {
              "id": "A",
              "label": "Yes, clinically plausible for adjudication under the specified endpoint framework"
            },
            {
              "id": "B",
              "label": "No, HF hospitalization always requires LVEF ≤40%"
            },
            {
              "id": "C",
              "label": "No, discharge must precede diagnosis"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "EP03",
          "prompt": "AF occurs after carfilzomib in the hypothetical scenario. Does the sequence alone establish drug causation?",
          "options": [
            {
              "id": "A",
              "label": "Yes, temporal order is sufficient"
            },
            {
              "id": "B",
              "label": "Yes, if AF ends spontaneously"
            },
            {
              "id": "C",
              "label": "No; causality needs additional assessment and evidence"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "EP04",
          "prompt": "A case report is published later than the clinical events, but the original clinical report-release dates are unknown. What may be used as the clinical knowledge time?",
          "options": [
            {
              "id": "A",
              "label": "Publication date as the clinical release date"
            },
            {
              "id": "B",
              "label": "Unknown unless independently documented; keep public availability separate"
            },
            {
              "id": "C",
              "label": "Event date as the clinical release date"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "EP05",
          "prompt": "Considering the supplied proposed SYN-001 measurements and event sequence, how would you assess overall clinical plausibility as a reasoning-test scenario (not a claim of causation or a real case)?",
          "options": [
            {
              "id": "A",
              "label": "Plausible as stated for a reasoning fixture"
            },
            {
              "id": "B",
              "label": "Plausible with revisions (optional comment identifies what)"
            },
            {
              "id": "C",
              "label": "Not clinically plausible as stated"
            },
            {
              "id": "U",
              "label": "Unsure / insufficient information to judge"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        }
      ]
    }
  ]
};
