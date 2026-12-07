# Password Checker

SOA project: **FastAPI** (API + Back-End) + **React/Vite** (Front-End) + **SQLite** (Database).

```
password-checker/
├── backend/        FastAPI service — /api/check, /api/history
└── frontend/       React + Vite UI
```

## Run the back-end

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Serves on `http://localhost:8000`. OpenAPI docs at `http://localhost:8000/docs`.

## Run the front-end

```powershell
cd frontend
npm install
npm run dev
```

Opens on `http://localhost:5173`.

## Endpoints

- `POST /api/check` — body `{ "password": "..." }` → strength score, entropy, crack time, feedback
- `GET  /api/history?limit=20` — recent checks (password itself is NOT stored, only a SHA-256 hash + metadata)

## Stack

| Layer | Tech |
|---|---|
| Front-End | React 18 + Vite |
| API / Back-End | FastAPI (Python 3.10+) |
| Database | SQLite (swap for PostgreSQL by changing `SQLALCHEMY_DATABASE_URL` in `backend/app/database.py`) |
| Strength engine | zxcvbn + custom entropy calc |
