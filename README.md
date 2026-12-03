# Nexus AI CRM

A polished, full-stack CRM portfolio project built with **Next.js 15 + TypeScript**, **FastAPI**, **PostgreSQL**, and **Claude API**. It includes a responsive SaaS dashboard, customer and lead management, sales pipeline, order tracking, tasks, activity timeline, AI copilot, and demo WooCommerce integration surface.

> This repository is an interview-ready MVP, not a claim of a fully hardened enterprise deployment. Claude requires your own API key. WooCommerce is in demo mode until store credentials and webhook verification are configured.

## Features

- **Dashboard:** revenue trend, sales funnel, customer KPIs, recent customer list, activity feed.
- **Customers:** searchable customer directory; create, edit via API, delete, CSV export; lifetime value and segmentation.
- **Leads:** lead scoring display, source, owner, value, and editable pipeline stage.
- **Sales pipeline:** deal cards grouped by stage, deal values and probabilities, stage changes persisted to PostgreSQL.
- **Orders:** customer-linked order history with order status and channel.
- **Tasks & activity:** create and complete tasks, view activity timeline.
- **Nexus AI Copilot:** Claude-powered chat and insight endpoints; deterministic demo responses when no key is configured.
- **Integrations:** WooCommerce demo-store status, Claude setup guidance, PostgreSQL status.
- **Persistence:** SQLAlchemy models and automatic demo seed data on first startup.

## Architecture

```text
Browser (Next.js 15 / TypeScript / Tailwind / Recharts / Framer Motion)
             │ REST / JSON
             ▼
FastAPI (Pydantic validation / SQLAlchemy ORM / Claude service)
             │ psycopg
             ▼
        PostgreSQL 16
```

## Quick start (Docker — recommended)

1. Install Docker Desktop and start it.
2. In this folder, copy `.env.example` to `.env` (already included for local convenience).
3. Open `.env` and set `ANTHROPIC_API_KEY` to your own key. Leave it blank to use demo AI responses.
4. From the project root, run:

```bash
docker compose up --build
```

5. Open:
   - Frontend: http://localhost:3000
   - API docs: http://localhost:8000/docs
   - Health: http://localhost:8000/health

The first run builds containers and seeds sample CRM records. The database volume persists data between restarts. To reset the demo database:

```bash
docker compose down -v
docker compose up --build
```

## Run without Docker

You need Python 3.12+, Node.js 22+, and PostgreSQL 16+.

### Backend

```bash
cd backend
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Set `DATABASE_URL` to your local PostgreSQL database and run:

```bash
uvicorn app.main:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Set `NEXT_PUBLIC_API_URL=http://localhost:8000/api` if your API is hosted elsewhere.

## Claude configuration

Add these values to the root `.env` file:

```env
ANTHROPIC_API_KEY=your-anthropic-api-key
ANTHROPIC_MODEL=claude-3-5-haiku-latest
```

Restart the backend after changing environment variables. The key is read only by the backend and is never sent to the browser. The AI endpoint uses CRM counts and at-risk account names as context. Do not put API keys in frontend environment variables.

## API overview

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Service health |
| GET | `/api/dashboard` | KPI and chart data |
| GET / POST | `/api/customers` | List / create customers |
| PATCH / DELETE | `/api/customers/{id}` | Update / delete customer |
| GET / POST | `/api/leads` | List / create leads |
| PATCH | `/api/leads/{id}` | Update lead stage and fields |
| GET / POST | `/api/deals` | List / create deals |
| PATCH | `/api/deals/{id}` | Update deal stage and fields |
| GET | `/api/orders` | List orders with customer details |
| GET | `/api/activities` | Recent activity timeline |
| GET / POST | `/api/tasks` | List / create tasks |
| PATCH | `/api/tasks/{id}` | Complete / reopen task |
| POST | `/api/ai/chat` | CRM copilot chat |
| POST | `/api/ai/insights` | AI-generated business insights |

Interactive API documentation is available at `/docs`.

## Project structure

```text
nexus-ai-crm/
├── backend/
│   ├── app/
│   │   ├── ai.py             # Claude integration + demo fallback
│   │   ├── config.py         # Environment configuration
│   │   ├── database.py       # SQLAlchemy engine/session
│   │   ├── main.py           # FastAPI routes and lifecycle
│   │   ├── models.py         # PostgreSQL data models
│   │   ├── schemas.py        # Pydantic request/response schemas
│   │   └── seed.py           # Demo dataset
│   ├── tests/
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── app/                  # Next.js app and global design system
│   ├── lib/api.ts            # Typed API helper
│   ├── Dockerfile
│   └── package.json
├── .env.example
└── docker-compose.yml
```

## Quality checks

Backend tests:

```bash
cd backend
pytest
```

Frontend production build:

```bash
cd frontend
npm run build
```

## Important next steps before calling it production-grade

1. Add JWT authentication, refresh-token rotation, password reset, and role-based access control.
2. Add Alembic migrations instead of relying on `create_all` for schema changes.
3. Implement WooCommerce OAuth/API credentials, incremental sync, webhook signature verification, retries, and sync logs.
4. Add background workers for scheduled sync and email workflows.
5. Add tenant-level data isolation, audit logging, rate limits, CSRF/security headers, and secrets management.
6. Add Playwright end-to-end tests and broader pytest coverage.

These are deliberately documented as next steps rather than presented as already implemented.
