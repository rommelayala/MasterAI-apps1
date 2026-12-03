# Roadmap and Feature Log

This is the living record of what we build. **Rule:** a feature is not "Done" until its documentation page is written.

## How we work
1. Add the feature to the table below with status `Planned`.
2. Copy [`features/_template.md`](features/_template.md) to `features/<id>-<name>.md` and fill in the goal and acceptance criteria **before** coding.
3. Build it. Set the status to `In progress`.
4. When it works, complete the feature page (how to use it, result, limits) and set `Done`.
5. Update the [user guide](user_guide.md) if the user sees something new.

**Status values:** `Planned` · `In progress` · `Done` · `Dropped`

## Deadlines
| Date | Deliverable |
|---|---|
| Mon 7/12/26, 22:00 | Proposal (PDF, 1-2 pages) + private GitHub repo link |
| Sun 31/1/27, 22:00 | AI Product Brief, slides, backup video, prototype v1.0 (deployed) |
| Mon 1/2/27, 18:00 | End of the hotfix window |

## MVP (v0.1)
| ID | Feature | Owner | Status | Doc |
|---|---|---|---|---|
| F01 | Synthetic data generator (splitting pattern) | Technical | In progress | [F01](features/F01-synthetic-data.md) |
| F02 | Per-user features | Technical | Planned | |
| F03 | Model training: Random Forest vs Logistic Regression | Technical | Planned | |
| F04 | Evaluation: Recall, Precision, F1, confusion matrix | Technical | Planned | |
| F05 | Streamlit app: CSV upload and traffic light | Technical | Planned | |
| F06 | Explainable reason for each result | Technical | Planned | |
| F07 | Wash trading pattern | Technical | Planned | |
| F08 | Unjustified sales pattern | Technical | Planned | |
| F09 | Bias and failure check (users with few operations) | Design & Resp. AI | Planned | |
| F10 | User test with 3-5 people, one iteration documented | Design & Resp. AI | Planned | |
| F11 | Public deployment | Technical | Planned | |
| F12 | README "What breaks" section | All | Planned | |

## Next versions
| ID | Feature | Version | Status |
|---|---|---|---|
| F13 | Feature importance and SMOTE (class balancing) | v0.2 | Planned |
| F14 | External validation with the Elliptic dataset | v0.3 | Planned |
| F15 | LLM writes the explanation in plain language | v0.4 | Planned |
| F16 | More patterns: mixers, unreported exchanges | v1.0 | Planned |

## Data sources
| Source | Use | Status |
|---|---|---|
| Synthetic generator | Training and testing the MVP | In progress |
| Elliptic Data Set (`data/raw/elliptic/`, Hugging Face mirror, MIT) | External validation (v0.3) | Downloaded, not used yet |
| BigQuery `crypto_bitcoin` / `crypto_ethereum` | Realistic amounts and frequencies for the generator (v0.2) | Not started |

Elliptic has 166 anonymous features, so it **cannot** test our three tax patterns. It only checks that the pipeline works on real imbalanced data.

## Decisions log
| Date | Decision | Reason |
|---|---|---|
| 2026-12-03 | Start with the splitting pattern only, end to end | Get something working first, then add patterns |
| 2026-12-03 | Synthetic data first, real distributions later | No public labelled tax-fraud data exists |
| 2026-12-03 | Traffic light limits 0.30 / 0.70 (initial) | Simple start; tune with Recall and Precision |
| 2026-12-03 | Train/test split of Elliptic by time step, not random | Avoid mixing future and past |
