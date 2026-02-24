# NQ_Slayer

Trade journal app for Nasdaq futures (`NQ` / `MNQ`), built with FastAPI + PostgreSQL.

## What It Does

- Log trades with key execution details (`direction`, `contracts`, `entry/exit`)
- Journal context and reflection fields for each trade
- View, update, and delete trade records through a REST API

## Current Stack

- Backend: FastAPI
- ORM: SQLAlchemy
- Database: PostgreSQL 16
- Local DB runtime: Docker Compose

## Trade Schema

Each trade stores:

- `instrument`: `NQ` or `MNQ`
- `entry_time`, `entry_price`
- `direction`: `LONG` or `SHORT`
- `contracts`
- Optional `exit_time`, `exit_price`
- Optional journaling fields:
  - `journal_htf`
  - `journal_pretrade`
  - `journal_execution`
  - `journal_emotions`
  - `journal_posttrade`
  - `journal_outcome_reason`

## Quick Start

### 1. Start PostgreSQL

From repo root:

```bash
docker compose up -d
```

This starts Postgres on `localhost:5432` with:

- DB: `trade_journal`
- User: `postgres`
- Password: `postgres`

### 2. Set backend environment

Create `backend/.env`:

```env
DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5432/trade_journal
```

### 3. Install backend dependencies

From `backend/`:

```bash
pip install fastapi uvicorn sqlalchemy psycopg2-binary python-dotenv
```

### 4. Run API

From repo root:

```bash
uvicorn backend.app.main:app --reload
```

API will run at:

- `http://127.0.0.1:8000`
- Swagger docs: `http://127.0.0.1:8000/docs`

## API Endpoints

- `GET /health` - service health check
- `POST /trades` - create a trade
- `GET /trades` - list trades (newest first by `entry_time`)
- `GET /trades/{trade_id}` - fetch one trade
- `PUT /trades/{trade_id}` - update trade fields
- `DELETE /trades/{trade_id}` - delete a trade

## Example: Create Trade

```bash
curl -X POST "http://127.0.0.1:8000/trades" -H "Content-Type: application/json" -d "{\"instrument\":\"MNQ\",\"entry_time\":\"2026-02-24T14:35:00Z\",\"direction\":\"LONG\",\"contracts\":2,\"entry_price\":18234.25,\"journal_pretrade\":\"Opening range breakout with higher timeframe uptrend.\",\"journal_execution\":\"Entered on pullback to VWAP.\",\"journal_posttrade\":\"Could have scaled out earlier at resistance.\"}"
```

## Notes

- Tables are auto-created on app startup (`Base.metadata.create_all`).
- CORS currently allows `http://localhost:3000` for local frontend development.
