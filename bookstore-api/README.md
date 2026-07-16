# Bookstore API

A simple CRUD API for managing a bookstore's book inventory, built with FastAPI, SQLModel, and PostgreSQL.

## Setup

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install fastapi uvicorn sqlmodel psycopg2-binary alembic python-dotenv
docker compose up -d
uvicorn main:app --reload
```

Open http://localhost:8000/docs for the interactive API docs.

Create a `.env` file with: