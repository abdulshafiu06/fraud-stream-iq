# FraudStreamIQ — Real-Time Financial Transaction Fraud Detection System

Final Year Project, Iqra University — Faculty of Engineering, Sciences & Technology
Batch Fall 2023 | Supervisor: Dr. Syed Samar Yazdani

## Team

| Name | Roll No. | Track |
|---|---|---|
| Abdul Shafiu | 67826 | B — Streaming and Backend |
| Ihsan Ali | 67753 | A — Data and ML |
| Sarang | 67904 | C — Frontend and Security |

## What this project does

A real-time transaction scoring pipeline that combines static rules with a
machine learning model (XGBoost/LightGBM) to flag fraudulent card
transactions, with SHAP-based explanations and an analyst dashboard for
reviewing alerts.

## Repository structure

```
fraud-detection/
├── README.md              setup steps, team, how to run
├── docker-compose.yml
├── .env.example           never commit the real .env
├── docs/
│   ├── srs/                Overleaf export of the SRS
│   ├── design/             architecture, DFDs, ERD, wireframes
│   ├── decisions/          D1–D5 decision notes
│   ├── schemas/            JSON schemas for Kafka messages
│   └── meetings/           weekly meeting notes
├── notebooks/              EDA and later experiments
├── data/                   ignored by Git; download script only
├── simulator/              transaction producer (Phase 2)
├── features/               shared feature module (Phase 2)
├── scoring_service/        FastAPI + consumer (Phase 3–4)
├── dashboard/              React application (Phase 4+)
├── db/                     schema.sql, migrations
├── scripts/                smoke_test.py, utilities
└── tests/
```

## Running the stack (Phase 1)

1. Copy the environment file and set your own values:
   ```
   cp .env.example .env
   ```
2. Start the stack:
   ```
   docker compose up -d
   ```
3. Confirm all services are healthy:
   ```
   docker compose ps
   ```
4. Install the smoke test dependencies and run it:
   ```
   pip install kafka-python redis psycopg2-binary
   python scripts/smoke_test.py
   ```
   This checks that Kafka, Redis and PostgreSQL are all reachable and
   working correctly.

## Requirements

- Docker Desktop (or Docker Engine with Compose v2)
- On Windows: WSL 2 back end, with at least 6 GB of memory given to Docker
- Python 3.11
- Node.js LTS
- Git

## Git working rules

- `main` is protected. Work happens on branches named
  `feature/<track>-<short-name>`, e.g. `feature/b-compose-stack`.
- Every pull request needs at least one review from another team member
  before merging.
- Commit messages describe the change in plain words
  ("Add Redis health check to compose file"), not "update" or "fix".
- Datasets, `.env` files, model files and `node_modules` are gitignored.
  Large data is never committed.
