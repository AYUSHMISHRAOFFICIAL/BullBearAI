# Agentic architecture (planned)

**Status:** no agent is implemented. Classes in `src/bull_bear_ai/agents/` are
placeholders defining responsibilities only.

## Roles

### Evidence retrieval

- Finds normalized facts, provenance, and validation flags relevant to a
  research question.
- Returns evidence packages with fact IDs, source filing, filing date,
  reporting period, unit, statement type, and confidence status.
- Must not invent facts or fill gaps with unverified values.

### Bull Agent

- Constructs the strongest evidence-supported case for a positive thesis.
- Every claim cites evidence IDs; uncertainty is stated explicitly.

### Bear Agent

- Constructs the strongest evidence-supported case against the thesis.
- Looks for contradictions, quality issues, and unresolved conflicts.

### Judge Agent

- Evaluates both cases against the same evidence set.
- Produces an explainable conclusion with unresolved questions and confidence.
- Does not average opinions; it resolves claims by evidence quality.

### Orchestrator

- Coordinates retrieval -> bull -> bear -> judge.
- Enforces as-of dates and point-in-time constraints.
- Records the run configuration for reproducibility.

## Workflow

```
question + as_of_date
        |
        v
  evidence retrieval --> verified evidence package
        |
        +--> Bull Agent --> claims with citations
        |
        +--> Bear Agent --> claims with citations
        |
        v
    Judge Agent --> explainable report + open conflicts
```

## Guardrails (to implement)

1. No claim without an evidence ID.
2. No use of facts filed after the as-of date.
3. Explicit handling of standalone vs consolidated statements.
4. Conflicting facts surfaced, never silently chosen.
5. Model prompts and outputs logged for audit (secrets excluded).
6. No paid services required; local or user-configured providers only.

## Explainability output shape (planned)

- thesis summary,
- supporting evidence with citations,
- contradicting evidence with citations,
- data-quality caveats,
- list of unverified assumptions,
- confidence and rationale.
