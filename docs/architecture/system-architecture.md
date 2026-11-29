# Bull vs Bear AI — System Architecture

**Tagline:** Two Perspectives. One Evidence-Driven Verdict.

> **Architecture demonstration, not an implemented platform.** This document
> describes the intended production architecture of Bull vs Bear AI. The current
> repository contains a GitHub-ready scaffold: documentation, configuration
> templates, validation tooling, structural tests, and placeholder module
> contracts. No ingestion network calls, XBRL parsing, financial analysis,
> agent reasoning, API service, or dashboard are operational yet.

---

## 1. Architecture thesis

Indian public financial disclosures are rich but semantically messy. A research
platform that "just adds AI" on top of unstructured filings will produce fluent
but untrustworthy conclusions. This architecture therefore puts **financial data
engineering before intelligence**, and **evidence before argument**.

The system is organized around one continuous value chain:

```
OBSERVE → INGEST → NORMALIZE → VALIDATE → ANALYZE → DEBATE → JUDGE → EXPLAIN
```

| Stage | Meaning in this platform |
| --- | --- |
| **OBSERVE** | Identify official India-first sources and future US sources; record where each document came from. |
| **INGEST** | Fetch raw filings and metadata without interpreting financial meaning. |
| **NORMALIZE** | Parse XBRL/XML and legacy tables into a universal fact model while preserving the original. |
| **VALIDATE** | Run quality, reconciliation, provenance, and anomaly checks; flag conflicts, never overwrite. |
| **ANALYZE** | Compute ratios, trends, health, risk, contradictions, and scenarios from validated facts. |
| **DEBATE** | Give identical validated evidence to specialized Bull and Bear reasoning agents. |
| **JUDGE** | Verify claims, resolve conflicting interpretations, and avoid blind trust in either side. |
| **EXPLAIN** | Emit a cited research report with uncertainty, caveats, and no recommendation claims. |

### Status vocabulary used throughout this document

| Status | Meaning | Current reality |
| --- | --- | --- |
| **IMPLEMENTED / PROTOTYPED** | Exists in the repository today, even if minimal. | Repository scaffold, docs, config templates, `validate_project.py`, structural tests, exception hierarchy, provider/extractor **contracts**. |
| **IN DEVELOPMENT** | Responsibility and interfaces are defined; implementation is the next step. | Normalization, validation, ingestion connectors, XBRL extraction skeletons. |
| **PLANNED** | Designed but not started. | Storage engines, intelligence modules, agents, simulation, FastAPI, Streamlit, SEC EDGAR adapter. |

> The ingestion and XBRL modules are **partially developed prototypes**: class
> and interface skeletons exist, but they do not yet download filings or parse
> real XBRL documents. They are not marked fully implemented.

---

## 2. Layered architecture at a glance

| # | Layer | Responsibility | Status |
| --- | --- | --- | --- |
| 1 | Financial Data Sources | Official and future market disclosures | Prototyped access contracts; sources planned |
| 2 | Data Ingestion Engine | Fetch documents, metadata, provenance | In development (contracts exist) |
| 3 | Financial Data Engineering | Parse, normalize, classify, validate, reconcile | In development (highest priority) |
| 4 | Storage Layer | Raw, normalized, historical, evidence, agent records | Planned |
| 5 | Financial Intelligence Engine | Deterministic analytical evidence | Planned |
| 6 | Agentic AI Debate Engine | Bull ↔ Bear → Judge, orchestrated and cited | Planned |
| 7 | Research Output & Simulation | Explainable artifacts, scenarios, reports | Planned |
| 8 | User Interface & API | Streamlit dashboard and FastAPI services | Planned |

Cross-cutting concerns span every layer: provenance, explainability, logging,
configuration, security, versioning, and look-ahead-bias prevention.

---

## 3. Layer 1 — Financial Data Sources

### India-first sources

- **NSE Integrated Financial Filings** — structured XBRL/XML disclosures.
- **NSE Legacy Financial Results** — tabular financial results where integrated
  XBRL is unavailable.
- **Corporate XBRL/XML Disclosures** — issuer filings with contexts, units, and
  taxonomy extensions.
- **Company Annual Reports** — narrative and statement disclosures.
- **Company Quarterly Results** — quarterly and cumulative reporting.
- **RBI Financial and Economic Data** — macro and sector context.

