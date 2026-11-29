# Bull vs Bear AI

### Agentic Financial Research & Intelligence Platform for Indian Equity Markets

> **Two Perspectives. One Evidence-Driven Verdict.**

> **Development status: early architecture scaffold.** This repository contains
> the project structure, documentation, configuration templates, an editable
> system architecture, validation tooling, and placeholder module contracts.
> **No ingestion network calls, real XBRL parsing, financial analysis, agent
> reasoning, API service, or dashboard are operational yet.** Features are
> labeled **Implemented / Prototyped**, **In development**, or **Planned**
> throughout this README and in the architecture documents.

---

## Quick links

| Resource | Link |
| --- | --- |
| Interactive architecture | [Open diagram](docs/architecture/architecture-diagram.html) |
| Detailed architecture doc | [system-architecture.md](docs/architecture/system-architecture.md) |
| Editable Mermaid source | [architecture-diagram.mmd](docs/architecture/architecture-diagram.mmd) |
| Vector export (SVG) | [architecture-overview.svg](docs/architecture/architecture-overview.svg) |
| Presentation PNG (16:9) | [architecture-overview.png](docs/architecture/architecture-overview.png) |
| Setup guide | [setup.md](docs/development/setup.md) |
| Roadmap | [roadmap.md](docs/development/roadmap.md) |

---

## 1. Problem statement

Public financial disclosures for Indian listed companies are available, but they
are difficult to use consistently:

- Filings arrive in multiple formats — XBRL/XML integrated filings and legacy
  financial-result tables — with different taxonomies, units, and period
  conventions.
- The same economic fact can appear as a **quarterly flow**, a **cumulative
  flow**, a **balance-sheet stock**, a **ratio**, or a **per-share value**.
  Mixing these categories produces misleading comparisons.
- Standalone and consolidated statements coexist and must never be blended
  silently.
- Revised or conflicting facts are common; overwriting one version with another
  destroys auditability.
- Research output is often a narrative without traceable evidence, making it
  hard to challenge a conclusion.

Bull vs Bear AI is intended to turn these disclosures into **normalized,
provenance-preserving financial facts**, then produce **explainable bull, bear,
and judgment perspectives** grounded in those facts.

---

## 2. Project vision

Build an India-first, evidence-first research platform where:

1. every financial fact retains its source, reporting date, filing date, unit,
   dimensions, and original XBRL representation;
2. conflicting facts are preserved and reconciled explicitly, never silently
   overwritten;
3. analysis is reproducible and resistant to look-ahead bias;
4. multiple agent perspectives argue from the **same verified fact set**; and
5. a universal normalized schema allows future US market coverage through SEC
   EDGAR adapters without rewriting the intelligence layer.

---

## 3. Operating workflow

The platform is designed around one continuous value chain:

```
OBSERVE → INGEST → NORMALIZE → VALIDATE → ANALYZE → DEBATE → JUDGE → EXPLAIN
```

| Stage | Intended meaning |
| --- | --- |
| **OBSERVE** | Identify official India-first sources and future US sources; record where each document came from. |
| **INGEST** | Fetch raw filings and metadata without interpreting financial meaning. |
| **NORMALIZE** | Parse XBRL/XML and legacy tables into a universal fact model while preserving the original. |
| **VALIDATE** | Run quality, reconciliation, provenance, and anomaly checks; flag conflicts, never overwrite. |
| **ANALYZE** | Compute ratios, trends, health, risk, contradictions, and scenarios from validated facts. |
| **DEBATE** | Give identical validated evidence to specialized Bull and Bear reasoning agents. |
| **JUDGE** | Verify claims, resolve conflicting interpretations, and avoid blind trust in either side. |
| **EXPLAIN** | Emit a cited research report with uncertainty, caveats, and no recommendation claims. |

---

## 4. System architecture

![Bull vs Bear AI system architecture](docs/architecture/architecture-overview.png)

The diagram above is a **presentation export**. For exploration:

- **Interactive:** [`architecture-diagram.html`](docs/architecture/architecture-diagram.html) — renders the **actual Mermaid flowchart** from the `.mmd` source, with drag-to-pan, scroll-to-zoom, and a toggle to the presentation poster view. Fully offline; no external dependencies.
- **Editable:** [`architecture-diagram.mmd`](docs/architecture/architecture-diagram.mmd) — Mermaid source with 11 subgraphs and color-coded statuses.
- **Vector:** [`architecture-overview.svg`](docs/architecture/architecture-overview.svg) — 1920×1080 SVG for documentation.
- **Deep dive:** [`system-architecture.md`](docs/architecture/system-architecture.md).

### Layer summary

