# Project structure

```text
apps1/
├── README.md                    Project front page (kept at the root for GitHub)
├── requirements.txt             Python dependencies
├── streamlit_app.py             App entry point: CSV upload and traffic light
├── .gitignore                   Ignores .venv, caches, *.pkl and data/raw/* (except the zip)
├── .gitattributes               Git LFS rule for data/raw/elliptic.zip
│
├── src/                         Model code
│   ├── generate_data.py         Stub from the old synthetic plan; to become the Elliptic loader (F01)
│   ├── features.py              Builds the model input variables
│   └── train.py                 Trains and evaluates the models, saves model.pkl
│
├── app/                         UI components for Streamlit (empty for now)
├── notebooks/                   Exploration and EDA (empty for now)
├── tests/                       Automated tests (empty for now)
│
├── data/
│   └── raw/
│       ├── elliptic.zip         Elliptic dataset, 149 MB, stored with Git LFS (tracked)
│       └── elliptic/            Unzipped files, 690 MB variables file (git-ignored)
│           ├── elliptic_txs_features.csv
│           ├── elliptic_txs_classes.csv
│           └── elliptic_txs_edgelist.csv
│
└── docs/                              All project documentation, numbered like book chapters
    ├── 00-AIApps_ProjectInstructions.pdf   Course instructions
    ├── 01-project-structure.md        This page
    ├── 02-data.md                     Data sources, files, labels and rules
    ├── 03-elliptic-dataset-card.md    Original Elliptic dataset description and citation
    ├── 04-user-guide.md               How to use the app
    ├── 05-roadmap.md                  Features, status, data sources, decisions log
    └── 06-features/                   One page per feature
        ├── _template.md               Copy this to start a feature page
        └── F01-elliptic-data.md
```

## Where things go

| If you add... | Put it in |
|---|---|
| Python code for data, variables or training | `src/` |
| Streamlit widgets or helpers | `app/` |
| Exploratory analysis | `notebooks/` |
| A test | `tests/` |
| Any document | `docs/` (feature pages in `docs/06-features/`) |
| Raw public data | `data/raw/` |
| Processed data or trained models | `data/processed/` and `models/` (create when needed; `*.pkl` is git-ignored) |

## Documentation numbering

Files in `docs/` are numbered in reading order, like the chapters of a book. Start at `00` and keep two digits. A new chapter takes the next free number. Feature pages keep their feature id (`F01-...`) inside `06-features/`.

## Rules

- Raw data is **read-only**. Never edit the files in `data/raw/`.
- `data/raw/` is not versioned, except the LFS zip. To recreate the CSVs: `git lfs pull` and `unzip data/raw/elliptic.zip -d data/raw/`.
- A feature is not "Done" until its page in `docs/06-features/` is written (see the [roadmap](05-roadmap.md)).