### Future expansion (separate, not active)

- **SEC EDGAR (United States)**
- **International Financial Data Providers**

**Country-Specific Data Adapters | India First | US-Ready Architecture**

US expansion is introduced through a separate SEC EDGAR provider adapter that
emits the **same universal fact model**. The financial intelligence, agent, and
presentation layers do not change when a new country is added. This is the key
scalability decision in the design.

---

## 4. Layer 2 — Data Ingestion Engine

| Component | Responsibility | Status |
| --- | --- | --- |
| NSE Integrated Filing Connector | Discover and fetch integrated filings. | In development (contract only) |
| NSE Legacy Filing Connector | Discover and fetch legacy result tables. | In development (contract only) |
| XBRL/XML Downloader | Retrieve raw document bytes; preserve checksums. | In development (contract only) |
| Filing Metadata Extractor | Capture filing date, issuer, document type, URL. | In development |
| Historical Filing Collector | Build point-in-time filing history with rate limits. | Planned |
| Source Provenance Tracker | Bind document bytes to source, time, and checksum. | In development |
| Country Adapter Registry | Select India/US provider without changing downstream code. | Planned |

**Ingestion outputs** into Layer 3 are: raw bytes, filing metadata, source URL,
retrieval timestamp, checksum, and provenance identity. Ingestion **never**
decides which financial value is correct.

---

## 5. Layer 3 — Financial Data Engineering (critical layer)

This layer receives messy disclosures and emits trustworthy facts. It carries
the most visual weight in the diagram because research quality is determined
here, not in the LLM layer.

### Processing components

| Component | Responsibility | Status |
| --- | --- | --- |
| XML / XBRL Parser | Parse taxonomy-aware facts, contexts, and units. | In development |
| Context & Period Extractor | Resolve `contextRef`; capture entity, dates, dimensions. | In development |
| Financial Fact Normalizer | Map raw facts to the universal fact schema. | In development |
| Unit Normalizer | Canonicalize INR, crore, shares, percent, ratio, per-share. | In development |
| Taxonomy & Dimension Mapper | Map issuer/taxonomy concepts only when verified. | In development |
| Reporting Period Classifier | Separate quarterly flow, cumulative flow, stock, ratio, per-share. | In development |
| Financial Data Quality Engine | Check required fields, units, periods, provenance. | In development |
| Reconciliation Engine | Compare like-for-like facts and record conflicts. | In development |

### Normalized financial fact model

Every normalized fact carries all of the following. The **raw XBRL fact and its
context remain preserved and linked**; normalization is an interpretation layer,
not a replacement.

| Field | Purpose |
| --- | --- |
| Company Identifier | Verified issuer identity, not a guessed symbol. |
| Financial Concept | Canonical concept after verified taxonomy mapping. |
| Raw Value | Value exactly as filed, including filed scale/sign. |
| Normalized Value | Comparable value after documented conversion. |
| Unit | Canonical unit (INR, shares, ratio, percent, etc.). |
| Reporting Period | Start/end or instant, with period type. |
| Filing Date | When the document became public — drives point-in-time views. |
| Context | Original XBRL context identity and period semantics. |
| Dimensions | Segment/scenario members; part of fact identity. |
| Source Provenance | Source URL, document checksum, parser version, extraction method. |
| Validation Status | `verified`, `unverified`, or `conflicted`. |

### Dedicated validation / warning path

The following conditions never result in silent deletion or overwrite. They
produce explicit flags attached to the fact's `Validation Status`:

- missing units (including ambiguous units),
- conflicting reporting periods,
- duplicate financial facts,
- standalone vs consolidated mismatches,
- taxonomy inconsistencies.

**Golden rule:** raw facts are immutable. If two filings disagree, both facts
remain stored with a conflict record. Only documented, auditable reconciliation
rules may mark one as preferred — and even then the other is not discarded.

---

## 6. Layer 4 — Storage Layer

