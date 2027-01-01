# CUL2 review notes

UniProt Q13617, 745 aa. 131 GOA rows, of which 58 are bare protein binding.
Reviewed as part of the RGD pathway-ontology campaign, completing the
`hif_oxygen_sensing` module's gene coverage alongside HIF1AN, EGLN2, OS9 and
SAT2. All 20 cited publications are cached; no provider deep research
(perplexity unconfigured). `just phylo human CUL2` was run (PANTHER 19.0,
PTHR11932 CULLIN) to adjudicate two IBA rows.

## What the gene is

A scaffold, and almost nothing else. CUL2's N-terminal repeats bind the Elongin
B/Elongin C adaptor and its C-terminal domain binds RBX1, which recruits the
ubiquitin-charged E2. The crystal structure settles the architecture
[source: PMID:28591624 "Here we present the crystal structure of a pentameric CRL2VHL complex, composed of Cul2, Rbx1, Elongin B, Elongin C, and pVHL."],
and the adaptor's role is explicit
[source: PMID:22649776 "The Elongin BC complex acts as an adaptor connecting Cul and SOCS box proteins."].
The catalysis is not CUL2's
[source: PMID:28591624 "Cullin RING E3 ubiquitin ligases (CRLs) function in the ubiquitin proteasome system to catalyze the transfer of ubiquitin from E2 conjugating enzymes to specific substrate proteins."]
— the chemistry happens at the RING subunit. CUL2 contributes no catalytic
residue and selects no substrate; the specificity is the receptor's
[source: PMID:37844242 "The exposed C-terminal residues of proteins can act as C-degrons that are recognized by distinct substrate receptors (SRs) as part of dedicated cullin-RING E3 ubiquitin ligase (CRL) complexes."].

That single fact drives most of the review. `GO:0160072` ubiquitin ligase complex
scaffold activity is the core molecular function; the two Reactome
`GO:0004842` ubiquitin-protein transferase rows are `MODIFY`ed to it as a lateral
correction (the complex-activity-transfer pattern, a catalytic activity assigned
to a structural subunit); and every process or phenotype term whose specificity
really belongs to a substrate receptor is kept as non-core rather than accepted.

Receptor identity is also what distinguishes CUL2 from CUL5 — the receptors
[source: PMID:22649776 "divided into two groups, Cul2- and Cul5-type proteins."]
— which is why `GO:0031462` Cul2-RING complex is a discriminating claim and
`GO:0031461` cullin-RING superfamily is `TOO_GENERAL`.

## The two SCF rows: removed on the tree

GOA carries `GO:0019005` SCF ubiquitin ligase complex (IBA) and `GO:0031146`
SCF-dependent proteasomal ubiquitin-dependent protein catabolic process (IBA).
Both are wrong for CUL2, and the case is unusually clean.

By definition: GO defines `GO:0019005` as a complex "in which a cullin from the
Cul1 subfamily and a RING domain protein form the catalytic core; substrate
specificity is conferred by a Skp1 adaptor and an F-box protein". CUL2 is a
different subfamily with a different adaptor. QuickGO confirms `GO:0031462` is a
*sibling* of the SCF term under cullin-RING ligase complex, not a descendant, so
this is not a general-versus-specific relation and `TOO_GENERAL` would be wrong.

By the tree, which is why these are `REMOVE` and not merely over-annotated:
`CUL2-phylo.yaml` reports that PAINT node PTN000231993 is "a duplication node
after Unikonts before Opisthokonts", i.e. above the duplications that produced
the cullin paralogues, with CUL2 17 steps below it. All six seeds "sit in one
branch below the node", whose common ancestor PTN002484894 excludes CUL2, and
"[b]y the tree the seeds are 6 paralogs of CUL2". Nothing in the extract runs the
other way: CUL2 is not a seed, is not inside the seed clade, shares no branch
below the node with a seed, and the nearest seed (PomBase:SPAC17G6.12) joins it
only at the PAINT node itself at 33% identity. A `propagation_review` records
this as `PROPAGATION_BAD` with `WRONG_ORTHOLOG_OR_PARALOG` and
`COMPARTMENT_OR_COMPLEX_MISMATCH`. The upstream fix is to move or prune the IBD
at that node, which is a family review's business; raised as a suggested question.

