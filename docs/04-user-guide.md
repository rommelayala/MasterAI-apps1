# User Guide

How to use **Lintern Cripto Operations**, a tool that checks Bitcoin transactions and shows a risk traffic light.

> **Draft.** This guide describes the planned behaviour of the MVP. Some steps are not implemented yet. See the [roadmap](05-roadmap.md) for the real status of each feature.
>
> This tool is a prototype. It gives a risk signal, not a legal or tax opinion. Use **public or anonymised data only**, never real personal data.

## 1. Start the app

```bash
pip install -r requirements.txt
git lfs pull                              # fetch data/raw/elliptic.zip
unzip data/raw/elliptic.zip -d data/raw/  # creates data/raw/elliptic/
python src/train.py                       # trains the model and saves it as model.pkl
streamlit run streamlit_app.py
```

The app opens in your browser (usually `http://localhost:8501`).

## 2. Prepare your CSV

The model was trained on the [Elliptic dataset](02-data.md), so your file must have the **same format as `elliptic_txs_features.csv`**: no header, one row per transaction.

| Column | Description |
|---|---|
| 1 | `txId`, transaction identifier |
| 2 | Time step (1 to 49) |
| 3 to 167 | The remaining 165 anonymous variables, in the same order as Elliptic |

Tips:
- Do not leave empty cells.
- Use a dot for decimals.
- The label (`class`) is **not** needed. The app calculates the risk.
- To try the app, use a sample of rows from `data/raw/elliptic/elliptic_txs_features.csv`.

Not supported yet:
- Raw transactions from your own wallet or exchange. They would need to be converted to the Elliptic variables first.
- Other blockchains (Ethereum, etc.).

## 3. Upload the file

1. Click **Browse files** (or drag the CSV into the box).
2. Wait while the app builds the variables and runs the model.

## 4. Read the result

Each transaction gets a probability of being illicit between 0 and 1, shown as a traffic light.

| Colour | Risk score | Meaning | What to do |
|---|---|---|---|
| 🟢 Green | below 0.30 | Low risk. Looks like a licit transaction. | Nothing. |
| 🟡 Yellow | 0.30 to 0.70 | Some signs of risk. | Review the transaction manually. |
| 🔴 Red | above 0.70 | High risk. Similar to known illicit transactions. | Check the reason shown. |

> The limits 0.30 and 0.70 are **initial values**. We will tune them after the evaluation, looking at Recall and Precision.

The **reason** shown is based on the variables that weigh most in the score. Because Elliptic variables are anonymous (for example "variable 53"), the reason is technical, not a plain-language pattern.

## 5. Limits and common problems

| Problem | Cause | Fix |
|---|---|---|
| Error about the number of columns *(planned)* | The file does not have 167 columns | Use the Elliptic format described above |
| Many transactions shown as red | Your data differs from the training data (dataset shift) | Do not trust the result; see "What breaks" in the README |
| Result looks strange for late time steps | Elliptic is known to change over time | Treat it as low confidence |

The model is trained on **Elliptic Bitcoin data from a past period**, so results on current transactions can be wrong. The tool does not replace a compliance analyst or the tax authority.
