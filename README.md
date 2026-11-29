# Bull vs Bear AI

**Agentic financial research and intelligence for Indian equity markets.**

> **Development status: early scaffold.** This repository currently contains the
> project structure, documentation, configuration templates, and placeholder
> modules. No ingestion, analysis, agent, prediction, API, or dashboard
> functionality is operational yet. Everything described as a feature below is
> **planned** or **under development** unless explicitly stated otherwise.

---

## 1. Problem statement

Public financial disclosures for Indian listed companies are available, but they
are difficult to use consistently:

- Filings arrive in multiple formats (XBRL/XML integrated filings and legacy
  financial-result tables) with different taxonomies, units, and period
  conventions.
- The same economic fact can appear as a quarterly flow, a cumulative flow, a
  balance-sheet stock, a ratio, or a per-share value. Mixing these categories
  produces misleading comparisons.
- Standalone and consolidated statements coexist and must never be blended
  silently.
- Revised or conflicting facts are common; overwriting one version with another
  destroys auditability.
- Research output is often a narrative without traceable evidence, making it
  hard to challenge a conclusion.

Bull vs Bear AI is intended to turn these disclosures into **normalized,
provenance-preserving financial facts**, and then produce **explainable bull,
bear, and judgment perspectives** grounded in those facts.

## 2. Project vision

Build an India-first, evidence-first research platform where:

1. every financial fact retains its source, reporting date, filing date, unit,
   dimensions, and original XBRL representation;
2. conflicting facts are preserved and reconciled explicitly, never silently
   overwritten;
3. analysis is reproducible and resistant to look-ahead bias;
4. multiple agent perspectives argue from the same verified fact set; and
5. a universal normalized schema allows future US market coverage through SEC
   EDGAR adapters without rewriting the intelligence layer.

## 3. Key planned features

| Area | Planned capability | Status |
| --- | --- | --- |
| Ingestion | NSE integrated filing (XBRL) ingestion | Planned |
| Ingestion | NSE legacy financial-results ingestion | Planned |
| Ingestion | XML/XBRL extraction with context preservation | Planned |
| Normalization | Fact normalization, context parsing, taxonomy and unit mapping | Planned |
| Validation | Data-quality checks, reconciliation, provenance, anomaly detection | Planned |
| Intelligence | Ratios, trends, financial health, contradiction detection, management credibility | Planned |
| Agents | Bull, Bear, and Judge agents with evidence retrieval and orchestration | Planned |
| Simulation | Scenario analysis, what-if analysis, forecasting, risk prediction | Planned |
| API | FastAPI service over a modular service layer | Planned |
| Dashboard | Streamlit research dashboard, comparison views, Bull vs Bear reports | Planned |
| Expansion | SEC EDGAR adapters and country-specific providers | Planned |

## 4. System architecture overview

```
Source filings (NSE integrated / legacy)
        |
        v
[ ingestion ]  ->  [ extraction ]  ->  [ normalization ]
        |                                    |
        v                                    v
[ validation + provenance + reconciliation ]
        |
        v
[ storage: normalized facts + original facts ]
        |
        +--> [ intelligence: ratios, trends, health, contradictions ]
        |                |
        |                v
        |         [ evidence retrieval ]
        |                |
        |                v
        |    [ Bull Agent ]  [ Bear Agent ]  ->  [ Judge Agent ]
        |                |
        |                v
        |         [ simulation / forecasting ]
        |
        +--> [ FastAPI service ]  ->  [ Streamlit dashboard ]
```

Each layer is isolated behind module boundaries so that providers, taxonomies,
and agents can evolve independently. See
[`docs/architecture/system-overview.md`](docs/architecture/system-overview.md)
and the rest of [`docs/architecture/`](docs/architecture/) for responsibilities
and design principles.

### Financial data principles (non-negotiable)

- Preserve original XBRL facts and contexts alongside normalized values.
- Preserve reporting dates, filing dates, units, dimensions, and source
  provenance.
- Distinguish quarterly flows, cumulative flows, balance-sheet stocks, ratios,
  and per-share metrics.
- Never silently overwrite conflicting financial facts.
- Avoid look-ahead bias in historical backtesting: only information available
  as of the analysis date may be used.
