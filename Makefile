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
	$(MAKE) test-unit
	$(MAKE) test-e2e

test-backend:
	cd backend && uv run pytest

test-unit:
	cd frontend && pnpm test:unit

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
