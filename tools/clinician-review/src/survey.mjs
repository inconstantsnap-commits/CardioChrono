export default {
  "id": "cardiochrono-clinician-review",
  "version": "0.1.1",
  "title": "CardioChrono — Clinical Expert Consultation (v0.1.1)",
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
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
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
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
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
              "label": "Additional clinical information is required to apply this definition to the stated trajectory."
            },
            {
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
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
              "label": "Additional clinical information is required to apply this definition to the stated trajectory."
            },
            {
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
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
              "label": "Classify only the latest EF category and omit the longitudinal phenotype"
            },
            {
              "id": "B",
              "label": "The supplied evidence is insufficient to assign a longitudinal phenotype."
            },
            {
              "id": "C",
              "label": "HFimpEF criteria are met; prior reduced EF remains part of the history"
            },
            {
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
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
      "intro": "Assume established heart failure before the first observation. Jan 10: echocardiography LVEF 32%, report available Jan 11; Apr 10: LVEF 44%, report available Apr 20; Jun 10: LVEF 52%, report available Jun 11. These are illustrative dates. Assume the reports are the only source of these measurements for the treating team. Apply the explicitly named guideline as a fixed framework for this exercise.",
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
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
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
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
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
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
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
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "TM05",
          "prompt": "An EF report available before Apr 30 is corrected on May 1. When reconstructing what the clinical team could have known on Apr 30 (rather than assessing the earlier event using today's corrected evidence), how should the system handle the two report versions?",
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
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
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
      "intro": "Hypothetical SYN-001: BNP 80 pg/mL measured Day −2, available Day −1; carfilzomib prescribed Day 0, administration not documented unless explicitly stated; BNP 320 pg/mL measured Day 14, available Day 15; troponin 0.012 ng/mL (12 ng/L) measured Day 21, available Day 22; ECG recording during an arrhythmia episode Day 35, clinician interpretation confirmed Day 36; echocardiography LVEF 55% measured Day 42, available Day 44. These values and delays are proposed research parameters, not measured clinical turnaround times.",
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
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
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
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "CO03",
          "prompt": "On Day 35 an ECG records an approximately two-hour intermittent arrhythmia episode that terminates spontaneously. On Day 36 a clinician visually interprets the ECG and confirms atrial fibrillation. Which description is most appropriate, assuming the stated documentation?",
          "options": [
            {
              "id": "A",
              "label": "Persistent AF"
            },
            {
              "id": "B",
              "label": "Paroxysmal AF; recording and confirmation times should be recorded separately"
            },
            {
              "id": "C",
              "label": "AF confirmed, but its temporal pattern cannot be classified from the supplied episode history."
            },
            {
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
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
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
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
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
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
          "prompt": "At the unplanned admission on Day 56, HF diagnosis, supporting symptoms/findings, HF-specific treatment and the required stay duration are not yet established in the available record. Can the complete HF hospitalization endpoint under the named Hicks et al. framework be established at this cutoff?",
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
              "label": "Yes, if HF is suspected even without the remaining endpoint evidence."
            },
            {
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "EP02",
          "prompt": "By Day 59 the record documents an unplanned admission with HF as the primary diagnosis, new or worsening dyspnea, pulmonary crackles and peripheral edema, chest imaging showing pulmonary congestion, initiation of intravenous diuretic treatment for HF, and a hospital stay exceeding 24 hours. Under the Hicks et al. endpoint definition, is this sufficient for a proposed HF hospitalization test scenario?",
          "options": [
            {
              "id": "A",
              "label": "Yes, the documented elements support the endpoint"
            },
            {
              "id": "B",
              "label": "No, additional LVEF evidence is required"
            },
            {
              "id": "C",
              "label": "No, further endpoint evidence is required (please specify if possible)."
            },
            {
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "EP03",
          "prompt": "For this question only, assume that carfilzomib administration on Day 0 is independently documented. AF is confirmed subsequently. Does temporal sequence alone establish drug causation?",
          "options": [
            {
              "id": "A",
              "label": "Yes, confirmed administration followed by AF establishes causation"
            },
            {
              "id": "B",
              "label": "The temporal relationship is compatible with a possible association but does not establish causation"
            },
            {
              "id": "C",
              "label": "The sequence excludes a drug-related association."
            },
            {
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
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
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
            },
            {
              "id": "X",
              "label": "Outside my expertise"
            }
          ]
        },
        {
          "id": "EP05",
          "prompt": "Considering the proposed SYN-001 measurements and timeline, including the hospitalization vignette, how plausible is the sequence as a research test scenario, allowing for missing clinical information? Do not assume that prescription proves administration or that temporal sequence proves causation.",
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
              "id": "N",
              "label": "None of the listed interpretations is adequate (optional comment)"
            },
            {
              "id": "U",
              "label": "Unsure how to interpret the question"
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
