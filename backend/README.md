# Backend (FastAPI)

## Quick Start

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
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
└── requirements.txt
```

## Endpoints

- `GET /` Root welcome endpoint
- `GET /api/v1/health` Health check endpoint
