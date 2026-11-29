# Financial data model (planned)

This document defines the intended normalized fact model. It is a design target,
not an implemented schema.

## Core principle

A financial fact is meaningless without context. The system stores both the
**original filed representation** and a **normalized interpretation**, linked by
a stable identifier.

## Universal fact fields (planned)

| Field | Purpose |
| --- | --- |
| `fact_id` | stable identifier for the normalized fact |
| `entity_id` | issuer identity (verified against source) |
| `source_filing_id` | filing that supplied the fact |
| `raw_fact_ref` | pointer to the original XML/XBRL element |
| `concept` | normalized concept name (taxonomy-mapped) |
| `raw_concept` | original taxonomy/QName as filed |
| `value` | numeric or textual value as normalized |
| `unit` | canonical unit (e.g. INR, shares, ratio, percent) |
| `scale` | original scaling/decimals information |
| `period_start`, `period_end` | reported period boundaries |
| `period_type` | instant or duration |
| `flow_category` | quarterly flow, cumulative flow, stock, ratio, per-share |
| `dimensions` | XBRL dimensions/members (segment, scenario) |
| `statement_type` | standalone or consolidated |
| `reporting_date` | date reported by the issuer |
| `filing_date` | date the filing was made public |
| `extraction_method` | integrated XBRL vs legacy table parser |
| `confidence_status` | verified / unverified / conflicted |
| `provenance` | source URL, checksums, parser version |
| `supersedes` / `superseded_by` | revision lineage when applicable |

## Fact categories

- **Quarterly flow:** income/expense/cash-flow for a quarter.
- **Cumulative flow:** year-to-date or longer-duration flow.
- **Balance-sheet stock:** value at an instant.
- **Ratio:** dimensionless or computed metric; must retain formula inputs.
- **Per-share metric:** requires shares basis and dimension context.

These categories are never interchanged automatically. Comparing a quarterly
flow with a cumulative flow is a validation error unless explicitly normalized
with a documented derivation.

## Provenance and validation

- Original facts and contexts are preserved unchanged.
- Reporting date, filing date, units, dimensions, and source are mandatory.
- Conflicting facts are stored side by side with a conflict record; nothing is
  silently overwritten.
- Uncertain period semantics are marked `unverified` until validated.
- Standalone and consolidated statements are always kept separate.

## Backtesting rule

Historical analysis uses a point-in-time view keyed by `filing_date`. Restated
values are appended as new versions. A backtest must never see a fact that was
not publicly available on its as-of date.

## Future US support

The same normalized schema is intended to receive SEC EDGAR facts via a separate
adapter. Country-specific taxonomies remain in `raw_concept`/`dimensions`; only
verified mappings populate `concept`.
