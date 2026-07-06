# ── Forensic CoC System – Developer Makefile ──────────────────────────────────
.PHONY: install run init-db seed-db upgrade-db reset-db lint clean help

## Install all Python dependencies
install:
	pip install -r requirements.txt

## Launch the Streamlit app
run:
	streamlit run app.py

## Create the MySQL schema (run once after setting up .env)
init-db:
	python init_db.py

## Seed the database with sample personnel and locations
seed-db:
	python seed_data.py

## Apply schema migrations (adds new columns to existing DB)
upgrade-db:
	python upgrade_db.py

## Full reset: drop and recreate schema, then re-seed (DEV ONLY)
reset-db:
	python reset_system.py

## Lint with ruff
lint:
	ruff check .

## Remove Python cache files
clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -name "*.pyc" -delete 2>/dev/null || true

## Show available targets
help:
	@grep -E '^## ' Makefile | sed 's/^## /  /'
