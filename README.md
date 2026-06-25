Product Warehouse — FastAPI backend + static frontend

Overview

This repository contains a small FastAPI backend and a polished, static frontend that talks to it.

Backend
- Entry: `main.py`
- Models: `models.py`, `database_models.py`
- DB: SQLAlchemy (simple local DB created by the app)

Frontend
- Static SPA: `frontend/public/index.html` (searchable product grid + add/edit/delete)

Quick prerequisites
- Python 3.10+ (you already have a venv in `myenv`)
- Recommended packages: `fastapi`, `uvicorn`, `sqlalchemy`, `pydantic`

Run the backend (PowerShell)

```powershell
# activate venv (if you have the provided myenv)
.\myenv\Scripts\Activate.ps1
# install deps (if needed)
pip install fastapi uvicorn sqlalchemy pydantic
# run the API
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Run the static frontend

```powershell
# serve the static files from the public folder on port 5173
cd frontend\public
python -m http.server 5173
# then open http://localhost:5173 in your browser
```

Alternative
- Use the VS Code Live Server extension to open `frontend/public/index.html`.
- If you prefer a React dev server (npm-based), I can scaffold a `frontend` React app and add npm scripts.

API endpoints
- GET `/products` — list all products
- GET `/product/{id}` — get a product
- POST `/product` — create product (JSON body matches `models.Product`)
- PUT `/product?id={id}` — update product (JSON body matches `models.Product`)
- DELETE `/product?id={id}` — delete product

Notes
- I added CORS in `main.py` to allow `http://localhost:5173` to call the API.
- Frontend expects the backend at `http://127.0.0.1:8000`. If you run the backend on a different host/port, open `frontend/public/index.html` and adjust the `API` constant at the top of the script.

Next steps I can help with
- Run a quick test locally and confirm the UI talks to the API
- Convert the static SPA into a React app with npm scripts
- Add `requirements.txt` or a proper `package.json`

If you want me to run a local test now, tell me and I'll run the backend and load the frontend checks (I can only run commands in the workspace environment, tell me which approach you prefer).