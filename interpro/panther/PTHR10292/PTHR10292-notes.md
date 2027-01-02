# PTHR10292 notes

## 2026-12-05 tree receipt

The cached PANTHER 19.0 tree at `.cache/panther_trees/19.0/PTHR10292.json.gz`
was parsed on 2026-12-05. The JSON has a `leaves` map keyed by PTN leaf id and
an `under` map keyed by internal PTN node id.

The smallest all-subfamily clades for the three human-reviewed branches are:

- `PANTHER:PTN000816052`: 22 leaves, all `PTHR10292:SF11`, including human
  CLHC1 (`Q8NHS4`) at leaf `PANTHER:PTN002469806`.
- `PANTHER:PTN002568807`: 15 leaves, all `PTHR10292:SF6`, including human
  CLTCL1 (`P53675`) at leaf `PANTHER:PTN002469807`.
- `PANTHER:PTN002568816`: 21 leaves, all `PTHR10292:SF7`, including human CLTC
  (`Q00610`) at leaf `PANTHER:PTN002469808`.

The GO:0045334 IBD node `PANTHER:PTN000816063` spans 56 leaves: all 20
available SF1 leaves, all 15 SF6 leaves, and all 21 SF7 leaves. Because the SF6
branch sits below this node and is fully captured by `PANTHER:PTN002568807`,
the family review can propose an SF6-specific `ADD_IRD` there without also
blocking the SF1 and SF7 canonical heavy-chain branches.

No shared PANTHER cache was regenerated while making this receipt.
