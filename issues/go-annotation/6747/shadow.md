# Shadow log: go-annotation 6747

The issue disputes `GO:0004674` protein serine/threonine kinase activity, propagated by IBA from
PTN000258657 to fission yeast SPAP27G11.07c (Bud32).

**Blinding:** PARTIAL. The thread was read as of 2027-01-02T15:06:30Z. It held the opening post
and a comment from a PAINT curator saying the work was done, then the close. It does not say what
was changed. The opening post includes an AI-written summary of the yeast Grx4 evidence, which
we read and checked against the papers where we could.

**Prior work:** our fly Tcs5 review covers the same IBA and keeps it as non-core. It was read.

## 2027-01-02: conclusion

We agree with the issue. The node is at a defensible depth, but it carries the wrong term.

1. **The kinase activity is real in vitro, and old.** Isolated Bud32 from budding yeast
   (PMID:9305753), human (PMID:11546806) and Sulfolobus (PMID:21527241) phosphorylates protein.
   The active-site lysine and both aspartates are present in 113 of the 121 tree leaves,
   including the fission yeast protein. So this is neither a lost activity nor a node placed too deep.
2. **In the complex Bud32 is an ATPase.** This is shown for archaeal KEOPS (PMID:23945934) and
   budding yeast KEOPS (PMID:36416748). Kae1 represses the kinase activity (PMID:19172740).
3. **PAINT has no term for the supported activity.** The family has four IBDs: the kinase term,
   the complex, nucleus and cytosol. We propose `GO:0016887` ATP hydrolysis activity at the same node.

## Evidence against this

Budding yeast Grx4 is described as a physiological substrate
[source: PMID:19021767 "showing that it is actually a physiological substrate of the kinase"].
This is one substrate reported by one group, and we read only the abstract. Mutant phenotypes do
not settle the question, because the catalytic aspartate is needed for both activities
[source: PMID:25735745 "affect kinase activity (16,48), t6A biosynthesis activity (6,9) and ATPase activity (9)"].
For this reason the gene review marks the row over-annotated and does not remove it.

## What the PAINT change will not fix

| Row on SPAP27G11.07c | Source | Proposal |
|---|---|---|
| `GO:0004674` IEA | InterPro2GO on IPR022495 (Bud32), and EC 2.7.11.1 | Map IPR022495 to `GO:0016887` |
| `GO:0106310` ISS and IEA | Kinase reaction on the UniProt record | Check whether Bud32 entries should keep EC 2.7.11.1 |
| `GO:0004672` IEA | Generic kinase active-site signature, IPR008266 | None; the signature is not specific to Bud32 |

IPR022495 was confirmed in the InterPro2GO file dated 2026-08-03.

## Counts

From QuickGO on 2027-01-02, in `analysis/family_annotations.tsv`: 117 tree leaves have the
`GO:0004674` IBA. Only budding yeast BUD32 and human TP53RK have direct evidence for it. Only
budding yeast BUD32 and *P. abyssi* Bud32 have direct evidence for `GO:0016887`, and the
*P. abyssi* protein is not in the PANTHER 19.0 tree. QuickGO still shows the disputed IBA.

## What remains

- Yeast BUD32 and human TP53RK have no gene review here. Their experimental rows were read
  but not reviewed.
- The fly Tcs5 review keeps its kinase rows as non-core, which is milder than the verdict here.
  It was not changed.
- The other three PAINT rows of PTHR12209 were not assessed.
- Most of the older kinase papers were available only as abstracts.
