# linkml-reference-validator 0.9 upgrade baseline

linkml-reference-validator 0.9 checks more than 0.3 did:

- a quote must start and end on whole words, so a quote of "activates" no longer
  matches "inactivates";
- `references[].findings[]` quotes and some titles are now checked.

The initial upgrade snapshot contained 560 exceptions for quotes and titles.
The remaining exceptions are listed in `conf/lrv_upgrade_baseline.yaml` and reported as **warnings** for a
grace period. Every other failure, including a new quote in a listed file, is an
**error**.

## Causes

Each entry is filed under the cause that says where the fix belongs:

| cause | fix |
|---|---|
| `truncated_quote` (A) | Fix the review's quote. It starts or ends inside a word or number ("COS-7 cel", "EC50=2.", "IL-1" for IL-1β). `just quote-truncation-audit` finds the same class of problem. |
| `welded_table` (B) | Fix the cached publication. Its table text, or occasionally running text, runs cells together ("PP3420sensor histidine kinase3.38"). Re-extract it with linkml-reference-validator 0.9.1, which writes tables as Markdown rows. Check that no other quote citing it breaks, and re-quote any that span cells. |
| `not_found` (C) | Fix the quote or the cache. Compare the source with the quote or title. Missing text and differences in normalization can both prevent a match. |
| `welded_citation` (D) | Fix the cached publication. The extraction joined the citation to the preceding token ("Sac1" + "32", "TRAP1.31,72"). Restore the citation boundary and validate the complete quote. |

## It only shrinks

The file records when it was `added`, the date it should be empty by
(`empty_by`, about four weeks later), and its `initial_count`.

- The snapshot is frozen. If the file is deleted, restore it from Git.
- `just lrv-upgrade-baseline prune` removes entries that now pass.
- The list is empty (issue 10425), and CI no longer compares it with the base
  branch. Never add a key: fix the quote. The list and this page are being removed.
- The tests pin the original count and both dates independently of the YAML.

```bash
just lrv-upgrade-baseline scan    # counts by cause; unlisted failures; entries that now pass
just lrv-upgrade-baseline prune   # after a fix lands
```

An entry is keyed on the quote's path in its document and a digest of its
reference and text. The reference validator plugin, the findings check, `just
validate-quotes`, the incoming-quote check and `validate-predictions` all use
the same key. Identical keys in different documents share one exception because
the reference validator plugin receives the document without its filename.
