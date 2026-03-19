# CI/CD Files

GitHub Actions workflows:
- `backend-ci.yml` — runs on every push/PR: pytest + Black + isort check
- `frontend-ci.yml` — runs on every push/PR: ESLint + Prettier check + Playwright

---

## .github/workflows/backend-ci.yml

```yaml
name: Backend CI

on:
  push:
    branches: [main]
    paths:
      - 'backend/**'
      - '.github/workflows/backend-ci.yml'
  pull_request:
    branches: [main]
    paths:
      - 'backend/**'

jobs:
  test:
    name: pytest + lint
    runs-on: ubuntu-latest

    services:
      postgres:
        image: postgres:16-alpine
        env:
          POSTGRES_DB: lti_test_db
          POSTGRES_USER: lti_user
          POSTGRES_PASSWORD: lti_password
        ports:
          - 5432:5432
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5

    steps:
      - uses: actions/checkout@v4

      - name: Set up Python 3.12
        uses: actions/setup-python@v5
        with:
          python-version: '3.12'

      - name: Install uv
        uses: astral-sh/setup-uv@v3
        with:
          version: 'latest'

      - name: Install dependencies
        working-directory: ./backend
        run: uv sync

      - name: Check formatting (Black)
        working-directory: ./backend
        run: uv run black --check .

      - name: Check import sorting (isort)
        working-directory: ./backend
        run: uv run isort --check-only .

      - name: Run tests
        working-directory: ./backend
        env:
          DJANGO_SETTINGS_MODULE: config.settings.development
          DJANGO_SECRET_KEY: ci-secret-key-not-for-production
          DJANGO_DEBUG: "true"
          DB_NAME: lti_test_db
          DB_USER: lti_user
          DB_PASSWORD: lti_password
          DB_HOST: localhost
          DB_PORT: "5432"
        run: uv run pytest --cov=apps --cov-report=xml

      - name: Upload coverage
        uses: codecov/codecov-action@v4
        with:
          file: ./backend/coverage.xml
          flags: backend
```

---

## .github/workflows/frontend-ci.yml

```yaml
name: Frontend CI

on:
  push:
    branches: [main]
    paths:
      - 'frontend/**'
      - '.github/workflows/frontend-ci.yml'
  pull_request:
    branches: [main]
    paths:
      - 'frontend/**'

jobs:
  lint-and-typecheck:
    name: ESLint + TypeScript
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v4

      - uses: pnpm/action-setup@v4
        with:
          version: 9

      - name: Set up Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'pnpm'
          cache-dependency-path: frontend/pnpm-lock.yaml

      - name: Install dependencies
        working-directory: ./frontend
        run: pnpm install --frozen-lockfile

      - name: TypeScript check
        working-directory: ./frontend
        run: pnpm exec vue-tsc --noEmit

      - name: ESLint
        working-directory: ./frontend
        run: pnpm lint

      - name: Prettier check
        working-directory: ./frontend
        run: pnpm exec prettier --check src/

  e2e:
    name: Playwright E2E
    runs-on: ubuntu-latest
    needs: lint-and-typecheck

    steps:
      - uses: actions/checkout@v4

      - uses: pnpm/action-setup@v4
        with:
          version: 9

      - name: Set up Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'pnpm'
          cache-dependency-path: frontend/pnpm-lock.yaml

      - name: Install dependencies
        working-directory: ./frontend
        run: pnpm install --frozen-lockfile

      - name: Install Playwright browsers
        working-directory: ./frontend
        run: pnpm exec playwright install --with-deps chromium

      - name: Run Playwright tests
        working-directory: ./frontend
        env:
          VITE_API_BASE_URL: http://localhost:8000/api
        run: pnpm exec playwright test

      - name: Upload Playwright report
        uses: actions/upload-artifact@v4
        if: failure()
        with:
          name: playwright-report
          path: frontend/playwright-report/
          retention-days: 7
```
