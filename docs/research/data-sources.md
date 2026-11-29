# Financial data sources (planned)

No data has been downloaded or bundled in this repository. This page records
source characteristics to guide future adapter work.

## NSE integrated filings

- **Market:** India, NSE-listed issuers
- **Format:** XBRL/XML instances with contexts, units, and taxonomy references
- **Planned use:** primary source for structured financial facts
- **Key requirements:**
  - retain raw facts and contexts exactly as filed,
  - capture filing date separately from reporting period,
  - preserve issuer-specific taxonomy extensions,
  - handle amendments as new versions rather than replacements.

## NSE legacy financial results

- **Format:** tabular disclosures (often HTML/PDF-derived tables)
- **Planned use:** coverage for periods without integrated XBRL filings
- **Key requirements:**
  - preserve original row/column labels and table identity,
  - distinguish quarterly from cumulative columns,
  - mark ambiguous period semantics as `unverified`,
  - avoid inferring values not explicitly disclosed.

## SEC EDGAR (future expansion)

- **Market:** US issuers
- **Format:** XBRL company facts and filing documents
- **Planned use:** validate the universal schema beyond India
- **Key requirements:**
  - separate provider package (`providers/us/`),
  - honest user-agent identification,
  - no credentials required for public data,
  - taxonomy mapping only after verification.

## Provider policy

- Prefer official public sources.
- Respect rate limits and robots/terms of use.
- Never bundle scraped datasets in Git.
- Record source URL, retrieval timestamp, and checksum for every raw document.
- Do not introduce paid data APIs into the core project.

## Identity and identifiers

Company identity must be verified against source filings. The shipped
`config/company_universe.yaml` is intentionally empty; placeholder or invented
company records are not acceptable.