| Store | Content | Technology posture |
| --- | --- | --- |
| Raw Filing Storage | Original document bytes, checksums, parse inputs | Local file storage + Parquet; storage-agnostic interface |
| Normalized Financial Facts | Universal fact rows with validation status | PostgreSQL (planned) |
| Company & Industry Metadata | Verified issuer and classification metadata | PostgreSQL (planned) |
| Historical Financial Database | Filing versions, restatements, as-reported/as-restated | PostgreSQL + Parquet (planned) |
| Research Evidence Store | Citable evidence packages used by agents | PostgreSQL (planned) |
| Agent Analysis Records | Prompts, claims, citations, verdicts, run configuration | PostgreSQL (planned) |

The design is deliberately storage-agnostic: repositories isolate database
access so PostgreSQL today and columnar/object storage later do not force a
rewrite of the intelligence engine.

---

## 7. Layer 5 — Financial Intelligence Engine

All modules consume **validated financial data** and produce **structured
analytical evidence** with input fact IDs and an `as_of` date. They are
deterministic first; LLM interpretation happens only in the debate layer.

1. Financial Ratio Engine
2. Revenue & Profitability Trend Analysis
3. Balance Sheet Health Analysis
4. Cash Flow Analysis
5. Financial Contradiction Detector
6. Management Credibility Tracker
7. Risk Assessment Engine
8. Financial Scenario Simulator

A ratio computed from a quarterly flow and a cumulative flow is rejected unless
an explicit, documented derivation exists. A stock, ratio, and per-share metric
are never treated as interchangeable inputs.

---

## 8. Layer 6 — Agentic AI Debate Engine (visual centerpiece)

These are **specialized reasoning agents over structured financial evidence**,
not three general chatbots in a group chat.

### Shared evidence contract

All three agents receive the **same validated evidence package** from Evidence
Retrieval. Bull and Bear cannot privately invent a different " reality"; they
may only interpret, weight, and challenge the same cited facts. The Judge
receives both arguments plus the original evidence, so it can verify claims
rather than average opinions.

### A. Bull Agent — positive thesis

- Identifies growth opportunities.
- Evaluates revenue and earnings growth.
- Finds competitive strengths.
- Evaluates profitability improvements.
- Builds a positive investment thesis.
- Retrieves supporting financial evidence via the shared retrieval tool.

### B. Bear Agent — negative thesis

- Identifies financial risks.
- Detects declining performance.
- Challenges aggressive growth assumptions.
- Evaluates debt and cash-flow weaknesses.
- Identifies governance and disclosure concerns.
- Builds a negative investment thesis from the same evidence set.

### C. Judge Agent — evidence review and verdict

- Receives Bull and Bear arguments.
- Checks each claim against source evidence.
- Identifies unsupported claims.
- Resolves conflicting interpretations.
- Weighs financial risks and opportunities.
- Produces a balanced final assessment with open questions.

### Interaction sequence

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

### Supporting orchestration components

| Component | Responsibility |
| --- | --- |
| Evidence Retrieval | Fetch point-in-time, citable facts from the Research Evidence Store and intelligence outputs. |
| Agent Orchestrator | Agent execution, task delegation, shared context, tool access, execution tracking, final report assembly. |
| Claim Ledger | Machine-readable record of claims, citations, challenges, and resolutions. |
| Verdict Builder | Converts Judge output into the explainable research artifact. |

**Explicit guardrails:** the Judge must not blindly trust either agent; every
important claim must resolve to an evidence ID; no fact filed after the analysis
`as_of` date may be used.

---

## 9. Layer 7 — Research Output & Simulation

Outputs are analytical artifacts, **not investment advice**:

- Bull vs Bear Investment Thesis
- Judge's Final Assessment
- Financial Health Score
- Risk Indicators
- Evidence-Backed Financial Claims
- Company Comparison
- What-If Scenario Analysis
- Historical Trend Analysis
- Research Report

The platform intentionally displays no stock recommendation, target price, or
guaranteed return claim. Reports always include evidence citations, data-quality
caveats, and unresolved questions.

---

## 10. Layer 8 — User Interface & API

### Streamlit research dashboard (planned)

- Company Search
- Financial Statement Explorer
- Bull vs Bear Debate Viewer
- Evidence & Citation Explorer
- Financial Comparison Dashboard
- Scenario Simulator

### Backend (planned)

- FastAPI application shell
- Research API
- Company API
- Financial Data API

The API is read-oriented and exposes validation status alongside values, so a
UI can never present an `unverified` fact as a settled conclusion.