- Keep standalone and consolidated financial statements separate.
- Treat uncertain reporting-period semantics as **unverified** until validated.

## 5. Technology stack

- **Language:** Python 3.11+
- **Packaging:** `pyproject.toml` (setuptools), pip requirements files
- **Core runtime:** FastAPI, Uvicorn, Pydantic, PyYAML, SQLAlchemy
- **Data/XML:** pandas, lxml
- **Dashboard:** Streamlit
- **Testing/linting:** pytest, pytest-cov, Ruff, mypy
- **Database:** PostgreSQL-compatible schema (planned)
- **CI:** GitHub Actions

No paid APIs or paid data services are included.

## 6. Repository structure

```
bull-vs-bear-ai/
├── README.md, LICENSE, .gitignore, .env.example
├── pyproject.toml, requirements*.txt, Makefile
├── docs/                  architecture, development, research documentation
├── config/                settings, company universe, logging (YAML)
├── data/                  raw / interim / processed / external (gitignored content)
├── notebooks/             exploratory analysis (README + XBRL exploration)
├── src/bull_bear_ai/      application package
│   ├── core/              configuration, logging, exceptions
│   ├── ingestion/         providers, extractors, pipeline
│   ├── normalization/     facts, contexts, taxonomy, units, periods
│   ├── validation/        quality, reconciliation, provenance, anomalies
│   ├── intelligence/      ratios, trends, health, contradictions, credibility
│   ├── agents/            bull, bear, judge, evidence, orchestration
│   ├── simulation/        scenarios and forecasting
│   ├── storage/           database, models, repositories
│   ├── api/               FastAPI app and routes
│   └── dashboard/         Streamlit app
├── tests/                 unit, integration, fixtures
├── scripts/               environment setup and project validation helpers
└── .github/workflows/     CI
```

The directory above describes the repository root; in this checkout the same
layout applies starting at the repository root directory.

## 7. Installation

```bash
# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# Install runtime and development dependencies
pip install -r requirements-dev.txt
pip install -e .

# Copy the environment template and edit it locally (never commit secrets)
cp .env.example .env
```

See [`docs/development/setup.md`](docs/development/setup.md) for details.

## 8. Environment configuration

Configuration is split between `.env` (local secrets and machine-specific
paths) and YAML files in `config/` (documented, non-secret defaults):

- `config/settings.yaml` — application, database, ingestion, and agent settings
- `config/company_universe.yaml` — watchlist placeholders (no company data shipped)
- `config/logging.yaml` — logging format and levels
- `.env.example` — placeholder variables only

`.env`, local databases, and downloaded filings are excluded by `.gitignore`.

## 9. Running the project (once implemented)

Currently these commands validate the scaffold only:

```bash
make help                 # list available commands
make check                # syntax + configuration validation
make test                 # run the test suite
```

Planned commands, **not yet functional**:

```bash
make run-api              # start FastAPI service (planned)
make run-dashboard        # start Streamlit dashboard (planned)
make ingest               # run ingestion pipeline (planned)
```

The package entry point `python -m bull_bear_ai.main` is a placeholder.

## 10. Roadmap

See [`docs/development/roadmap.md`](docs/development/roadmap.md). High level:

1. **Phase 0 — scaffold:** repository, docs, configuration, CI. *(current)*
2. **Phase 1 — data foundation:** NSE ingestion, XBRL extraction, normalized
   fact store, provenance, reconciliation.
3. **Phase 2 — intelligence:** ratios, trends, financial health, contradiction
   and credibility analysis.
4. **Phase 3 — agentic research:** evidence retrieval, Bull/Bear/Judge agents,
   explainable reports.
5. **Phase 4 — simulation and interfaces:** scenarios, forecasting, FastAPI,
   Streamlit dashboard.
6. **Phase 5 — expansion:** SEC EDGAR adapters and multi-country schema support.

## 11. Contributing

1. Fork the repository and create a feature branch.
2. Keep changes focused and add tests for new behavior.
3. Run `make lint`, `make check`, and `make test` before opening a PR.
4. Never commit secrets, downloaded filings, generated datasets, or dummy
   company records.
5. Document financial-semantics decisions in `docs/research/` when relevant.

## 12. License

Released under the [MIT License](LICENSE).
