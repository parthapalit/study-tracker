# ─────────────────────────────────────────────────────────────────────────────
# Summer Study Tracker — Makefile
# Usage: make <target>
# ─────────────────────────────────────────────────────────────────────────────

PYTHON   := python3
UVICORN  := uvicorn
PORT     := 8000

.PHONY: help install setup run seed reset docker docker-down clean zip

help:          ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
	  awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-14s\033[0m %s\n", $$1, $$2}'

install:       ## Install Python dependencies into current environment
	pip install -r requirements.txt

setup:         ## Full local setup: create DB + install deps + seed
	@echo "Creating database..."
	createdb study_tracker 2>/dev/null || echo "  (DB already exists — skipping)"
	@echo "Installing dependencies..."
	pip install -r requirements.txt
	@echo "Seeding database..."
	$(PYTHON) seed.py

run:           ## Start the FastAPI server (http://localhost:8000)
	$(UVICORN) app.main:app --reload --port $(PORT)

seed:          ## Re-seed the database (drops all data first)
	@echo "Dropping and recreating database..."
	@psql -U PARTH -d postgres -c \
	  "SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname='study_tracker' AND pid <> pg_backend_pid();" \
	  2>/dev/null || true
	dropdb study_tracker 2>/dev/null || true
	createdb study_tracker
	$(PYTHON) seed.py

reset: seed    ## Alias for seed (full reset)

# ── Docker targets ────────────────────────────────────────────────────────────

docker:        ## Build and start with Docker Compose (no local Postgres needed)
	docker compose up --build

docker-down:   ## Stop and remove Docker containers
	docker compose down

docker-reset:  ## Wipe Docker DB volume and restart fresh
	docker compose down -v
	docker compose up --build

# ── Utility ───────────────────────────────────────────────────────────────────

clean:         ## Remove Python cache files
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -name "*.pyc" -delete 2>/dev/null || true

zip:           ## Create a shareable zip (excludes .env, venv, __pycache__)
	@VERSION=$$(date +%Y%m%d); \
	ZIP="study_tracker_$$VERSION.zip"; \
	zip -r "$$ZIP" . \
	  --exclude "*.pyc" \
	  --exclude "*/__pycache__/*" \
	  --exclude ".env" \
	  --exclude ".git/*" \
	  --exclude ".venv/*" \
	  --exclude "venv/*" \
	  --exclude "*.zip"; \
	echo "Created: $$ZIP"
