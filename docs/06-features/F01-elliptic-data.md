# F01 — Load and prepare the Elliptic data

| | |
|---|---|
| **Status** | In progress |
| **Owner** | Technical |
| **Files** | `src/generate_data.py` (to be replaced by an Elliptic loader) |
| **Version** | v0.1 |

## Goal
Load the Elliptic Bitcoin tables, keep the labelled transactions and split them by time step, so the model can be trained and tested on real, public data. Details of the files are in [02-data.md](../02-data.md).

## Acceptance criteria
- [ ] The loader reads `data/raw/elliptic/` (after `unzip data/raw/elliptic.zip -d data/raw/`).
- [ ] The three tables (variables, classes and edges) are joined by `txId`.
- [ ] `unknown` rows are removed from training and testing (4,545 illicit + 42,019 licit remain).
- [ ] Labels are mapped to `1 = illicit`, `0 = licit`.
- [ ] Train/test split is by time step (for example train on steps 1-34, test on 35-49), never random.
- [ ] The result is reproducible (fixed seed where randomness is used).

## How it works
_To complete when done._

## How to use it
_To complete when done._

## Result
_To complete: class counts per split and illicit share by time step._

## Limits and risks
- Only about 10% of the labelled rows are illicit, so use Recall, Precision and F1.
- Variables are anonymous: no business reasons can be read from them.
- Dataset shift between time steps is known in Elliptic.

## Tests
_To complete._
