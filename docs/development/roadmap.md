# Roadmap

All items are planned unless a phase is marked current/complete. Dates are
intentionally absent; this is an early-stage personal project.

## Phase 0 — Repository scaffold *(current)*

- [x] Repository structure and documentation
- [x] Configuration templates and environment example
- [x] Placeholder modules with valid imports
- [x] CI workflow and validation script
- [ ] Initial public release / first GitHub push (manual)

## Phase 1 — Data foundation

- [ ] Implement configuration loader and logging bootstrap
- [ ] NSE integrated filing discovery and download (respectful rate limiting)
- [ ] NSE legacy financial-results ingestion
- [ ] XBRL/XML extraction preserving facts, contexts, units, dimensions
- [ ] Universal fact normalization and period classification
- [ ] Standalone vs consolidated separation
- [ ] Provenance store with checksums and filing dates
- [ ] Reconciliation and conflict records
- [ ] Minimal automated tests using real, licensed/public samples (no invented data)

## Phase 2 — Financial intelligence

- [ ] Ratio engine with traceable inputs
- [ ] Trend analysis respecting period semantics
- [ ] Financial health / risk scoring with disclosed methodology
- [ ] Contradiction detection across filings and statements
- [ ] Management credibility signals from verifiable disclosures

## Phase 3 — Agentic research

- [ ] Evidence retrieval over verified facts
- [ ] Bull, Bear, and Judge agents with citation requirements
- [ ] Orchestrator with point-in-time enforcement
- [ ] Explainable report generation
- [ ] Evaluation harness for research quality (no look-ahead bias)

## Phase 4 — Simulation and interfaces

- [ ] Scenario and what-if engine
- [ ] Forecasting and risk prediction with uncertainty ranges
- [ ] FastAPI service and modular service layer
- [ ] Streamlit dashboard: company research, comparison, Bull vs Bear reports

## Phase 5 — Expansion

- [ ] SEC EDGAR adapter under `providers/us/`
- [ ] Country-specific provider registry
- [ ] Multi-currency and multi-taxonomy support
- [ ] Production hardening: migrations, monitoring, access control

## Design constraints throughout

No fake datasets. No silent fact overwrites. No look-ahead bias. No paid APIs
required to run the core project.
