# Backend (FastAPI)

## Quick Start (uv)

```bash
cd backend
cp .env.example .env
uv sync
uv run uvicorn app.main:app --reload
```

## Project Structure

```text
backend/
├── app/
│   ├── api/
│   │   └── v1/
│   │       └── endpoints/
│   │           └── health.py
│   ├── core/
│   │   └── config.py
│   └── main.py
├── .env.example
└── pyproject.toml
```

## Endpoints

- `GET /` Root welcome endpoint
- `GET /api/v1/health` Health check endpoint
