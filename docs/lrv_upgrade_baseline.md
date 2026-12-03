# linkml-reference-validator 0.9 upgrade baseline

linkml-reference-validator 0.9 checks more than 0.3 did:

- a quote must start and end on whole words, so a quote of "activates" no longer
  matches "inactivates";
- `references[].findings[]` quotes and some titles are now checked.

At the upgrade, 566 quotes and titles that 0.3 accepted failed under 0.9. They are
listed in `conf/lrv_upgrade_baseline.yaml` and reported as **warnings** for a
grace period. Every other failure, including a new quote in a listed file, is an
**error**.

## Causes

Each entry is filed under the cause that says where the fix belongs:

| cause | fix |
|---|---|
| `truncated_quote` (A) | Fix the review's quote. It starts or ends inside a word or number ("COS-7 cel", "EC50=2.", "IL-1" for IL-1β), or ends in a digit onto which the paper's citation superscript is welded ("Sac1" + "32"). For the latter, end the quote a word earlier. `just quote-truncation-audit` finds the same class of problem. |
| `welded_table` (B) | Fix the cached publication. Its table text, or occasionally running text, runs cells together ("PP3420sensor histidine kinase3.38"). Re-extract it with linkml-reference-validator 0.9.1, which writes tables as Markdown rows. Check that no other quote citing it breaks, and re-quote any that span cells. |
| `not_found` (C) | Fix the quote or the cache. The quote or title is not in the cached record at all. |

## It only shrinks

The file records when it was `added`, the date it should be empty by
(`empty_by`, about four weeks later), and its `initial_count`.

- `just lrv-upgrade-baseline init` refuses once the file exists.
- `just lrv-upgrade-baseline prune` only drops entries that now pass.
- Nothing adds an entry.
- `tests/test_lrv_upgrade_baseline.py` fails if the file holds more entries than
  `initial_count`, or if `empty_by` is more than five weeks after `added`.

```bash
just lrv-upgrade-baseline scan    # counts by cause; unlisted failures; entries that now pass
just lrv-upgrade-baseline prune   # after a fix lands
```

An entry is keyed on the quote's path in its document and a digest of its
reference and text. The reference validator plugin, the findings check, `just
validate-quotes`, the incoming-quote check and `validate-predictions` all use
the same key.
