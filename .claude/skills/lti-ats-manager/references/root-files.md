# Root Files

## README.md

```markdown
# LTI-ATS-Manager

A web application that manages candidates for a job application company.

## Stack

- **Backend**: Python 3.12+, Django 5, Django REST Framework, PostgreSQL
- **Frontend**: Vue 3 (Composition API), TypeScript, Vite, TailwindCSS
- **Auth**: JWT (simplejwt) + Role-Based Access Control
- **Docs**: Swagger/OpenAPI via drf-spectacular
- **Testing**: pytest + Playwright
- **DevOps**: Docker Compose

## Quick Start

```bash
cp .env.example .env
make dev
```

- Frontend: http://localhost:5173
- Backend API: http://localhost:8000/api/
- Swagger docs: http://localhost:8000/api/docs/

## Development

See [CONTRIBUTING.md](./CONTRIBUTING.md) for code style, commit conventions, and PR workflow.

## Commands

| Command | Description |
|---|---|
| `make dev` | Start all services via Docker |
| `make dev-local` | Start frontend + backend without Docker |
| `make test` | Run all tests (pytest + Playwright) |
| `make lint` | Run Black + ESLint |
| `make migrate` | Run Django migrations |
```

---

## .gitignore

```gitignore
# Python
__pycache__/
*.py[cod]
*.pyo
*.pyd
.Python
.env
.venv
venv/
env/
*.egg-info/
dist/
build/
.pytest_cache/
.mypy_cache/
.ruff_cache/
htmlcov/
.coverage
coverage.xml

# Django
*.log
local_settings.py
db.sqlite3
media/
staticfiles/

# Node / Frontend
node_modules/
frontend/dist/
frontend/.env
*.local
.pnpm-debug.log*

# Docker
.docker/

# IDE
.idea/
.vscode/
*.swp
*.swo
.DS_Store

# Playwright
frontend/test-results/
frontend/playwright-report/
frontend/blob-report/
frontend/playwright/.cache/
```

---

## Makefile

```makefile
.PHONY: dev dev-local test lint migrate shell format

# Docker
dev:
	docker compose up --build

dev-down:
	docker compose down

dev-clean:
	docker compose down -v --remove-orphans

# Local dev (no Docker)
dev-backend:
	cd backend && uv run python manage.py runserver

dev-frontend:
	cd frontend && pnpm dev

# Database
migrate:
	docker compose exec backend python manage.py migrate

makemigrations:
	docker compose exec backend python manage.py makemigrations

shell:
	docker compose exec backend python manage.py shell

# Testing
test:
	$(MAKE) test-backend
	$(MAKE) test-e2e

test-backend:
	cd backend && uv run pytest

test-e2e:
	cd frontend && pnpm exec playwright test

# Linting & Formatting
lint:
	$(MAKE) lint-backend
	$(MAKE) lint-frontend

lint-backend:
	cd backend && uv run black --check .
	cd backend && uv run isort --check-only .

lint-frontend:
	cd frontend && pnpm lint

format:
	cd backend && uv run black .
	cd backend && uv run isort .
	cd frontend && pnpm format

# Install dependencies
install:
	cd backend && uv sync
	cd frontend && pnpm install
```

---

## init-project.sh

```bash
#!/usr/bin/env bash
set -euo pipefail

PROJECT_NAME="LTI-ATS-manager"
GITHUB_ORG=""  # Set your GitHub username or org here
REPO_NAME="LTI-ATS-manager"

echo "🚀 Initializing $PROJECT_NAME..."

# Check required tools
for tool in git python3 node pnpm uv docker; do
  if ! command -v "$tool" &>/dev/null; then
    echo "⚠️  $tool is not installed. Please install it before continuing."
    exit 1
  fi
done

# Copy env files
if [ ! -f .env ]; then
  cp .env.example .env
  echo "✅ Created .env from .env.example"
fi

if [ ! -f backend/.env ]; then
  cp backend/.env.example backend/.env
  echo "✅ Created backend/.env"
fi

# Install backend deps
echo "📦 Installing backend dependencies..."
cd backend && uv sync && cd ..

# Install frontend deps
echo "📦 Installing frontend dependencies..."
cd frontend && pnpm install && cd ..

# Install Playwright browsers
echo "🎭 Installing Playwright browsers..."
cd frontend && pnpm exec playwright install --with-deps && cd ..

# Init git if not already
if [ ! -d .git ]; then
  git init
  git add .
  git commit -m "feat: initial scaffold for $PROJECT_NAME"
  echo "✅ Git repository initialized"
fi

# Create GitHub repo (optional — requires gh CLI)
if command -v gh &>/dev/null && [ -n "$GITHUB_ORG" ]; then
  gh repo create "$GITHUB_ORG/$REPO_NAME" --private --source=. --remote=origin --push
  echo "✅ GitHub repository created: $GITHUB_ORG/$REPO_NAME"
else
  echo "ℹ️  Skipping GitHub repo creation (gh CLI not found or GITHUB_ORG not set)"
fi

echo ""
echo "✅ $PROJECT_NAME is ready!"
echo ""
echo "  make dev        # Start all services via Docker"
echo "  make dev-local  # Start without Docker"
echo ""
echo "  Frontend:  http://localhost:5173"
echo "  Backend:   http://localhost:8000"
echo "  API Docs:  http://localhost:8000/api/docs/"
```

---

## .env.example (root)

```dotenv
# Postgres
POSTGRES_DB=lti_ats_db
POSTGRES_USER=lti_user
POSTGRES_PASSWORD=lti_password
POSTGRES_HOST=db
POSTGRES_PORT=5432

# Django
DJANGO_SECRET_KEY=change-me-in-production
DJANGO_DEBUG=true
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1

# JWT
JWT_ACCESS_TOKEN_LIFETIME_MINUTES=60
JWT_REFRESH_TOKEN_LIFETIME_DAYS=7

# Frontend
VITE_API_BASE_URL=http://localhost:8000/api
```
