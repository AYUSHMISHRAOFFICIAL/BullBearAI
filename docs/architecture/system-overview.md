# System overview

**Status: planned architecture.** This document describes intended module
responsibilities. The current code is a scaffold of placeholders.

## Goal

Convert Indian public financial filings into trustworthy, normalized,
provenance-rich facts, and use those facts to produce explainable Bull/Bear/Judge
research outputs — without hiding uncertainty or discarding conflicting data.

## Layer responsibilities

### 1. Ingestion (`src/bull_bear_ai/ingestion/`)

- `providers/base.py`: common interface and metadata for source providers.
- `providers/india/nse_integrated.py`: planned NSE integrated filing downloader.
- `providers/india/nse_legacy.py`: planned legacy financial-results downloader.
- `providers/india/sec_edgar.py`: **future-market adapter stub** kept alongside
  the India adapters to make the planned extension point visible. It is not an
  India data source and must not be activated for Indian filings. When SEC
  support is built, this stub should move to a `providers/us/` package.
- `extractors/`: planned XML/XBRL parsing that keeps original facts and contexts.
- `pipeline.py`: planned orchestration of fetch -> extract -> normalize -> validate.

Ingestion never decides which fact is "correct"; it records what was filed.

### 2. Normalization (`normalization/`)

Maps raw facts onto a universal normalized schema while preserving the original
representation. Handles contexts (entity, dimensions, periods), units/scaling,
taxonomy differences, and period classification. See
[`financial-data-model.md`](financial-data-model.md).

### 3. Validation (`validation/`)

- quality checks (missing/invalid values, inconsistent units),
- reconciliation across filings and statements,
- provenance records (source, filing date, reporting date, extraction method),
- anomaly detection that **flags** rather than deletes.

Conflicts are preserved with competing facts linked; resolution requires
explicit policy and audit trail.

### 4. Storage (`storage/`)

Planned PostgreSQL-compatible relational store separating raw facts, normalized
facts, provenance, and validation outcomes. SQLAlchemy models and repositories
are placeholders.

### 5. Intelligence (`intelligence/`)

Planned computation of ratios, trends, financial health, contradictions, and
management credibility signals. Every derived metric must reference its input
fact IDs and the as-of date used.

### 6. Agents (`agents/`)

Planned Bull/Bear/Judge workflow driven by retrieved evidence. See
[`agentic-architecture.md`](agentic-architecture.md).

### 7. Simulation (`simulation/`)

Planned scenario and forecasting tooling. All historical simulations must
enforce point-in-time correctness (no look-ahead bias).

### 8. Interfaces (`api/`, `dashboard/`)

FastAPI exposes planned read-oriented endpoints. Streamlit renders planned
research dashboards. Neither is operational in this scaffold.

### 9. Core (`core/`)

Configuration loading, logging setup, and shared exception types. Kept small by
design.

## Cross-cutting rules

1. **Auditability:** a normalized fact can always be traced to the original
   filing element.
2. **Separation of concerns:** providers know sources, normalization knows
   semantics, intelligence knows analysis, agents know argumentation.
3. **Point-in-time correctness:** every analysis has an explicit as-of date.
4. **Fail visibly:** unresolved ambiguity is surfaced as unverified, not
   silently resolved.
5. **No bundled datasets:** the `data/` tree is empty and gitignored.
