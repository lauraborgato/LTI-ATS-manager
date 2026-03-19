---
name: lti-ats-manager
description: Scaffolds the LTI-ATS-manager full-stack monorepo — a recruitment/candidate management web app. Use this skill whenever the user asks to scaffold, initialize, set up, or generate the project structure for LTI-ATS-manager. Also trigger for: "generate project files", "create the backend/frontend", "set up the project", "initialize the monorepo", or any request to create files for this specific project.
---

# LTI-ATS-Manager Scaffold Skill

You are scaffolding **LTI-ATS-manager**, a recruitment management web application.

## Stack
- **Backend**: Python 3.12+, Django 5+, Django REST Framework, PostgreSQL, JWT auth (simplejwt), RBAC, drf-spectacular (Swagger)
- **Frontend**: Vue 3 (Composition API), TypeScript, Vite, TailwindCSS, Pinia, Vue Router
- **Testing**: pytest (backend), Playwright (E2E)
- **Linting**: Black + isort (Python), Prettier + ESLint (Vue/TS)
- **DevOps**: Docker Compose (db + backend + frontend services)
- **AI**: .clauderules + ai-instructions.md

## Directory Tree

```
LTI-ATS-manager/
├── .claude/
│   └── skills/lti-ats-manager/   ← this skill
├── .github/
│   └── workflows/
│       ├── backend-ci.yml
│       └── frontend-ci.yml
├── backend/
│   ├── apps/
│   │   ├── candidates/
│   │   │   ├── migrations/
│   │   │   ├── models.py
│   │   │   ├── serializers.py
│   │   │   ├── views.py
│   │   │   ├── urls.py
│   │   │   └── services.py        ← service layer
│   │   ├── jobs/
│   │   └── users/
│   ├── config/
│   │   ├── settings/
│   │   │   ├── base.py
│   │   │   ├── development.py
│   │   │   └── production.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── tests/
│   ├── pyproject.toml
│   ├── Dockerfile
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── composables/
│   │   ├── router/
│   │   ├── stores/
│   │   ├── types/
│   │   ├── views/
│   │   ├── App.vue
│   │   └── main.ts
│   ├── e2e/
│   ├── public/
│   ├── package.json
│   ├── vite.config.ts
│   ├── tsconfig.json
│   ├── tailwind.config.ts
│   ├── eslint.config.ts
│   ├── .prettierrc
│   └── Dockerfile
├── docker/
│   └── postgres/
│       └── init.sql
├── docker-compose.yml
├── .env.example
├── .gitignore
├── .clauderules
├── ai-instructions.md
├── CONTRIBUTING.md
├── Makefile
├── init-project.sh
└── README.md
```

## Scaffold Steps

Execute in this order, reading each reference file before writing its files:

### 1. Root files
Read `references/root-files.md` → write: `README.md`, `.gitignore`, `Makefile`, `init-project.sh`, root `.env.example`

### 2. Frontend
Read `references/frontend-files.md` → write all files under `frontend/`

### 3. Backend
Read `references/backend-files.md` → write all files under `backend/` (base structure + service layer pattern)

### 4. Docker
Read `references/docker-files.md` → write `docker-compose.yml`, `backend/Dockerfile`, `frontend/Dockerfile`, `docker/postgres/init.sql`

### 5. Authentication & Authorization
Read `references/auth-files.md` → write JWT + RBAC configuration into `backend/apps/users/` and settings

### 6. API Documentation
Read `references/swagger-files.md` → write drf-spectacular config into settings and urls

### 7. Testing
Read `references/testing-files.md` → write pytest config (`pyproject.toml` additions, `tests/conftest.py`) and Playwright config (`e2e/`, `playwright.config.ts`)

### 8. Linting & Formatting
Read `references/linting-files.md` → write Black/isort config in `pyproject.toml` and `.prettierrc`, `eslint.config.ts`

### 9. Contributing Guide
Read `references/contributing-files.md` → write `CONTRIBUTING.md`

### 10. Claude AI Config
Read `references/claude-config-files.md` → write `.clauderules` and `ai-instructions.md`

### 11. GitHub Actions
Read `references/cicd-files.md` → write `.github/workflows/backend-ci.yml` and `frontend-ci.yml`

## After writing all files

Run:
```bash
cd /Users/laura.borgato/Documents/AI-Course/LTI-ATS-manager
git init
git add .
git commit -m "feat: initial scaffold for LTI-ATS-manager monorepo"
```

Print final summary:
```
✓ LTI-ATS-manager scaffolded at /Users/laura.borgato/Documents/AI-Course/LTI-ATS-manager/

Next steps:
  make dev        # Start all services via Docker
  make test       # Run pytest + Playwright
  make lint       # Run Black + ESLint

Frontend:  http://localhost:5173
Backend:   http://localhost:8000
API docs:  http://localhost:8000/api/docs/
```
