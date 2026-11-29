# Data pipeline (planned)

This document describes the intended ingestion path for NSE filings. No
pipeline logic exists yet.

## Stages

```
1. Discover filing      -> source identifier, filing date, document URL
2. Fetch document       -> raw bytes stored under data/raw with checksum
3. Extract facts        -> original XBRL facts + contexts + dimensions
4. Normalize            -> universal fact schema, units, period classification
5. Validate             -> quality checks, reconciliation, provenance, flags
6. Persist              -> raw and normalized facts stored separately
7. Analyze              -> intelligence and agents consume verified facts only
```

## NSE integrated filings (XBRL)

- Planned adapter: `ingestion/providers/india/nse_integrated.py`.
- Filings are expected as XBRL/XML instances containing facts, contexts, units,
  and taxonomy references.
- The extractor must retain the raw fact element, context ID, unit reference,
  decimals/scale, and dimensional members exactly as filed.
- Facts from standalone and consolidated statements are tagged separately and
  never merged.
- Revised filings create new versions; earlier versions remain queryable.

Open questions to resolve during implementation:

- exact discovery endpoint and pagination behavior,
- treatment of amended filings and their supersession relationships,
- mapping of issuer-specific taxonomy extensions to the universal schema.

## NSE legacy financial results

- Planned adapter: `ingestion/providers/india/nse_legacy.py`.
- Legacy results are tabular disclosures rather than full XBRL instances.
- Expected complications: inconsistent headers, mixed period labels, repeated
  column names, and quarterly vs cumulative values.
- Every parsed cell must carry its source table, row/column label, filing date,
  and reporting period label. If period semantics are ambiguous, the fact is
  stored as `unverified` rather than guessed.

## Reconciliation policy

- Compare facts only within matching entity, statement type (standalone vs
  consolidated), unit, dimension set, and period semantics.
- Differences produce a conflict record with both facts and their provenance.
- Automatic resolution requires an explicit, documented rule; otherwise the
  conflict stays open and downstream research must disclose it.

## Failure handling

- Network failures retry with backoff; failures are logged with source URL.
- Parse failures preserve the raw document for later inspection.
- Partial extracts are marked incomplete and excluded from verified analysis.

## Point-in-time discipline

For any analysis "as of" date `D`, only filings with filing date `<= D` and
facts whose period was knowable at `D` may be used. Restated figures must not be
silently substituted into historical views; record both as-reported and
as-restated values.
