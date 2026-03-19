# Linting & Formatting Files

Backend: Black (formatter) + isort (import sorter)
Frontend: Prettier (formatter) + ESLint (linter)

All config is already embedded in `pyproject.toml` and frontend files.
This file documents the rules and how to run them.

---

## Backend — Black + isort

Config lives in `backend/pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ["py312"]
skip-string-normalization = false

[tool.isort]
profile = "black"          # ensures isort output is Black-compatible
line_length = 88
known_first_party = ["apps", "config"]
```

### Run commands

```bash
# Check (CI)
cd backend && uv run black --check .
cd backend && uv run isort --check-only .

# Fix (local)
cd backend && uv run black .
cd backend && uv run isort .

# Or via Makefile
make format
```

### VS Code integration — backend/.vscode/settings.json

```json
{
  "[python]": {
    "editor.defaultFormatter": "ms-python.black-formatter",
    "editor.formatOnSave": true
  },
  "editor.codeActionsOnSave": {
    "source.organizeImports": "explicit"
  },
  "isort.args": ["--profile", "black"]
}
```

---

## Frontend — Prettier

Config in `frontend/.prettierrc`:

```json
{
  "semi": false,
  "singleQuote": true,
  "trailingComma": "es5",
  "printWidth": 100,
  "tabWidth": 2,
  "plugins": ["prettier-plugin-tailwindcss"]
}
```

`prettier-plugin-tailwindcss` automatically sorts Tailwind class names.

### Ignore file — frontend/.prettierignore

```
dist/
node_modules/
playwright-report/
*.md
```

---

## Frontend — ESLint

Config in `frontend/eslint.config.ts` (already written in frontend-files.md).

Key rules:
- `@typescript-eslint/no-unused-vars: error` — catch dead code
- `vue/multi-word-component-names: off` — allow single-word component names
- `no-console: warn` — reminder to remove debug logs before PR

### Run commands

```bash
# Lint + auto-fix
cd frontend && pnpm lint

# Format only
cd frontend && pnpm format

# Or via Makefile
make lint-frontend
make format
```

### VS Code integration — frontend/.vscode/settings.json

```json
{
  "[vue]": {
    "editor.defaultFormatter": "esbenp.prettier-vscode",
    "editor.formatOnSave": true
  },
  "[typescript]": {
    "editor.defaultFormatter": "esbenp.prettier-vscode",
    "editor.formatOnSave": true
  },
  "editor.codeActionsOnSave": {
    "source.fixAll.eslint": "explicit"
  }
}
```

---

## Pre-commit hook (optional)

Add to `.git/hooks/pre-commit` or use `pre-commit` package:

```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/psf/black
    rev: 24.8.0
    hooks:
      - id: black
        language_version: python3.12

  - repo: https://github.com/PyCQA/isort
    rev: 5.13.2
    hooks:
      - id: isort
        args: ["--profile", "black"]
```
