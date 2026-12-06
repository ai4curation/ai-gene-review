# COX17 curation notes

## 2026-10-01 current-GOA and IBA re-review

Reviewed *Saccharomyces cerevisiae* **COX17/YLL009C** after a current GOA/UniProt
refresh. Cox17 is the core mitochondrial intermembrane-space copper chaperone that
donates copper to both Sco1 and Cox11 for cytochrome c oxidase assembly. The
refreshed GOA did not seed new review rows; it de-duplicated two exact duplicate
GOA source lines and backfilled exact PAINT, InterPro and UniProt-SubCell
supporting entities on the existing automated rows.

### IBA / PAINT review

All three IBA rows point to a single node in `PTHR16719-paint.tsv`:

- `PANTHER:PTN000423136 -> GO:0005758 mitochondrial intermembrane space`, seeded
  by yeast, mouse and human COX17.
- `PANTHER:PTN000423136 -> GO:0033617 mitochondrial respiratory chain complex IV
  assembly`, seeded by yeast, mouse and human COX17.
- `PANTHER:PTN000423136 -> GO:0016531 copper chaperone activity`, seeded by yeast,
  pig and human COX17.

All three transfers are sound. COX17 itself in the `WITH/FROM` is target evidence
that PAINT used to place the ancestral IBD, not a circular propagation. The node is
the narrow COX17 copper-chaperone family, and the target has direct experimental
evidence for the transferred molecular function, process and IMS localization.

### Literature checked

Cached publications were sufficient for the existing rows:

- PMID:15199057: direct in vitro copper transfer from Cox17 to both Sco1 and
  Cox11; source of the copper chaperone activity and copper transport rows.
- PMID:15465825 and PMID:9585572: independent biochemical support for Cu(I)
  binding and cuprous-thiolate cluster formation.
- PMIDs 8662933 and 9407107: original COX17 characterization, cytochrome oxidase
  assembly phenotype, and dual cytosol/IMS localization.
- PMID:22984289: Bax-release IMS proteomics supporting IMS localization.
- PMID:8078902: verified as a COX10/heme A:farnesyltransferase paper that does
  not support the MGI COX17 rows.

A 2024-2026 search found newer papers that mention COX17 in human disease or
other copper-pathway contexts, plus a 2025 characterization of Trypanosoma Cox17,
but no newer yeast COX17 primary study that changes these calls.

Followed up on PR #3733 by changing the PMID:8078902-backed `GO:0005739
mitochondrion` row from `KEEP_AS_NON_CORE` to `REMOVE`: the term is true for
Cox17, but the row's COX10 reference makes the evidence chain invalid, and
GO:0005739 is independently retained through the two HDA rows.

That change was then reverted, also on PR #3733, and the row is back at
`KEEP_AS_NON_CORE`. An unsound citation is not grounds for retracting a true
claim: `REMOVE` is never the way to drop a true-but-broad term or to
deduplicate rows sharing one, and `projects/ORGANELLES.md` keeps a
direct-evidence root-organelle row unless the organelle claim itself fails.
Cox17's mitochondrial localization is not in doubt, and the two HDA
`GO:0005739` rows are `KEEP_AS_NON_CORE`, so all three rows on the root term
now carry the same action. The real finding — that `PMID:8078902` is the COX10
heme A:farnesyltransferase cloning paper, not a COX17 study — is recorded
instead as a `WRONG_REFERENCE` `review.source_defects` entry (resource `MGI`,
slot `DB:Reference`, `requested_change: CHECK`, `confidence: PROBABLE`) on both
rows that cite it, so `just export-source-defects` emits it in the MGI report.
Confidence stops at `PROBABLE` because `PMID:8078902` is abstract-only in our
cache, and the intended paper was not identified. The `GO:0018343` protein
farnesylation row keeps its `REMOVE`, which stands on term-level grounds:
heme A:farnesyltransferase farnesylates heme, not protein, so no gene in the
cited paper performs the annotated activity.
