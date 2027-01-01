# Shadow log — go-annotation 6737

PAINT issue: GO:0005759 mitochondrial matrix IBA from PTN000471721 on fission yeast ofd2.

**Blinding:** BLIND. The thread was read with `--as-of 2026-12-16T19:58:00Z` and had no
comments at that time, only the opening post and three label/assign events.

**Worker:** claude-opus-5, 2026-12-16.

---

## 2026-12-16 — what the issue says

A PomBase curator reports that two annotations reach *S. pombe* ofd2 (SPAP8A3.02c) from
PANTHER node PTN000471721:

- `GO:0005759` mitochondrial matrix, IBA, with Q9BT30 (human ALKBH7) and MGI:1913650
  (mouse Alkbh7);
- `GO:0006631` fatty acid metabolic process, IBA, with MGI:1913650.

They note that ofd2 is a histone H2A dioxygenase and is not detected in mitochondria, and
ask whether this is a family or a propagation problem.

## The rows are not in any released PAINT snapshot or in GOA

Checked first, because it changes what can be asserted:

- `genes/SCHPO/SPAP8A3.02c/SPAP8A3.02c-goa.tsv`, fetched today, has 17 rows for Q9UT12 and
  neither term among them.
- QuickGO (`annotation/search?geneProductId=UniProtKB:Q9UT12`) returns 20 rows, same
  result; the GO API for `PomBase:SPAP8A3.02c` likewise.
- The family's PAINT slice for the pinned snapshot (2026-08-28, PANTHER 19.0) carries
  exactly three IBDs at PTN000471721 — `GO:0000785`, `GO:0005634`, `GO:0016706` — and
  neither complained-of term.
- 2026-08-28 is the newest PAINT snapshot PANTHER publishes. The `paint/20.0/2026-12-14`
  and `2026-12-15` folders contain only `PAINT_TreeGrafter_Annotations_TOTAL.txt.gz` and a
  README stating the file is "an interim PAINT annotation file for the PANTHER20.0
  TreeGrafter service" generated "via forwarding data from previous 19.0 annotation files";
  there is no `IBD.gaf` there (404).

So the rows the curator sees are almost certainly staged in the PAINT curation database
rather than released, which is consistent with a recent IBD seeded from the mammalian
ALKBH7 experiments. This is worth saying back to the reporter, because it also means the
fix can be made before anything propagates. It is recorded as the first proposed action
(`FLAG_FOR_CHECK`), not as a doubt about the report.

The practical consequence here is that `node_assessments` in the family review can only
cover the three IBD rows that exist — validation checks each assessed (node, term) pair
against the cached PAINT slice, which is the guard working as designed — so the two
reported terms are assessed as `term_assessments` instead.

## Diagnosis: propagation, and in both directions

PTN000471721 is the **Eukaryota** speciation node of PTHR21052, with 61 leaves in 55
species. Its two branches are Opisthokonts (40 leaves) and Bikonts (21).

The critical structural fact is that **ofd2 sits inside the Opisthokonta branch with human
and mouse**: its lineage runs Eukaryota → Opisthokonts → Fungi (7 leaves) → Dikarya →
*Schizosaccharomyces* → leaf, five steps below the node. Moving an IBD down one step to
Opisthokonts therefore would not help; only a node below Fungi, or below
Metazoa-Choanoflagellida on the other side, separates the two.

The same node already asserts the *opposite* compartment in the *opposite* direction.
`GO:0000785` chromatin and `GO:0005634` nucleus sit at PTN000471721 seeded by ofd2 itself
(and, for nucleus, the trypanosome Q383D9), and propagate onto human ALKBH7, which is
experimentally in the mitochondrial matrix. This repository had already removed both of
those rows from `genes/human/ALKBH7/ALKBH7-ai-review.yaml` for exactly the reason the
curator now gives in reverse. A node that asserts chromatin, nucleus *and* mitochondrial
matrix for all 61 eukaryotic descendants is internally incoherent; the error is the depth
of the component assertions, not any one of them.

What the family genuinely shares is the catalysis. `GO:0016706` is seeded by ofd2 and
human ALKBH7, both with direct experimental support, and the Fe2OG core is retained
throughout. That row is sound and should stay at the Eukaryota node.

The primary literature reaches the same view of the relationship independently:
[source: PMID:21949882 "Ofd2, on the other hand, does not show strong similarity to any of the human AlkB homologs, and might represent a unique fungal evolutionary clade of AlkB homologs."] The PANTHER alignment agrees — 23% identity over 180 columns between ofd2 and
Q9BT30 — yet places both in subfamily SF0, whose name is ALKBH7's.

