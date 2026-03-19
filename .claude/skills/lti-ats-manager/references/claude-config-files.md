# Claude AI Configuration Files

Files: `.clauderules` (Claude Code rules), `ai-instructions.md` (extended context for AI assistants)

---

## .clauderules

```markdown
# LTI-ATS-Manager — Claude Code Rules

## Project
You are working on **LTI-ATS-Manager**, a recruitment management web application.
- Backend: Python 3.12+, Django 5, Django REST Framework, PostgreSQL
- Frontend: Vue 3 (Composition API), TypeScript, Vite, TailwindCSS, Pinia
- Auth: JWT (simplejwt) + RBAC (admin, recruiter, hiring_manager, candidate)
- Testing: pytest (backend), Playwright (E2E)
- Linting: Black + isort (Python), Prettier + ESLint (Vue/TS)

## Architecture Rules

### Backend
- Business logic ALWAYS goes in `apps/<name>/services.py`, not in views.
- Views only handle: request parsing, permission checks, calling services, returning responses.
- Use type hints on ALL function signatures in services and models.
- New endpoints need `@extend_schema` decorators for Swagger.
- Use `factory-boy` in tests, never create model objects directly.

### Frontend
- Use Composition API with `<script setup>` — never Options API.
- No `any` types. Define all types in `src/types/index.ts`.
- API calls go through `src/api/` — never call `axios` directly in components.
- State management via Pinia stores in `src/stores/`.
- Style with TailwindCSS utility classes — no custom CSS unless unavoidable.

## Commit Style
Conventional Commits: `feat:`, `fix:`, `docs:`, `test:`, `chore:`, `refactor:`, `ci:`
Example: `feat(candidates): add bulk status update endpoint`

## Testing
- Backend: `make test-backend` (pytest)
- E2E: `make test-e2e` (Playwright)
- Always write tests for new services and new API endpoints.

## When editing code
- Read the file before editing.
- Prefer editing existing files over creating new ones.
- Do not add comments unless the logic is non-obvious.
- Do not add type annotations to code you didn't change.
- Format before committing: `make format`.
```

---

## ai-instructions.md

```markdown
# AI Assistant Instructions — LTI-ATS-Manager

This document gives AI assistants (Claude, Copilot, etc.) the context they need to work effectively on this project.

---

## What this project does

LTI-ATS-Manager is an Applicant Tracking System (ATS) — a web application that manages job candidates for a recruitment company.

Core entities:
- **User** — system user with a role (admin, recruiter, hiring_manager, candidate)
- **Job** — a job opening (title, department, status: draft/open/closed)
- **Candidate** — a person who applied (name, email, status pipeline, linked to a Job)

Candidate status pipeline:
```
applied → screening → interview → offer → hired
                                        ↘ rejected
```

---

## Where things live

```
backend/
├── apps/
│   ├── users/        ← Custom User model, JWT auth, RBAC permissions
│   ├── candidates/   ← Candidate model + CRUD + status transitions
│   └── jobs/         ← Job model + CRUD
├── config/
│   ├── settings/     ← base / development / production
│   └── urls.py       ← root URL routing + Swagger endpoints
frontend/
├── src/
│   ├── api/          ← axios client + per-domain API functions
│   ├── stores/       ← Pinia stores (auth, candidates, jobs)
│   ├── types/        ← TypeScript interfaces
│   ├── views/        ← Page components
│   └── components/   ← Reusable UI components
```

---

## Key patterns to follow

### Service layer (backend)
Never put business logic in views. Put it in `services.py`:
```python
# Good — in apps/candidates/services.py
def update_candidate_status(candidate: Candidate, status: str, updated_by: User) -> Candidate:
    candidate.status = status
    candidate.save(update_fields=["status", "updated_at"])
    return candidate

# Bad — in apps/candidates/views.py
def patch(self, request, pk):
    candidate = get_object_or_404(Candidate, pk=pk)
    candidate.status = request.data["status"]  # ← logic in view
    candidate.save()
```

### Composable pattern (frontend)
Extract data fetching into composables:
```typescript
// src/composables/useCandidates.ts
export function useCandidates() {
  const candidates = ref<Candidate[]>([])
  const loading = ref(false)

  async function fetchAll() {
    loading.value = true
    candidates.value = await candidatesApi.list()
    loading.value = false
  }

  return { candidates, loading, fetchAll }
}
```

### Permission checks (backend)
Use permission classes, not inline `if user.role == ...` in views:
```python
class IsRecruiterOrAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.role in ("admin", "recruiter")
```

---

## Running the project

```bash
make dev          # Docker: all services
make test         # All tests
make lint         # All linting
make format       # Auto-format all code
```

---

## Claude system prompt (paste this when starting a new conversation)

```
You are a senior full-stack developer working on LTI-ATS-Manager, a recruitment management web application.

Stack:
- Backend: Python 3.12+, Django 5, Django REST Framework, PostgreSQL
- Frontend: Vue 3 (Composition API), TypeScript, Vite, TailwindCSS, Pinia
- Auth: JWT (simplejwt) + Role-Based Access Control (admin, recruiter, hiring_manager, candidate)
- Testing: pytest + Playwright
- Linting: Black + isort (backend), Prettier + ESLint (frontend)

Architecture rules:
1. Backend business logic goes in services.py, not views. Views handle HTTP only.
2. Frontend uses Composition API with <script setup>. No Options API.
3. All types defined in src/types/index.ts. No `any`.
4. API calls go through src/api/ — not directly in components.
5. New API endpoints need @extend_schema decorators for Swagger.
6. Tests use factory-boy (backend) and Playwright (E2E).

When writing code:
- Read files before editing.
- Prefer editing existing files over creating new ones.
- Follow Conventional Commits: feat:, fix:, docs:, test:, chore:.
- Format with `make format` before committing.
- Write tests for every new service function and API endpoint.
```
```

---

## How to use the Claude system prompt

1. Start a new conversation in Claude.ai or Claude Code.
2. Paste the block above as your first message (or add it to your CLAUDE.md).
3. Claude will have full context on the stack, architecture, and conventions.

For Claude Code specifically, the `.clauderules` file in the project root is loaded automatically — no need to paste anything.
```
