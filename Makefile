.PHONY: help install install-dev check test lint format typecheck run-api run-dashboard ingest clean

PYTHON ?= python

help:
	@echo "Available targets:"
	@echo "  install       Install runtime dependencies"
	@echo "  install-dev   Install editable package + development dependencies"
	@echo "  check         Validate Python syntax and configuration files"
	@echo "  test          Run the pytest suite"
	@echo "  lint          Run Ruff lint checks"
	@echo "  format        Apply Ruff formatting"
	@echo "  typecheck     Run mypy"
	@echo "  run-api       (planned) Start the FastAPI service"
	@echo "  run-dashboard (planned) Start the Streamlit dashboard"
	@echo "  ingest        (planned) Run the filing ingestion pipeline"
	@echo "  clean         Remove local Python caches"

install:
	$(PYTHON) -m pip install -r requirements.txt

install-dev:
	$(PYTHON) -m pip install -r requirements-dev.txt
	$(PYTHON) -m pip install -e .

check:
	$(PYTHON) scripts/validate_project.py

test:
	$(PYTHON) -m pytest

lint:
	$(PYTHON) -m ruff check src tests scripts

format:
	$(PYTHON) -m ruff format src tests scripts

typecheck:
	$(PYTHON) -m mypy

run-api:
	@echo "FastAPI service is planned and not yet implemented."
	@exit 1

run-dashboard:
	@echo "Streamlit dashboard is planned and not yet implemented."
	@exit 1

ingest:
	@echo "Ingestion pipeline is planned and not yet implemented."
	@exit 1

clean:
	$(PYTHON) -c "import pathlib, shutil; [shutil.rmtree(p) for p in pathlib.Path('.').rglob('__pycache__')]"
