# Notebooks

Exploratory work only. Notebooks are gitignored by default because they often
contain downloaded filings, intermediate outputs, or sensitive paths.

- `xbrl_exploration/` — reserved for structure inspections of public filing
  samples. The folder contains only `.gitkeep`; no sample filings are included.
- Keep notebooks small and link to documented findings in `docs/research/`.
- Do not commit raw XBRL files, CSV extracts, or invented company data.

If you want to version a notebook deliberately, force-add the specific file
after confirming it contains no data or secrets.
