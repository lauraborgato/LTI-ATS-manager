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