## Where the mitochondrial assertion should go, and why not Metazoa

The obvious remedy is to move `GO:0005759` down to Metazoa. We tested that and it does not
hold up. Human ALKBH7 carries a predicted 20-residue mitochondrial presequence with a
cleaved mature chain; ofd2 has none and a chain spanning the whole protein. If the
presequence were a metazoan innovation, Metazoa would be the right node. So all 62 leaves
of the family were scored for N-terminal charge composition
(`analysis/nterm_targeting.py`, `analysis/RESULTS.md`): presequence-like termini turn out
to be the norm across the opisthokonts (11/12 mammals, 16/21 other metazoa, 4/7 fungi) and
present in four bikonts, while the clear absences are the two *Schizosaccharomyces*
members (net charge −8 each, acidic residue at position 2–4), *Ustilago*, and every plant
and alga, which share a conserved acidic `ALREAFGDSS`-type N-terminus.

That is a composition measurement, not a targeting prediction, and it is reported as such.
But it argues against a Metazoa placement: a curator who moved the row there would be
asserting a loss in *Cryptococcus*, *Puccinia* and the trypanosomatids that nothing
supports. The defensible shape of the fix is to place the mitochondrial assertion no higher
than the mammalian evidence reaches and, if it is placed higher, to add an explicit loss on
the *Schizosaccharomyces* branch, where both the assay and the sequence agree it does not
hold.

## The fatty-acid row is weaker than the mitochondrial one

`GO:0006631` rests on a single IMP on mouse Alkbh7 from the knockout obesity study, whose
authors hedge the link themselves: [source: PMID:23572141 "Alkbh7, directly or indirectly, facilitates the utilization of short-chain fatty"]. A knockout metabolic phenotype
establishes that the gene product is *required* for normal fatty-acid use; it does not
establish that the product performs any step of fatty-acid metabolism, and ALKBH7's known
activity is demethylation of mitochondrial tRNA. This should not be propagated anywhere in
the family, and the source row itself is worth a curator's second look.

## Collateral finding: the same error in InterPro2GO

While reviewing ofd2's GOA we found `GO:0006974` DNA damage response arriving by
GO_REF:0000002 from **InterPro:IPR032870**, "Alpha-ketoglutarate-dependent dioxygenase alkB
homologue 7-like" — a family-level entry whose mapping carries ALKBH7's mammalian
damage-response biology to every member, the same mechanism as the PAINT problem in a
different resource. For ofd2 the cognate activity was sought and not found
[source: PMID:21949882 "We were not able to detect DNA repair activities for Ofd2, as previously observed"] and the deletion has no survival phenotype
[source: PMID:21949882 "This result was supported by survival analysis of the ofd2− mutant, suggesting that Ofd2 is not a functional AlkB homolog."]. The row is removed in the gene
review. The mapping should not be withdrawn: human ALKBH7 has its own IDA for that term.

## Work done

- `genes/SCHPO/SPAP8A3.02c/` — new gene review of ofd2, all 17 GOA rows adjudicated
  (12 ACCEPT, 2 TOO_GENERAL on the eukaryotic cytoplasm rows, 1 KEEP_AS_NON_CORE on
  cytosol, 1 REMOVE on the InterPro2GO DNA damage response row), plus notes and a
  PANTHER tree extract. Validates.
- `interpro/panther/PTHR21052/PTHR21052-review.yaml` — new family review: TOO_DEEP with
  MOVE_IBD for chromatin, NEEDS_PRUNING with ADD_IRD for nucleus, SOUND for the
  dioxygenase activity, and term assessments for the two reported terms.
- `issues/go-annotation/6737/analysis/` — the N-terminal survey, its JSON output and
  RESULTS.md.

## What remains

- The *S. japonicus* ortholog B6JV21 has no experimental data. Whether the histone H2A
  activity and chromatin association are shared with it decides between a MOVE_IBD to the
  *Schizosaccharomyces* node and one to the *S. pombe* leaf. Raised as a suggested
  question on the gene review rather than guessed.
- The N-terminal survey should be redone with a real targeting predictor; the charge
  heuristic can only say that *Schizosaccharomyces* and the plants are the outliers.
- The other 59 members of the family are not reviewed, and PTHR21052:SF1 is not assessed.
- PomBase's `GO:0071456` IEP row cites the Ofd1/Sre1 paper, whose cached abstract does not
  mention ofd2. The 2012 Ofd2 paper says ofd2 had been shown to be hypoxia-induced in an
  earlier low-oxygen expression study, which that paper plausibly is, so this is left as a
  question for someone with the full text and explicitly *not* recorded as a wrong
  reference.
