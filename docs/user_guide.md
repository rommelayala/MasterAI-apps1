# User Guide

How to use **Lintern Cripto Operations**, a tool that checks a list of crypto operations and shows a tax-risk traffic light.

> **Draft.** This guide describes the planned behaviour of the MVP. Some steps are not implemented yet. See the [roadmap](roadmap.md) for the real status of each feature.
>
> This tool is a prototype. It gives a risk signal, not a legal or tax opinion. Use **synthetic or public data only**, never real personal data.

## 1. Start the app

```bash
pip install -r requirements.txt
python src/generate_data.py   # creates data/operations.csv
python src/train.py           # trains the model and saves it as model.pkl
streamlit run streamlit_app.py
```

The app opens in your browser (usually `http://localhost:8501`).

## 2. Prepare your CSV

One row per operation. These columns are required:

| Column | Description | Example |
|---|---|---|
| `user_id` | Identifier of the user (any text or number) | `u0042` |
| `date` | Date of the operation, `YYYY-MM-DD` | `2025-03-14` |
| `type` | `buy` or `sell` | `sell` |
| `asset` | Crypto asset | `BTC` |
| `amount` | Units of the asset | `0.015` |
| `price` | Price per unit **in EUR** | `62000` |

Example:

```csv
user_id,date,type,asset,amount,price
u0042,2025-03-14,buy,BTC,0.500,60000
u0042,2025-03-20,sell,BTC,0.015,62000
```

Tips:
- Do not leave empty cells.
- Use a dot for decimals (`0.015`, not `0,015`).
- Include the **full history** of each user. If the file misses old buys, the app may flag normal sales as "unjustified".
- The `risk` column is **not** needed. The app calculates the risk.

Not supported yet:
- Operation types other than `buy` and `sell` (swaps, staking, transfers, airdrops).
- Prices in other currencies. Convert them to EUR first.

## 3. Upload the file

1. Click **Browse files** (or drag the CSV into the box).
2. Wait while the app builds the features and runs the model.

## 4. Read the result

Each user gets a risk score between 0 and 1, shown as a traffic light.

| Colour | Risk score | Meaning | What to do |
|---|---|---|---|
| 🟢 Green | below 0.30 | Low risk. No suspicious pattern found. | Nothing. |
| 🟡 Yellow | 0.30 to 0.70 | Some signs of risk. | Review the operations manually. |
| 🔴 Red | above 0.70 | High risk. A clear pattern was found. | Check the reason shown for that user. |

> The limits 0.30 and 0.70 are **initial values**. We will tune them after the evaluation, looking at Recall and Precision.

The app also shows the **reason**, based on the three patterns it detects:

| Pattern | What it looks like |
|---|---|
| **Splitting** | Many small sales, each just below a threshold |
| **Wash trading** | Selling at a loss and buying the same asset again within a few days |
| **Unjustified sales** | High sales income with no previous buys to explain the cost |

## 5. Limits and common problems

| Problem | Cause | Fix |
|---|---|---|
| Error about missing columns *(planned)* | Column names differ from the table above | Rename the columns exactly |
| Wrong dates *(planned)* | Format is not `YYYY-MM-DD` | Convert the dates before uploading |
| Result looks strange for a user with 2-3 operations | Too few operations to detect a pattern | Treat it as low confidence |
| Many "unjustified sales" | The file does not include the old buys | Upload the full history |
| Many users shown as red | Your data differs from the training data (dataset shift) | Do not trust the result; see "What breaks" in the README |

The model is trained on **synthetic data**, so results on real behaviour can be wrong. The tool does not replace an accountant or the tax authority.
