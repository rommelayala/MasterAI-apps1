# F01 — Synthetic data generator (splitting pattern)

| | |
|---|---|
| **Status** | In progress |
| **Owner** | Technical |
| **Files** | `src/generate_data.py` |
| **Version** | v0.1 |

## Goal
Create a labelled CSV of crypto operations so we can train and test the model without real personal data.

## Acceptance criteria
- [ ] `python src/generate_data.py` creates `data/operations.csv`.
- [ ] Columns: `user_id, date, type, asset, amount, price, risk`.
- [ ] About 500 users: 90% normal (`risk = 0`) and 10% splitters (`risk = 1`).
- [ ] Splitters make many sales with a EUR value between 80% and 99% of the threshold.
- [ ] Normal and risky users overlap a little, so the model does not get 100%.
- [ ] The result is reproducible (fixed seed).

## How it works
_To complete when done._

## How to use it
```bash
python src/generate_data.py
```

## Result
_To complete: class counts and a histogram of sale amounts by class._

## Limits and risks
_To complete._

## Tests
_To complete._
