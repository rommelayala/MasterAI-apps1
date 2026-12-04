# Roadmap and Feature Log

This is the living record of what we build. **Rule:** a feature is not "Done" until its documentation page is written.

## How we work
1. Add the feature to the table below with status `Planned`.
2. Copy [`06-features/_template.md`](06-features/_template.md) to `06-features/<id>-<name>.md` and fill in the goal and acceptance criteria **before** coding.
3. Build it. Set the status to `In progress`.
4. When it works, complete the feature page (how to use it, result, limits) and set `Done`.
5. Update the [user guide](04-user-guide.md) if the user sees something new.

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
| F01 | Load and prepare the Elliptic data (labelled rows, time split) | Technical | In progress | [F01](06-features/F01-elliptic-data.md) |
| F02 | Model input variables from Elliptic | Technical | Planned | |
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
| F13 | Variable importance and SMOTE (class balancing) | v0.2 | Planned |
| F14 | External validation with a second dataset (Elliptic is now the main one) | v0.3 | Planned |
| F15 | LLM writes the explanation in plain language | v0.4 | Planned |
| F16 | More patterns: mixers, unreported exchanges | v1.0 | Planned |

## Data sources
| Source | Use | Status |
|---|---|---|
| Elliptic Data Set (`data/raw/elliptic/`, Hugging Face mirror, MIT) | **Main dataset**: training and testing | Downloaded. Zip stored with Git LFS. See [data docs](02-data.md) |
| BigQuery `crypto_bitcoin` / `crypto_ethereum` | Possible second dataset or tax-pattern data (v0.3+) | Not started |

Elliptic has 166 anonymous variables, so it **cannot** test the three tax patterns (F07, F08 and the splitting idea). Their status is open until we decide whether to keep them with another dataset.

## Decisions log
| Date | Decision | Reason |
|---|---|---|
| 2026-12-03 | Start with the splitting pattern only, end to end | Get something working first, then add patterns |
| 2026-12-03 | Synthetic data first, real distributions later | No public labelled tax-fraud data exists. **Superseded on 2026-12-04** |
| 2026-12-04 | Use the Elliptic dataset as the main data, not synthetic data | It is real, public and labelled; synthetic generator was never built |
| 2026-12-03 | Traffic light limits 0.30 / 0.70 (initial) | Simple start; tune with Recall and Precision |
| 2026-12-03 | Train/test split of Elliptic by time step, not random | Avoid mixing future and past |
