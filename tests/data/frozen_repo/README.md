# Frozen curated files for tests

Copies of curated and fetched records, laid out like the repository. They are test
input, not curation: they may be out of date, and that is intended.

- Never point a test at the live `genes/`, `modules/`, `interpro/`, `rules/`,
  `gocams/`, `publications/` or `projects/` files to check what one record says. Use
  a small inline document, or a copy here when the test needs a realistic one.
- Do not update a copy because the live record changed. Change it only when the code
  under test needs different input.
- Most copies are trimmed: modules have no evidence or notes, UniProt records have no
  reference blocks, some GOA files hold only the rows a test reads, and long
  publications are cut short.