## The 1996 family rows: an accusation considered and dropped

`GO:0000082` G1/S transition and `GO:0097193` intrinsic apoptotic signaling are
TAS rows from the paper that named the cullins. The phenotype in it is not
CUL2's and not even human
[source: PMID:8681378 "The gene cul-1 (formerly lin-19) is a negative regulator of the cell cycle in C. elegans. Null mutations cause hyperplasia of all tissues. cul-1 is required for developmentally programmed transitions from the G1 phase of the cell cycle to the GO phase or the apoptotic pathway."],
and its contribution for human genes is taxonomic
[source: PMID:8681378 "cul-1 represents a conserved family of genes, designated cullins, with at least five members in nematodes, six in humans, and three in budding yeast."].

That looks like a wrong-gene defect, and I was ready to file one. The
reference-level check the project's rules require settles it the other way. A
QuickGO query by reference returns 16 annotations: PINC made these same rows on
**CUL1, CUL2, CUL3, CUL4A and CUL5, all on 2003-09-04**, and WormBase separately
annotated *cul-1* itself from the same paper with its own IMP rows
(`GO:0008285`, `GO:0045930`, `GO:0043066` and others). Same row, same day, across
the family, with the worm gene correctly handled elsewhere: that is a deliberate
family-level curation practice, not a mis-keyed gene, exactly the pattern the
2026-11-16 maintainer ruling says is "a deliberate practice, not a slip". So no
`source_defect`; both rows are `MARK_AS_OVER_ANNOTATED` with the reasoning
recorded, and the reference is marked `MISCITED` with the pattern noted.

## Localisation

- `GO:0005829` cytosol (17 Reactome rows) is `ACCEPT`ed as a core location: the
  C-end degron and ribosome-associated routes are cytosolic.
- `GO:0005634` nucleus (IBA, keyword, ISS) and `GO:0005654` nucleoplasm (HPA
  imaging, Reactome) are accepted; several CRL2 substrates are nuclear, including
  hydroxylated HIF-alpha and the replisome substrate of CRL2-LRR1.
- `GO:0031981` nuclear lumen (ARBA) is `TOO_GENERAL` against nucleoplasm.
- `GO:0005737` cytoplasm (IBA, `is_active_in`) is kept as non-core, **not**
  `TOO_GENERAL`: the CYTOPLASM policy's own counterexample applies, since the
  cytosol rows are `located_in` and so do not entail an `is_active_in` row, and a
  PAINT propagation is never `MODIFY`.
- `GO:0005730` nucleolus (Compara transfer) is kept as non-core; no reviewed CRL2
  complex is nucleolar, but the ortholog's evidence was not examined.

## Substrate-receptor contexts, all non-core

`GO:1990116` ribosome-associated catabolism and `GO:0072344` rescue of stalled
ribosomes rest on real biology
[source: PMID:33909987 "Incompletely synthesized nascent chains obstructing large ribosomal subunits are targeted for degradation by ribosome-associated quality control (RQC)."]
"Convergence of mammalian RQC and C-end rule proteolytic pathways via alanine tailing." (PMID:33909987),
but they are an application of the accepted C-end degron function rather than a
separate role. Likewise `GO:2000104` (CRL2-LRR1 at replication termination),
`GO:0000122` (an indirect consequence of degrading HIF-alpha), and `GO:0160276`
negative regulation of beige fat cell differentiation — a curator-made ISS row,
kept rather than dismissed, but a term far too narrow to sit on a scaffold shared
by dozens of complexes.

`GO:0140627` C-end degron pathway (8 rows) and `GO:0043161` proteasome-mediated
catabolism are the right level for the scaffold and are core; `GO:0006511` is
`TOO_GENERAL` against them.

## Knowledge gap

One, and it is genuinely open: what governs which receptor occupies a CRL2
complex at a given time. They compete for one adaptor-bound site, their
substrates span oxygen sensing, C-degron proteolysis, ribosome quality control
and replisome disassembly, so exchange must be regulated — and the mechanism is
unknown. Paired with an occupancy-measurement experiment.