---

## 11. Cross-cutting components

| Component | Layers touched | Responsibility |
| --- | --- | --- |
| Data Provenance & Traceability | 1–8 | Source URL, filing date, checksum, parser version, evidence ID. |
| Explainability & Evidence Citations | 5–8 | Every generated claim resolves to source facts. |
| Logging & Monitoring | 1–8 | Run history, failures, latency, provider health; no secrets in logs. |
| Configuration Management | 1–8 | YAML settings + environment overlays; provider enablement flags. |
| Security & Secrets Management | 1, 4, 8 | Environment-only credentials, no committed secrets, local LLM identity. |
| Historical Data Versioning | 3, 4, 5, 7 | As-reported vs as-restated; supersession links; immutable raw layer. |
| Backtesting & Look-Ahead Bias Prevention | 4, 5, 7 | Point-in-time facts keyed by filing date; no future restatements in history. |

---

## 12. Technology decisions

All technologies below are **proposed**. Presence in this table does not mean
they are integrated in the current scaffold.

| Area | Technology | Why it fits |
| --- | --- | --- |
| Programming | Python | Single language across ingestion, analysis, agents, API, dashboard. |
| Data Processing | Pandas, NumPy | Tabular normalization and deterministic analytics. |
| Financial Data | NSE, XBRL/XML, RBI | India-first official/public sources. |
| Storage | PostgreSQL, Parquet | Relational facts + columnar history; scalable and storage-agnostic behind repositories. |
| Backend | FastAPI | Typed, fast, documented read APIs. |
| AI Agents | Python-based agent orchestration | Explicit control flow, auditable tool calls, no opaque framework dependency required. |
| LLM | Local open-weight model via Ollama | Privacy-friendly, no paid API required, suitable for a personal research platform. |
| ML | Scikit-learn, XGBoost | Forecasting/risk experiments after verified facts exist. |
| Frontend | Streamlit | Fast iteration for research dashboards. |
| Development | Google Colab, VS Code | Exploration and maintainable local development. |
| Version Control | Git, GitHub | Reviewable history and CI. |

---

## 13. Accuracy and safety principles encoded in the design

1. Raw financial facts are never silently overwritten.
2. Quarterly and cumulative financial values are not mixed.
3. Stocks, flows, ratios, and per-share metrics are treated differently.
4. Every important generated financial claim is traceable to source evidence.
5. Bull and Bear agents receive the same validated underlying evidence.
6. The Judge Agent does not blindly trust either agent.
7. Historical backtesting prevents look-ahead bias using filing-date views.
8. Standalone and consolidated reporting remain distinguishable everywhere.
9. US expansion uses a separate SEC EDGAR adapter; the intelligence engine is unchanged.

---

## 14. What exists today vs what comes next

| Capability | Today |
| --- | --- |
| Repository structure, docs, config templates, CI, validation script, tests | **Implemented / prototyped** |
| Provider and extractor contracts; exception hierarchy | **Implemented / prototyped (contracts only)** |
| Real NSE downloads, real XBRL parsing, normalization logic | **In development** |
| Validation, reconciliation, storage, intelligence, agents, simulation | **Planned** |
| FastAPI service and Streamlit dashboard | **Planned** |
| SEC EDGAR adapter | **Planned (separate adapter)** |

---

## 15. Related files

- [`architecture-diagram.mmd`](architecture-diagram.mmd) — editable Mermaid source.
- [`architecture-diagram.html`](architecture-diagram.html) — standalone offline HTML that renders the actual Mermaid flowchart with zoom/pan and a presentation-poster toggle.
- [`architecture-overview.svg`](architecture-overview.svg) — vector export for documentation.
- [`architecture-overview.png`](architecture-overview.png) — high-resolution 16:9 raster export for presentations.
- [`data-pipeline.md`](data-pipeline.md), [`financial-data-model.md`](financial-data-model.md),
  [`agentic-architecture.md`](agentic-architecture.md) — deeper component notes.

### Preview locally

```powershell
# Open the interactive view in your default browser
Start-Process docs\architecture\architecture-diagram.html

# Render the Mermaid source with the Mermaid CLI (optional)
npx @mermaid-js/mermaid-cli -i docs\architecture\architecture-diagram.mmd -o architecture.png
```
