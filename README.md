# Cloud Fraud Detection

A Python-based demonstration platform for classifying credit-card transactions
with an XGBoost model. The repository includes a FastAPI prediction API, a
Streamlit dashboard, SQLAlchemy persistence, and a Docker image for the API.

> **Research/demo project:** this repository is not a production payment
> decisioning system. Do not submit real cardholder data or rely on its
> predictions for financial decisions.

## Architecture

```mermaid
flowchart LR
    Client[Transaction client] --> API[FastAPI]
    API --> Model[XGBoost model artifact]
    API --> DB[(PostgreSQL)]
    Dashboard[Streamlit dashboard] --> DB
```

## Repository layout

```text
.
├── app/                 # FastAPI application, schemas, persistence
├── dashboard/           # Streamlit monitoring dashboard
├── data/                # Small tracked sample data
├── model/               # Training and evaluation scripts
├── src/                 # Synthetic data generator
├── docs/                # Security and operational notes
├── Dockerfile           # API container image
├── requirements.txt
└── xgb_fraud_model.pkl  # Pre-trained model artifact
```

## Requirements

- Python 3.11
- PostgreSQL database
- A trusted model artifact at the repository root named
  `xgb_fraud_model.pkl`

## Local setup

Clone this repository:

```bash
git clone https://github.com/Ezzoghlami/fraud-detection-cloud.git
cd fraud-detection-cloud
python -m venv .venv
```

Activate the environment:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# Linux/macOS
source .venv/bin/activate
```

Install dependencies and configure the database:

```bash
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` and set a valid `DATABASE_URL`. Never commit the real value.
The API and dashboard must each receive this variable in their deployment
environment. The database tables must exist before predictions can be stored.

## Run the API

From the repository root:

```bash
uvicorn app.app:app --reload
```

API endpoints:

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/` | Basic service response |
| GET | `/health` | Process health response |
| POST | `/predict` | Predict one or more transactions |
| GET | `/transactions` | Retrieve stored transactions |

The prediction request accepts a JSON array. Each transaction must contain
`Time`, `V1` through `V28`, and `Amount`. See the Pydantic schema in
`app/schemas.py` for the exact contract. FastAPI's interactive API
documentation is available at `/docs`.

## Run the dashboard

In a second terminal, with the same environment variable configured:

```bash
streamlit run dashboard/streamlit_app.py
```

The dashboard reads persisted predictions from PostgreSQL. It displays an
empty-state message when no transactions have been recorded.

## Docker

Build and run the API container:

```bash
docker build -t fraud-detection-api .
docker run --rm -p 8000:8000 --env-file .env fraud-detection-api
```

The Dockerfile packages the API and its model artifact only. The Streamlit
dashboard is run separately. A Docker Compose file is not currently present
in the repository, so the previous `docker-compose up` instruction was
inaccurate.

## Model training and data

The training scripts reference a separate `creditcard.csv` dataset, which is
not included in the tracked repository. The tracked `data/transactions.csv`
is a small synthetic dataset and does not have the same feature schema.
Obtain the intended dataset separately before running the training pipeline.

**Important:** the current training code scales `Time` and `Amount`, but
the API inference path does not apply that scaler. This preprocessing mismatch
must be resolved and the model artifact regenerated before the predictions
can be considered valid. See
[`docs/security-and-operations.md`](docs/security-and-operations.md).

## Security

- Database credentials must be supplied through `DATABASE_URL`, never
  hardcoded in source.
- The previously committed database credential must be rotated; removing it
  from the latest code does not remove it from Git history.
- Only load model artifacts from trusted sources.
- Do not send real payment-card or personal financial data to this demo.

See [Security and Operations](docs/security-and-operations.md) for details.

## License

No license file is currently present. Check repository ownership and add an
appropriate license before allowing reuse or redistribution.