| # | Layer | Responsibility | Current status |
| --- | --- | --- | --- |
| 1 | Financial Data Sources | NSE integrated/legacy, corporate XBRL/XML, annual/quarterly results, RBI; future SEC EDGAR | Source contracts prototyped; fetching planned |
| 2 | Data Ingestion Engine | Connectors, downloader, metadata extractor, historical collector, provenance tracker | In development (contracts only) |
| 3 | Financial Data Engineering | Parsing, context/period extraction, normalization, taxonomy/unit mapping, quality, reconciliation | In development — highest priority |
| 4 | Storage Layer | Raw filings, normalized facts, metadata, history, evidence, agent records | Planned |
| 5 | Financial Intelligence Engine | Ratios, trends, balance-sheet health, cash flow, contradictions, credibility, risk, scenarios | Planned |
| 6 | Agentic AI Debate Engine | Evidence retrieval → Bull ↔ Bear → claim ledger → Judge → orchestrated report | Planned |
| 7 | Research Output & Simulation | Thesis, verdict, health score, risk indicators, citations, comparison, scenarios, report | Planned |
| 8 | User Interface & API | Streamlit dashboard views; FastAPI research/company/financial APIs | Planned |

### Agent interaction (planned)

```
Validated Financial Evidence
        ↓
Evidence Retrieval (shared, cited, as-of constrained)
        ↓
Bull Agent  ↔  Bear Agent        (thesis ⇄ counter-thesis, structured claims)
        ↓
Evidence-Based Debate            (claim ledger with citations)
        ↓
Judge Agent                      (verification, conflict resolution)
        ↓
Structured Research Report       (assessment + caveats, not a recommendation)
```

The agents are designed as **specialized reasoning agents over structured
financial evidence**, not three general chatbots. Bull, Bear, and Judge receive
the same validated evidence package; the Judge independently verifies claims
instead of averaging opinions.

---

## 5. Feature status matrix

| Area | Capability | Status |
| --- | --- | --- |
| Repository | Structure, docs, config templates, CI, validation script, tests | **Implemented / Prototyped** |
| Foundation | Provider and extractor contracts, exception hierarchy | **Implemented / Prototyped (contracts only)** |
| Ingestion | NSE integrated filing connector | In development (interface only) |
| Ingestion | NSE legacy financial-results connector | In development (interface only) |
| Ingestion | XBRL/XML downloader and metadata extraction | In development (interface only) |
| Normalization | Fact/context/unit/taxonomy/period handling | In development |
| Validation | Quality, reconciliation, provenance, anomaly detection | In development |
| Storage | PostgreSQL/Parquet persistence and repositories | Planned |
| Intelligence | Ratios, trends, financial health, contradictions, credibility | Planned |
| Agents | Bull, Bear, Judge, evidence retrieval, orchestration | Planned |
| Simulation | Scenarios, what-if analysis, forecasting, risk prediction | Planned |
| API | FastAPI service and modular routes | Planned |
| Dashboard | Streamlit research dashboard and comparison views | Planned |
| Expansion | SEC EDGAR adapter and international providers | Planned (separate adapter) |

---

## 6. Financial data principles (non-negotiable)

- Preserve original XBRL facts and contexts alongside normalized values.
- Preserve reporting dates, filing dates, units, dimensions, and source provenance.
- Distinguish quarterly flows, cumulative flows, balance-sheet stocks, ratios,
  and per-share metrics.
- Never silently overwrite conflicting financial facts.
- Avoid look-ahead bias in historical backtesting: only information available
  as of the analysis date may be used.
- Keep standalone and consolidated financial statements separate.
- Treat uncertain reporting-period semantics as **unverified** until validated.
- Every important generated financial claim must resolve to source evidence.
- The Judge Agent must not blindly trust either arguing agent.
- US expansion uses a separate SEC EDGAR adapter; the universal intelligence
  engine remains unchanged.

---

## 7. Technology stack

All technologies below are **proposed**. Presence in this table does not mean
they are already integrated.

| Component | Technology |
| --- | --- |
| Programming | Python 3.11+ |
| Data Processing | Pandas, NumPy |
| Financial Data | NSE, XBRL/XML, RBI |
| Storage | PostgreSQL, Parquet, local file storage |
| Backend | FastAPI, Uvicorn, Pydantic |
| AI Agents | Python-based agent orchestration |
| LLM | Local open-weight model via Ollama (planned; no paid API) |
| ML | Scikit-learn, XGBoost (planned) |
| Frontend | Streamlit |
| Development | Google Colab, VS Code |
| Version Control | Git, GitHub |
| Testing / linting | pytest, pytest-cov, Ruff, mypy |
| CI | GitHub Actions |

No paid APIs or paid data services are required for the core project.

---

## 8. Repository structure

