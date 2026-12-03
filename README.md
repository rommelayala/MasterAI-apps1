# Lintern Cripto Operations (MVP v0.1)

A tool that checks a list of crypto operations and shows a tax-risk traffic light (green, yellow or red) with the reason. Many crypto users do not know which of their operations can look suspicious to a tax authority. Our app finds three risky patterns (splitting, wash trading and unjustified sales) before anyone else does.

**Key strengths**
- **Simple to use:** upload a CSV and get a result in seconds, with no technical knowledge.
- **Explainable:** every colour comes with a clear reason, not just a score.
- **Safe by design:** synthetic data only, no real personal data (GDPR-friendly).
- **Measured honestly:** we report Recall, Precision and F1, because accuracy is misleading with rare fraud cases.
- **Built to grow:** a small MVP now, with clear steps to add more patterns and real public data.

> Synthetic data only. No real personal data. This is a prototype: it gives a risk signal, not legal or tax advice.

## Team and responsibilities (RACI)

| Member | Lead role |
|---|---|
| _Name 1_ | Technical |
| _Name 2_ | Business / Strategy |
| _Name 3_ | Communication / Leadership |
| _Name 4_ | Design & Responsible AI |

**R** = Responsible (does the work) · **A** = Accountable (final decision, only one per task) · **C** = Consulted · **I** = Informed

| Task | Technical | Business | Communication | Design & Resp. AI |
|---|:-:|:-:|:-:|:-:|
| Synthetic data and features | **A/R** | C | I | C |
| Model training and evaluation | **A/R** | I | I | C |
| Streamlit app and deployment | **A/R** | I | I | C |
| User interface and user tests (3-5 people) | C | I | C | **A/R** |
| Bias and failure check | R | I | I | **A** |
| EU AI Act and GDPR analysis | C | C | I | **A/R** |
| Problem, value and business viability | C | **A/R** | C | I |
| AI Product Brief | C | R | **A** | R |
| Pitch, slides and demo video | R | R | **A/R** | R |
| README and documentation | R | I | **A** | C |

### Files
| File | Role |
|---|---|
| `src/generate_data.py` | Generates the synthetic CSV with labels |
| `src/features.py` | Builds per-user features |
| `src/train.py` | Trains and evaluates the models |
| `streamlit_app.py` | User interface |

## How to run
```bash
pip install -r requirements.txt
python src/generate_data.py
python src/train.py
streamlit run streamlit_app.py
```

## Architecture

```mermaid
flowchart LR
    subgraph OFFLINE["Offline: build the model"]
        G["generate_data.py<br/>synthetic users + risk label"] --> D[("data/operations.csv")]
        D --> F["features.py<br/>per-user features"]
        F --> S["Train / test split"]
        S --> T["train.py<br/>Random Forest vs Logistic Regression"]
        T --> E["Evaluation<br/>Recall, Precision, F1"]
        T --> M[("model.pkl")]
    end

    subgraph ONLINE["Online: use the model"]
        U(["User"]) -->|uploads CSV| A["streamlit_app.py"]
        A --> F2["features.py<br/>same features"]
        F2 --> P["Model prediction"]
        M --> P
        P --> L{"Traffic light"}
        L --> GR["Green: low risk"]
        L --> YE["Yellow: review"]
        L --> RD["Red: high risk + reason"]
    end
```

### Patterns detected
```mermaid
flowchart TB
    R["User operations"] --> P1["1. Splitting<br/>many sales just under a threshold"]
    R --> P2["2. Wash trading<br/>sell at a loss, rebuy in days"]
    R --> P3["3. Unjustified sales<br/>high income, no previous buys"]
    P1 & P2 & P3 --> RF["Random Forest"]
    RF --> OUT["Risk score → traffic light"]
```

## Documentation
- [User guide](docs/user_guide.md)
- [Roadmap and feature log](docs/roadmap.md)

## AI tools used
- Pending to decide (guidance and review)

## What breaks
TODO: dataset shift, edge cases, limitations.

