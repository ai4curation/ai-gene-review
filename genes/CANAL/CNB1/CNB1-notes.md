# CNB1 notes

## Scope

- Current record: UniProt `A0A1D8PP58`, CGD `CNB1`, orf19.11492.
- CNB1 encodes calcineurin B, the calcium-binding regulatory subunit of the
  Cmp1/calcineurin A catalytic phosphatase.
- CNB1 was prioritized after CMP1 because calcineurin is an antifungal-relevant
  stress pathway linked to echinocandin and azole tolerance.

## Evidence read

- `PMID:16113294` is abstract-only in the local cache. The abstract supports
  calcineurin protection from serum calcium stress and places calcineurin in a
  calcium-homeostatic pathway, but it does not expose the exact CNB1 deletion
  assay behind the CGD row.
- `PMID:16195452` is also abstract-only locally and does not name Candida CNB1
  or calcineurin in the available abstract. Its xenobiotic row is retained
  because the full-text CGD curation is biologically plausible and Singh et al.
  later showed a direct CNB1 requirement for micafungin tolerance.
- `PMID:19154328` is full-text cached and directly states that deleting either
  C. albicans calcineurin subunit, Cmp1 or Cnb1, blocked hypha formation in the
  20% serum condition used for the contact-dependent sinusoidal-growth assay.
- `PMID:19649312` is full-text cached and directly shows that deleting CNB1,
  the regulatory calcineurin subunit, abrogated micafungin tolerance. The same
  paper uses Cnb1 loss as a calcium-stress-sensitive control for calcineurin
  activation.

## Deep research

- `just deep-research CANAL CNB1 --provider perplexity` could not run because
  the local deep-research client only exposed `claude_code` in this workspace.
  I recorded the literature check here instead of creating a manual
  provider-named file.

## Review decisions

- Accept `GO:0005509`, `GO:0005955`, `GO:0008597`, and `GO:0097720` as core
  calcineurin B molecular and complex/signaling annotations.
- Accept `GO:0019902` phosphatase binding as the conserved interaction between
  the regulatory Cnb1 subunit and the distinct Cmp1/calcineurin A catalytic
  phosphatase; `GO:0030346` would describe an external partner binding
  calcineurin and would be self-referential for CNB1.
- Keep calcium stress, echinocandin/xenobiotic stress, and hyphal growth as
  non-core downstream phenotypes. The Brand et al. serum/surface hyphal result
  is real but narrow, and Blankenship and Heitman caution at the abstract level
  that calcineurin is not generally required for the yeast-hypha transition.