```text
bull-vs-bear-ai/
├── README.md, LICENSE, .gitignore, .env.example
├── pyproject.toml, requirements*.txt, Makefile
├── docs/
│   ├── architecture/
│   │   ├── system-architecture.md        # detailed architecture doc
│   │   ├── system-overview.md
│   │   ├── data-pipeline.md
│   │   ├── agentic-architecture.md
│   │   ├── financial-data-model.md
│   │   ├── architecture-diagram.mmd      # editable Mermaid
│   │   ├── architecture-diagram.html     # interactive, zoom/pan
│   │   ├── architecture-overview.svg     # vector export
│   │   └── architecture-overview.png     # 16:9 presentation export
│   ├── development/                      # setup + roadmap
│   └── research/                         # data sources + XBRL notes
├── config/                               # settings, universe, logging (YAML)
├── data/                                 # raw / interim / processed / external
├── notebooks/                            # exploratory work
├── src/bull_bear_ai/
│   ├── core/                             # config, logging, exceptions
│   ├── ingestion/                        # providers, extractors, pipeline
│   ├── normalization/                    # facts, contexts, taxonomy, units, periods
│   ├── validation/                       # quality, reconciliation, provenance, anomalies
│   ├── intelligence/                     # ratios, trends, health, contradictions, credibility
│   ├── agents/                           # bull, bear, judge, evidence, orchestration
│   ├── simulation/                       # scenarios and forecasting
│   ├── storage/                          # database, models, repositories
│   ├── api/                              # FastAPI app and routes
│   └── dashboard/                        # Streamlit app
├── tests/                                # unit, integration, fixtures
├── scripts/                              # environment setup + project validation
└── .github/workflows/tests.yml           # CI
```

The tree describes the repository root. In this checkout, the same layout
applies starting at the current directory.

---

## 9. Installation

```bash
# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .\.venv\Scripts\Activate.ps1

# Install runtime and development dependencies
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
pip install -e .

# Copy the environment template and edit it locally (never commit secrets)
cp .env.example .env             # Windows: copy .env.example .env
```

See [`docs/development/setup.md`](docs/development/setup.md) for Windows notes
and troubleshooting.

---

## 10. Environment configuration

Configuration is split between `.env` (local secrets and machine-specific
paths) and YAML files in `config/` (documented, non-secret defaults):

- `config/settings.yaml` — application, database, ingestion, and agent settings
- `config/company_universe.yaml` — empty watchlist schema (no company data shipped)
- `config/logging.yaml` — logging format and levels
- `.env.example` — placeholder variables only

`.env`, local databases, and downloaded filings are excluded by `.gitignore`.

---

## 11. Running and validating

Currently available commands validate the scaffold only:

```bash
make help                 # list available commands
make check                # syntax + imports + TOML/YAML + layout validation
make test                 # run the test suite
make lint                 # Ruff checks
```

On Windows without `make`, run the underlying commands directly:

```powershell
python scripts/validate_project.py
python -m pytest
python -m ruff check src tests scripts
```

Planned commands, **not yet functional**:

```bash
make run-api              # start FastAPI service (planned)
make run-dashboard        # start Streamlit dashboard (planned)
make ingest               # run ingestion pipeline (planned)
```

The package entry point `python -m bull_bear_ai.main` is a placeholder and
requires an editable install or `PYTHONPATH=src`.

### Preview the architecture locally

```powershell
# Interactive HTML (recommended)
Start-Process docs\architecture\architecture-diagram.html

# Optional local server
python -m http.server 8000
# then open http://localhost:8000/docs/architecture/architecture-diagram.html

# Render the editable Mermaid source
npx @mermaid-js/mermaid-cli -i docs\architecture\architecture-diagram.mmd -o docs\architecture\mermaid-preview.png -w 1920
```

---

## 12. Roadmap

See [`docs/development/roadmap.md`](docs/development/roadmap.md). High level:

1. **Phase 0 — scaffold and architecture:** repository, docs, configuration, CI,
   architecture diagrams. *(current)*
2. **Phase 1 — data foundation:** NSE ingestion, XBRL extraction, normalized fact
   store, provenance, reconciliation.
3. **Phase 2 — intelligence:** ratios, trends, financial health, contradiction
   and credibility analysis.
4. **Phase 3 — agentic research:** evidence retrieval, Bull/Bear/Judge agents,
   explainable reports.
5. **Phase 4 — simulation and interfaces:** scenarios, forecasting, FastAPI,
   Streamlit dashboard.
6. **Phase 5 — expansion:** SEC EDGAR adapters and multi-country schema support.

---

## 13. Contributing

1. Fork the repository and create a feature branch.
2. Keep changes focused and add tests for new behavior.
3. Run `make lint`, `make check`, and `make test` before opening a PR.
4. Never commit secrets, downloaded filings, generated datasets, or dummy
   company records.
5. Document financial-semantics decisions in `docs/research/` when relevant.
6. If you change the architecture, update both the Mermaid source and the
   architecture document; regenerate the SVG/PNG exports.

---

## 14. License

Released under the [MIT License](LICENSE).
