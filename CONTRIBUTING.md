# Contributing to LTI-ATS-Manager

Thank you for contributing! Please follow these guidelines to keep the codebase clean and consistent.

---

## Table of Contents

1. [Getting Started](#getting-started)
2. [Code Style](#code-style)
3. [Commit Conventions](#commit-conventions)
4. [Branch Strategy](#branch-strategy)
5. [Pull Request Workflow](#pull-request-workflow)
6. [Testing Requirements](#testing-requirements)

---

## Getting Started

```bash
# 1. Clone the repo
git clone https://github.com/<org>/LTI-ATS-manager.git
cd LTI-ATS-manager

# 2. Run the init script
chmod +x init-project.sh
./init-project.sh

# 3. Start services
make dev
```

---

## Code Style

### Backend (Python)

- **Formatter**: [Black](https://black.readthedocs.io/) — line length 88. Non-negotiable, no style debates.
- **Import sorting**: [isort](https://pycide.readthedocs.io/en/latest/isort/) with `--profile black`.
- **Architecture**: Business logic belongs in `services.py`. Views handle HTTP only (request parsing, response serialization, permission checks).
- **Type hints**: Required on all function signatures in services and models.
- **Docstrings**: Public service functions must have a one-line docstring explaining what they do.

```bash
# Format before committing
make format
```

### Frontend (TypeScript / Vue)

- **Formatter**: [Prettier](https://prettier.io/) — no semicolons, single quotes, 100 char width.
- **Linter**: [ESLint](https://eslint.org/) with Vue and TypeScript plugins.
- **Components**: Composition API only (`<script setup>`). No Options API.
- **TypeScript**: Strict mode. No `any`. Define types in `src/types/index.ts`.
- **State**: Use Pinia stores. No direct Vuex or global event buses.
- **API calls**: Always go through `src/api/` — never call `axios` directly in components.

```bash
make lint
```

---

## Commit Conventions

We use [Conventional Commits](https://www.conventionalcommits.org/).

### Format

```
<type>(<scope>): <short description>

[optional body]

[optional footer]
```

### Types

| Type | When to use |
|------|-------------|
| `feat` | New feature |
| `fix` | Bug fix |
| `docs` | Documentation only |
| `style` | Formatting, no logic change |
| `refactor` | Code change that neither fixes a bug nor adds a feature |
| `test` | Adding or updating tests |
| `chore` | Build process, dependency updates, tooling |
| `ci` | CI/CD pipeline changes |

### Examples

```
feat(candidates): add status transition endpoint
fix(auth): handle expired JWT token refresh correctly
test(candidates): add factory-boy fixtures for candidate tests
chore(deps): upgrade Django to 5.1.2
```

### Rules

- Subject line is ≤72 characters
- Subject line does not end with a period
- Use imperative mood ("add", not "added" or "adds")
- Reference issue numbers in the footer: `Closes #42`

---

## Branch Strategy

We use **GitHub Flow** (simple feature-branch workflow).

```
main               ← always deployable
└── feature/ats-42-candidate-status-filter   ← your branch
└── fix/ats-17-jwt-refresh-bug
└── chore/upgrade-dependencies
```

### Branch naming

```
<type>/<ticket-id>-<short-description>
```

- `feature/ats-42-candidate-status-filter`
- `fix/ats-17-jwt-bug`
- `chore/upgrade-django`

### Rules

- **Never push directly to `main`**
- Branch off `main` for every change
- Delete branches after merge

---

## Pull Request Workflow

### Before opening a PR

- [ ] All tests pass: `make test`
- [ ] Code is formatted: `make format && make lint`
- [ ] New features have tests
- [ ] API changes update Swagger decorators

### PR template

When you open a PR, fill in:

```markdown
## Summary
<!-- What does this PR do? -->

## Changes
- [ ] Backend changes
- [ ] Frontend changes
- [ ] Database migration
- [ ] Tests added/updated

## Testing
<!-- How did you test this? -->

## Screenshots (if UI change)
```

### Review process

- At least **1 approval** required before merging
- CI must pass (backend tests + frontend lint)
- Squash merge into `main` — keep the commit history clean
- The PR author merges after approval

---

## Testing Requirements

### Backend

- All new services must have unit tests in `backend/tests/`
- Use `factory-boy` for model fixtures — never create objects directly in tests
- New API endpoints need integration tests via `APIClient`
- Run: `make test-backend`

### Frontend Unit Tests

- New stores, composables, and API modules need unit tests in `frontend/src/__tests__/`
- Tests use Vitest + @vue/test-utils
- Mock API calls with `vi.mock()`
- Run: `make test-unit`

### E2E

- New user-facing flows need a Playwright test in `frontend/e2e/`
- Tests must pass against a running dev environment
- Run: `make test-e2e`

### Coverage

- Aim for >80% coverage on `apps/`
- CI will report coverage on every PR

---

## Questions?

Open a GitHub Discussion or ask in the team Slack.
