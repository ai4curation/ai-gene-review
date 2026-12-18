# CHDH notes

## 2026-12-07

- Deep research was attempted with `just deep-research-falcon human CHDH --fallback perplexity-lite`.
  The local wrapper first lacked `templates/gene_research_go_focused.md` in the sparse checkout; after
  `templates/` was added to the sparse set, both requested providers failed before reading CHDH biology
  because `deep-research-client` reported only `claude_code` as available.
- `CHDH-goa.tsv` fetched 15 rows and the review preserves one `existing_annotations` entry per fetched
  row. The two bare `GO:0005515` IPI rows are high-throughput IntAct contacts with NOTCH2NLA and KLK6 and
  are removed as uninformative generic binding annotations, not as wrong interactions.
- `interpro/panther/PTHR11552/PTHR11552-review.yaml` was already complete from the bacterial BetA /
  choline-to-glycine-betaine review. Human CHDH is the only reviewed human protein in the cached
  `PTHR11552-entries.csv`; both CHDH IBA rows descend from `PTN000167855`, the sound animal CHDH node, with
  no PAINT losses on the human lineage.
- CHDH's core reviewed role is FAD-dependent oxidation of choline to betaine aldehyde at the mitochondrial
  inner membrane. Park et al. 2014 also support a damage-induced mitochondrial outer-membrane pool that
  helps recruit SQSTM1/p62 and LC3 during mitophagy; those outer-membrane rows are kept as specific but
  non-core localization rows, and the SQSTM1/LC3 cargo-recognition role is proposed as non-core `NEW`
  mitophagy and mitochondrion-autophagosome-adaptor rows.
