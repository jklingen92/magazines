# Magazines

Django + DRF backend (`backend/`) and Vite React + Bootstrap frontend (`frontend/`).
Auth is email/password with Django session cookies and CSRF.

Prerequisites: Python (see `.python-version`), Node (see `.nvmrc`), Docker.

## Database

```
docker compose up -d db
```

Then, in the shell you run the backend from:

```
export DATABASE_URL=postgres://magazines:magazines@localhost:5433/magazines
```

The database listens on localhost port 5433. Set `DB_PORT` before `docker compose up` to use another port, and match it in `DATABASE_URL`.

If `DATABASE_URL` is unset, the backend falls back to a local `db.sqlite3` file (this is what the tests use).

## Backend

```
python -m venv .venv
. .venv/bin/activate
cd backend
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

API runs on http://localhost:8000 (`/api/auth/{csrf,register,login,logout,me}/`).
Optional: `python manage.py createsuperuser` for `/admin/`.

Demo data (publishers, magazines, user `demo@example.com` / `demo-password` with three subscriptions): `python manage.py loaddata demo`.
Subscriptions API: `GET /api/subscriptions/` and `/api/subscriptions/<id>/` (current user only).

Tests:

```
pytest
```

## Frontend

```
cd frontend
npm ci
npm run dev
```

Open http://localhost:5173. Vite proxies `/api` to the backend, so cookies stay same-origin.

Tests:

```
npm test
```
