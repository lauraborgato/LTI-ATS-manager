# LTI-ATS-Manager

A web application that manages candidates for a job application company.

## Stack

- **Backend**: Python 3.12+, Django 5, Django REST Framework, PostgreSQL
- **Frontend**: Vue 3 (Composition API), TypeScript, Vite, TailwindCSS
- **Auth**: JWT (simplejwt) + Role-Based Access Control
- **Docs**: Swagger/OpenAPI via drf-spectacular
- **Testing**: pytest + Vitest (unit) + Playwright (E2E)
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
| `make test-unit` | Run frontend unit tests (Vitest) |
| `make lint` | Run Black + ESLint |
| `make migrate` | Run Django migrations |
