# Development setup

## Requirements

- Python 3.11 or newer
- `pip` and `venv`
- Git (for cloning/versioning; this scaffold is not initialized automatically)
- Optional: PostgreSQL for future storage work (not needed for the scaffold)

## Steps

```bash
git clone <your-repository-url>
cd bull-vs-bear-ai

python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements-dev.txt
pip install -e .

cp .env.example .env        # Windows: copy .env.example .env
```

Edit `.env` locally. Never commit it. The YAML files in `config/` contain
non-secret defaults and documented placeholders.

## Common commands

| Command | Purpose |
| --- | --- |
| `make help` | show targets |
| `make check` | validate syntax, Python imports, TOML, and YAML |
| `make test` | run `pytest` |
| `make lint` | run `ruff check` |
| `make format` | run `ruff format` |
| `make typecheck` | run `mypy` |

On Windows without `make`, run the underlying commands directly, for example:

```powershell
python scripts/validate_project.py
python -m pytest
python -m ruff check src tests scripts
```

## Layout notes

- Source code lives in `src/bull_bear_ai/` and is installed in editable mode.
- `data/` subfolders are intentionally empty; downloaded filings and generated
  datasets are gitignored.
- `tests/fixtures/` is reserved for future *minimal, non-sensitive* fixtures;
  no fake company records are included.

## Troubleshooting

- If imports fail, confirm `pip install -e .` ran inside the activated venv.
- If `yaml` is missing, reinstall `requirements-dev.txt`.
- CI uses Python 3.11 and 3.12; use a matching local interpreter when possible.
