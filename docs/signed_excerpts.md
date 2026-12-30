# Signed excerpts

Some quotes in this repository come from full texts we may not redistribute, so
`publications/` holds only the abstract. Such a quote cannot be checked against
the cache. `signed_excerpts/` holds short excerpts of those full texts, copied
from a private store (go-claimstore). The reference validator accepts a quote
that is missing from `publications/<STEM>.md` when it exactly matches, after
whitespace is collapsed, an `excerpts[].text` entry in `signed_excerpts/<STEM>.yaml`
(`signed_excerpts_dir` in `conf/reference_validator_config.yaml`).

## What a bundle attests

A bundle records that someone with the full text checked each excerpt against
it. Its `source_md_sha256` names the full text, and each excerpt carries a
`sha256` and a `verified_at`. Nothing in this repository can recompute those
hashes, because the full text is not here. The attestation therefore rests on
the private store's own validation (`just validate` in go-claimstore), not on
anything CI can re-check.

Two kinds of excerpt exist in the store:

- **Contiguous passages** of the full text, for example `PMID_18369462.yaml`.
- **The curator's quote as written in a review**, which may contain `...`
  elisions or editorial brackets, for example `PMID_17085547.yaml`. Each part was
  checked against the full text, but the excerpt as a whole is not a single
  passage.

The validator treats both kinds the same: an exact match verifies the quote.

## Rules

- **Never write or edit a bundle by hand.** Bundles enter the repository only via
  `just sync-signed-excerpts <store>/signed_excerpts`. The recipe copies the
  bundle for every reference cited by a gene review or any other kind that
  `just validate-quotes` checks.
- `just sync-signed-excerpts <store>/signed_excerpts --check` reports drift
  without writing. It needs a local checkout of the private store, so CI cannot
  run it.
- A changed bundle does not re-validate every gene. CI's incoming-quote check
  (`just validate-incoming-quotes`) rechecks, on every PR and merge-queue run,
  each quote in any record that cites a changed bundle's reference.
- A quote verified this way is graded as found. If it carries a
  `full_text_request`, the request is resolved, whatever its reason: a signed
  excerpt was written against the full text for that claim. Cached public full
  text resolves only `VERIFY_SNIPPET_IN_CONTEXT` (see
  `src/ai_gene_review/validation/full_text_request.py`).
