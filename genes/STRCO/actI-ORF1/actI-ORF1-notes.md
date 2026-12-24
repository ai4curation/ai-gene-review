# actI-ORF1 / KSα (Q02059, SCO5087) — review notes

Part of the **BGC exemplar curation project** (`projects/BGC.md`). MIBiG BGC0000194
(*Streptomyces coelicolor* A3(2), actinorhodin type II PKS). GenBank CAC44200.1 →
UniProt **Q02059** (ACTI1_STRCO), gene *actI-ORF1* / SCO5087.

## Function

ActI-ORF1 is the **ketosynthase (KSα)** of the actinorhodin "minimal" type II
polyketide synthase. With ActI-ORF2 (the chain-length factor, KSβ/CLF) it forms the
heterodimeric **KS-CLF** that polymerizes the poly-β-keto chain of the aromatic
polyketide antibiotic actinorhodin.

- "In type II polyketide synthases (PKSs), chains are polymerized by the
  heterodimeric ketosynthase-chain length factor (KS-CLF)." [PMID:15286722]
- KSα carries the catalytic activity: "Although CLF regulates chain length, it does
  not have an active site; KS must catalyze both chain initiation and elongation."
  [PMID:15286722]
- PDB **1TQY** ("An antibiotic factory caught in action") — the 2.0-Å act KS-CLF
  heterodimer; polyketide elongated in a ~17-Å tunnel at the heterodimer interface.

## Annotation issues

The GOA is built from fatty-acid-synthase (KAS/FabB) domain signatures, which
mis-cast this **polyketide** synthase as a **fatty-acid** enzyme:

- GO:0004315 3-oxoacyl-ACP synthase activity (IEA) → MODIFY → **GO:0016218 polyketide
  synthase activity** (mechanistically a ketosynthase, but a PKS not a FAS).
- GO:0006633 fatty acid biosynthetic process (IEA) → MODIFY → **GO:1901112
  actinorhodin biosynthetic process** (the actual product).
- GO:0030497 fatty acid elongation (IEA) → REMOVE (wrong-specific FAS term; polyketide
  chain extension is captured by the actinorhodin BP).
- GO:0016746 acyltransferase activity (IEA) → ACCEPT (accurate broad parent).
- GO:0005829 cytosol (IBA) → ACCEPT.

Add: **GO:0034082 type II polyketide synthase complex** (CC) — the KS-CLF heterodimer.

## Predicted-complex evidence (BGC project)

Moriwaki et al. (bioRxiv 2025.10.26.684697) predict the KSα–KSβ/CLF heterodimer
(BGC0000194; CAC44200.1/CAC44201.1) at **ipTM 0.96**, matching PDB 1TQY.

## References
- PMID:15286722 — Keatinge-Clay et al. 2004, Nat Struct Mol Biol (act KS-CLF
  structure, PDB 1TQY; abstract-only in cache but the abstract states the key
  catalytic/non-catalytic facts). VERIFIED.

## Re-review, December 2026

The cached GOA was stale. Refetching added two IBA rows seeded at the PANTHER family
root PTN000918584: GO:0004315 and GO:0006633. Both carry the same claims as the IEA
rows already reviewed, so both take the same verdicts (MODIFY to GO:0016218 and
GO:1901112 respectively), with the tree extract cited.

`just phylo` confirms the propagation is from the family root at LUCA, seven steps
above this gene, and that the seeds are the fatty-acid condensing enzymes of
bacteria, mitochondria and plastids. The gene is inside the clade the seeds span,
which is expected at a root node and is not in dispute; what the term gets wrong is
the product, not the chemistry.

The catalytic triad is present and UniProt annotates all three positions as active
sites: C212, H352, H389, aligning to C164, H304, H341 of *E. coli* FabF. [PMID:10684659]
confirms by mutagenesis that catalysis sits on these residues of the KS subunit,
though in that paper's own construct numbering (C169, H309, H346), which is not
transferred here.

Added GO:0034082 (type II polyketide synthase complex) as a NEW row: PDB 1TQY
contains this protein as chains A/C/E/G with ActI-ORF2 as B/D/F/H, and the complex
was already asserted in `core_functions` without a row. QuickGO returns zero
annotations to GO:0034082 for any gene product; the same query shape returns 20261
for GO:1903966, so the absence is real and reflects an unused term rather than a
convention against annotating these subunits.

GO:0016746 keeps ACCEPT, but its reason no longer argues the term is too general:
GO:0016218 is not a descendant of it, so nothing asserted elsewhere in the review
entails it. Queried against QuickGO on 2026-12-24, the `is_a` ancestors of GO:0016218
are exactly [GO:0003674, GO:0003824, GO:0016218] — its only direct `is_a` parent is
GO:0003824 catalytic activity, confirmed through OLS — so GO:0016740, GO:0016746 and
GO:0016747 are all absent. Adding `part_of` to the query also returns GO:0008150,
GO:0008152, GO:0009058, GO:0009987, GO:0019748, GO:0030638, GO:0030639 and
GO:0044550, which are reached by a `part_of` link into polyketide biosynthesis and
are process terms rather than acyltransferase ancestors. An earlier draft of this
note reported that combined list as the term's ancestry, which was misleading.
