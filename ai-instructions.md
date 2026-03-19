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
│   ├── components/   ← Reusable UI components
│   └── __tests__/    ← Vitest unit tests (mirrors src structure)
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

### Unit testing (frontend)
Tests live in `src/__tests__/` mirroring src structure:
```typescript
// src/__tests__/stores/auth.spec.ts
import { describe, it, expect, vi, beforeEach } from 'vitest'
import { setActivePinia, createPinia } from 'pinia'
import { useAuthStore } from '@/stores/auth'
```

---

## Running the project

```bash
make dev          # Docker: all services
make test         # All tests (backend + unit + e2e)
make test-unit    # Frontend unit tests only (Vitest)
make test-e2e     # Playwright E2E tests
make lint         # All linting
make format       # Auto-format all code
```
