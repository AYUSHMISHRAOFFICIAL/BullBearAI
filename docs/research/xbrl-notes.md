# XBRL notes (planned implementation reference)

These notes capture the semantics the extractor and normalizer must respect.
No extraction code is implemented yet.

## What must be preserved

- Raw fact elements and their QName/taxonomy prefix
- Context IDs, entity identifier, period, and dimension members
- Unit references and scaling (`decimals`, `scale`, `sign`)
- Numeric precision as filed, not silently rounded
- The distinction between instant (`instant`) and duration
  (`startDate`/`endDate`) contexts
- Filing date and reporting date as separate fields

## Context handling

1. Parse contexts into entity, period, and explicit/typed dimensions.
2. Resolve each fact's `contextRef` and `unitRef`.
3. Keep segment and scenario dimensions in the fact record.
4. Do not drop dimensions during normalization; mark them as part of the fact
   identity. A "consolidated" fact and a "single-segment" fact are different.

## Period semantics

| Situation | Required treatment |
| --- | --- |
| Duration ~3 months | candidate quarterly flow; verify against filing labels |
| Duration ~6/9/12 months | candidate cumulative flow; never assume annual unless confirmed |
| Instant context | balance-sheet stock |
| Ratio / percentage | dimensionless derived metric; retain inputs |
| Per-share value | requires shares basis and dimension context |
| Ambiguous labels | store as `unverified`; do not guess |

## Scaling and units

- Convert to canonical units only after recording the original unit and scale.
- INR crore, INR lakh, and INR must remain distinguishable until normalized with
  an explicit conversion that is recorded in provenance.
- Shares, percentages, ratios, and currency amounts are never interchangeable.

## Conflicts and revisions

- Two filings reporting different values for the same fact key produce a
  conflict record, not an overwrite.
- Restatements link to prior facts via `supersedes` / `superseded_by`.
- Both as-reported and as-restated values remain available for point-in-time
  analysis.

## Standalone vs consolidated

- Statement type is part of the fact key.
- Never sum or compare standalone and consolidated facts implicitly.
- Agents must state which statement type supports each claim.

## Look-ahead bias

A fact is usable on an as-of date only if its filing date is on or before that
date. A restated value filed later cannot be used to justify a historical
decision. Derived metrics must use the input versions available at that time.
