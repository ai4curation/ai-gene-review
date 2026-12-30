# CCPG1 (Q9ULG6) — curation notes

Human CCPG1, "cell cycle progression protein 1" (synonyms CCP8, CPR8, KIAA1254),
HGNC:24227, chromosome 15. Reviewed for the ER-phagy project
([projects/ER_PHAGY.md](../../../projects/ER_PHAGY.md), issue 3957), where CCPG1
is one of the four defining ER-membrane reticulophagy receptors that had no local
review.

## Deep research provenance

No provider deep-research file exists for this gene and none could be generated in
this run: the environment has no Perplexity/OpenAI/Falcon credentials, so
`just deep-research human CCPG1 --provider …` cannot run. These notes are my own
literature work, written as notes (never as a `-deep-research-<provider>.md` file).
Everything below is anchored to a cached publication in `publications/` or to the
gene's own `CCPG1-uniprot.txt`.

Publications fetched for this review (all newly cached by `just fetch-pmid`):
PMID:29290589 (full text), PMID:36735498 (full text), PMID:40395301 (full text),
PMID:33692357 (full text), PMID:29916296, PMID:30263939, PMID:17000758 (abstract),
PMID:41361995 (abstract), PMID:35963197 (abstract), PMID:36925093 (abstract),
PMID:37702448 (abstract), PMID:36769070 (full text), PMID:9383053.

## What the gene is

A 757-residue single-pass **type II** ER membrane protein: cytosolic N-terminal
region 1–217, signal-anchor TM 218–238, and a large **ER-luminal** C-terminal
region 239–757 (`CCPG1-uniprot.txt`, `TOPO_DOM`/`TRANSMEM`; and
[source: PMID:29290589 "Organizationally, it has a cytosolic N-terminal region, a transmembrane domain that anchors it within the ER membrane, and an ER luminal C-terminal region"]).
It is vertebrate-specific
[source: PMID:29290589 "CCPG1 is a vertebrate-specific protein with no known physiological function."]
and PANTHER places it in PTHR28638 (CCPG1/PBIP1; `DR PANTHER; PTHR28638; CELL CYCLE
PROGRESSION PROTEIN 1`).

**The name is a historical artefact.** CCPG1 was cloned as a human cDNA that
restored cell-cycle progression / imposed a Far- phenotype in yeast
([PMID:9383053]), and that screen gave the gene its symbol. The founding ER-phagy
paper is explicit that the name does not describe a vertebrate function
[source: PMID:29290589 "CCPG1 was first identified as a human cDNA that blocked cell-cycle arrest in yeast (Edwards et al., 1997), but there is no evidence for a cell-cycle role in vertebrates."].
This matters for the review: two of the seven GOA rows are cell-cycle/proliferation
terms.

## Core function: non-canonical reticulophagy cargo receptor

Identified from a GABARAP affinity-purification MS screen (the dataset of
PMID:25126726) and characterised in
[source: PMID:29290589 "Here, we identify CCPG1 (cell-cycle progression gene 1) as a transmembrane, dual-affinity GABARAP/LC3- and FIP200-binding autophagy protein that partitions from the ER into the autophagy pathway."].
Three binding arms, each mapped by mutagenesis:

1. **LIR → ATG8 family.** A canonical LIR at residues ~6–21; direct binding shown
   with purified His-GABARAP and GST-CCPG1 NTD, abolished by LIR-docking-site
   mutation of GABARAP and by W14A/I17A in CCPG1
   [source: PMID:29290589 "These data show that CCPG1 interacts directly with ATG8 family proteins via a canonical LIR motif in the cytosolic N terminus of CCPG1."];
   [source: PMID:29290589 "Experimental confirmation of this LIR motif was obtained by mutation of key hydrophobic residues at positions 0 and 3 to alanine (mtLIR, W14A I17A), which inhibited binding to GABARAP and LC3B"].
2. **FIR1/FIR2 → FIP200 (RB1CC1), independent of the LIR.** This is the
   "non-canonical" part: most cargo receptors reach the autophagy machinery only
   through ATG8. FIR1 ≈ 20–27, FIR2 ≈ 99–112; both needed, FIR2 dominant; binds
   the FIP200 C-terminal Atg11-homology/Claw region (1279–1594)
   [source: PMID:29290589 "Finally, direct interaction between CCPG1 and FIP200 was demonstrated in a binding assay employing purified GST-CCPG1 NTD and purified, in vitro translated His-FIP200"];
   [source: PMID:29290589 "Indeed, mutation of four residues within each region to alanine ablated binding of CCPG1 with FIP200"];
   [source: PMID:29290589 "Furthermore, CCPG1 mtLIR retained interaction with FIP200, showing that CCPG1-FIP200 interaction is independent of CCPG1-ATG8 binding"].
   The endogenous complex is constitutive
   [source: PMID:29290589 "a constitutive co-immunoprecipitable complex of endogenous CCPG1 and FIP200 was detected strongly in the absence and presence of an autophagic stimulus of amino acid starvation"].
   Structurally resolved later: FIP200 Claw binds the FIR2 peptide, tuned by
   phosphorylation of Ser104 (PDB 7D0E covers CCPG1 101–113)
   [source: PMID:33692357 "the interactions of FIP200 Claw domain with autophagy receptors CCPG1 and Optineurin can be regulated by the phosphorylation in their respective FIP200-binding regions"].
   The same work found FIR2 itself binds all six mammalian ATG8s, preferring
   GABARAP
   [source: PMID:33692357 "CCPG1 FIR2 and p-CCPG1 FIR2 preferentially bound to GABARAP with relatively strong Kd values, ~27 and ~9 μM, respectively"].
   Note: UniProt's only curated phosphosite is Ser186 (two large-scale
   phosphoproteomics datasets, PMID:23186163 / PMID:24275569); Ser104 is not in the
   record.
3. **CIR1–CIR3 → ER-luminal cargo.** The luminal region carries conserved
   cargo-interacting regions that bind luminal clients directly; 6×IAPP needs CIR1
   and CIR3, the leprecan-family protein P3H4 needs CIR2
   [source: PMID:36735498 "The ER luminal region of CCPG1 contains several highly conserved regions that we refer to as cargo-interacting regions (CIRs); these interact directly with specific luminal cargos for ER-phagy."];
   [source: PMID:40395301 "CIR1 and CIR3 are required for lysosomal degradation of 6×IAPP, whereas CIR2 is required for lysosomal degradation of P3H4."].
   Cargo selectivity is receptor-specific, not generic to ER-phagy
   [source: PMID:40395301 "We observed that only CCPG1, but not other reticulophagy receptors, interacts with 6×IAPP and that the degradation of 6×IAPP is mainly dependent on CCPG1."].

So CCPG1 spans the ER membrane with cargo-binding on the luminal side and two
independent machinery-binding motifs on the cytosolic side. That is the shape of
`GO:0140506` endoplasmic reticulum-autophagosome adaptor activity, the term this
repository already uses for RETREG1 and (as a proposed replacement) for TEX264.

## Localisation and trafficking

Endogenous CCPG1 is ER-resident, with a second starvation-inducible punctate pool
[source: PMID:29290589 "Endogenous CCPG1 was localized under normal growth conditions to a perinuclear region, shown to be the ER"].
The puncta are autophagic structures at several stages
[source: PMID:29290589 "the large foci colocalized with markers of multiple different stages of the autophagy pathway, including GFP-DFCP1, FIP200, WIPI2, and LC3B"],
their formation needs both binding arms
[source: PMID:29290589 "Formation of CCPG1 foci was also observed to be dependent upon interaction with both mammalian ATG8s and FIP200, as shown by the failure of binding-deficient mutants to form puncta"],
and the protein reaches lysosomes
[source: PMID:29290589 "is also detectable in LAMP2-positive lysosomes (Figure S3F) upon stimulation of autophagy"].
CCPG1 is therefore both receptor and cargo.

## Regulation and physiology

Transcriptionally induced by the UPR, which is the link from ER stress to
reticulophagy
[source: PMID:29290589 "Indeed, CCPG1 mRNA (Figure 5A) and protein levels (Figure 5B) were induced by treatment with UPR inducers (DTT, tunicamycin, or thapsigargin)"].
Gain and loss of function both act on ER content, and both require the two motifs
[source: PMID:29290589 "While GFP-CCPG1 promoted reduction of peripheral ER content, GFP alone or autophagy-incompetent mtLIR or mtFIR1+2 mutants did not"];
[source: PMID:29290589 "Deletion of endogenous CCPG1 by CRISPR/Cas9 (Figure 5E) prevented the UPR inducer DTT from depleting peripheral ER"].
In vivo, hypomorphic mice accumulate insoluble ER-luminal protein in pancreatic
acinar cells, with UPR hyperactivation and later tissue injury
[source: PMID:29290589 "ER-synthesized enzymes and ER luminal chaperones accumulate in insoluble aggregates."];
[source: PMID:29290589 "found to be significantly upregulated in CCPG1-deficient pancreata by 6 weeks of age"];
[source: PMID:29916296 "In vivo, CCPG1 prevents the hyper-accumulation of insoluble protein within the ER lumen of pancreatic acinar cells and alleviates ER stress."].
CCPG1 is one of three receptors whose combined loss nearly abolishes ER-phagy
[source: PMID:31006538 "ER-phagy is profoundly blocked by deletion of TEX264 alone and almost completely by additional deletion of FAM134B and CCPG1."].

Disease-context work is consistent and all routed through reticulophagy: bladder
cancer growth and cisplatin resistance
[source: PMID:41361995 "overexpression of the wild-type CCPG1, but not a MAP1LC3/LC3-binding-deficient variant, rescued reticulophagy and promoted tumor growth"],
granulosa-cell ER stress via ATF4–MAP1LC3A–CCPG1 (PMID:36769070), acute
pancreatitis (PMID:35963197), arsenite toxicity (PMID:36925093), HCC prognosis
(PMID:37702448).

## The pre-ER-phagy literature

[PMID:17000758] (Kostenko et al., MCB 2006) characterised Ccpg1 as a scaffold that
restrains the RhoGEF Dbs/MCF2L
[source: PMID:17000758 "Ccpg1 binds to the Dbl homology/pleckstrin homology domain tandem motif of Dbs and inhibits its exchange activity toward RhoA, but not Cdc42."].
This is the entire basis of UniProt's `CC FUNCTION` for Q9ULG6, carried as
`ECO:0000250` (by similarity). Only the abstract is cached, so I did not assess the
localisation data behind UniProt's `CC SUBCELLULAR LOCATION: Cytoplasmic granule
membrane {ECO:0000250}`. The ER-phagy literature treats the Rho work as real but
unresolved in significance
[source: PMID:29290589 "CCPG1 also binds Rho GTPase exchange factors, but the physiological significance of this is as yet undetermined"],
so this review neither asserts nor contradicts it; it is not represented in GOA at
all.

## GOA rows and how they were handled (7 rows)

| Term | Evidence | Reference | Action |
|---|---|---|---|
| GO:0061709 reticulophagy | IMP | PMID:31006538 | ACCEPT |
| GO:0005515 protein binding (GABARAP) | IPI | PMID:25126726 | REMOVE (policy) |
| GO:0005515 protein binding (GABARAP) | IPI | PMID:31006538 | REMOVE (policy) |
| GO:0016020 membrane | IBA | GO_REF:0000033 | TOO_GENERAL |
| GO:0016020 membrane | IEA | GO_REF:0000107 | TOO_GENERAL |
| GO:0008284 pos. reg. of cell population proliferation | IMP | PMID:20957177 | MARK_AS_OVER_ANNOTATED |
| GO:0045787 positive regulation of cell cycle | IMP | PMID:20957177 | REMOVE |

**The two cell-cycle/proliferation rows are not equivalent, and that is why the
actions differ.** Both cite PMID:20957177, an siRNA screen of conserved
sense/antisense transcript pairs.

- The *proliferation* readout did include the sense transcript
  [source: PMID:20957177 "We observed that siRNA knockdown of CCPG1-AS or CCPG1-sense significantly reduced cell proliferation detected with the Cyquant assay (Figure-3A)."],
  and the bladder-cancer paper reproduces reduced proliferation on CCPG1 knockdown
  while showing it is mediated by LC3 binding, i.e. by reticulophagy
  [source: PMID:41361995 "Functional studies demonstrated that CCPG1 knockdown suppressed reticulophagy, leading to decreased cell proliferation and increased apoptosis."].
  Real phenotype, downstream of the one function → over-annotation, not a second
  function.
- The *cell-cycle* readout does not. The FACS experiment was set up on both
  transcripts
  [source: PMID:20957177 "To narrow down the source of the observed phenotype, HEK293T cells were transfected with siRNAs against both sense and antisense transcripts of CCPG1 and RAPGEF3 and alterations in cell cycle progression were evaluated by fluorescence activated cell sorting (FACS)."]
  but only the antisense result is reported
  [source: PMID:20957177 "We found that siRNA-mediated knockdown of CCPG1-AS prompted ∼20% increase in G1 phase and decreased cells in G2 by 25% (Figure-3C)."],
  and that siRNA *raises* CCPG1 mRNA
  [source: PMID:20957177 "Knockdown of the noncoding NATs CCPG1-AS and RAPGEF3-AS caused statistically significant up-regulation of the sense mRNA."].
  So the only cell-cycle data point the paper reports is "more CCPG1 → more G1",
  the opposite sign to `positive regulation of cell cycle`, and it comes from
  perturbing a different transcript. Removed, with a source defect filed to
  UniProt as a query.

## `NEW` rows and the comparator check

Added: `GO:0140506` (ER-autophagosome adaptor activity, IDA), `GO:0005789`
(ER membrane, IDA), `GO:0005776` (autophagosome, IDA).

`GO:0140506` passes the comparator test *positively*: QuickGO, taxon 9606,
retrieved 2026-12-03, returns 5 human rows, on RETREG1, RETREG2 (×2), RETREG3 and
BNIP3 — i.e. the FAM134/RETREG membrane receptors in exactly CCPG1's role carry the
term, and CCPG1's absence is a gap rather than a convention. CCPG1 does the work
the term names (it is the entity that binds ER membrane on one side and ATG8 on the
other, with mutagenesis on both contacts), so the participation test is satisfied
too. I did not also propose its ancestors `GO:0160247` or `GO:0030674`.

**Rejected after checking:** `GO:0034976` response to endoplasmic reticulum stress.
It looked obvious — CCPG1 is UPR-induced and its loss causes UPR hyperactivation —
but per-accession QuickGO queries (2026-12-03) return 0 rows for SEC62 (Q99442),
RETREG1 (Q9H6L5), RETREG2 (Q8NC44), TEX264 (Q9Y6I9), ATL3 (Q6DD88), RTN3 (O95197)
and CALCOCO1 (Q9P1Z2), with the same query shape returning 11 rows for the HSPA5
(P11021) positive control. A clean zero across every receptor, from a query proven
able to return hits, is a convention: the receptors are annotated to the process
they perform (reticulophagy), not to the stress that induces them. Being
transcriptionally induced is not doing work.

Also rejected: a regulatory term (`positive regulation of reticulophagy`) — CCPG1
*is* the receptor, so it is `involved_in` the process, not a regulator of it; and
`GO:0007029`/ER-organisation terms, which would double-count the same reticulophagy
step.

## Source defects filed

1. **UniProt `CC FUNCTION` (Q9ULG6) omits the reticulophagy receptor function**
   entirely, describing only the by-similarity Rho scaffold role.
   `MISSING_STATEMENT`, `ADD`.
2. **UniProt `CC SUBCELLULAR LOCATION` has no ER location**, giving only
   "Cytoplasmic granule membrane {ECO:0000250}" for a protein directly shown to be
   ER-resident. `MISSING_STATEMENT`, `ADD`. Framed as an addition, not a
   contradiction: Kostenko et al. is abstract-only in the cache, so I cannot judge
   the granule claim itself.
3. **The `GO:0045787` row** (above), as a query.

I did not file the `acts_upstream_of_or_within` qualifier on the reticulophagy IMP
as a defect. It is the conservative choice for a deletion phenotype and MGI made it
before the receptor mechanism was in the record; the case for `involved_in` rests on
other papers, not on that row's own evidence, so it is argued in the row's `reason`
instead.

## Not done in this run

- `just phylo human CCPG1` was not run: the PANTHER release is not fetched on this
  machine and the one IBA row is handled as `TOO_GENERAL`, which needs no tree
  evidence (only `REMOVE`/`MARK_AS_OVER_ANNOTATED` on an IBA do). If that row is
  ever revisited for removal, the tree extract must come first.
- No ER-phagy module (`modules/*.yaml`) — the other open deliverable on issue 3957,
  deliberately left for a separate PR so this one touches only the CCPG1 folder.
- RTN3, the last unreviewed seed receptor on issue 3957.

## Ontology gap worth raising

GO has `GO:0140506` for the membrane-to-autophagosome bridge but nothing for the
**luminal** half of a reticulophagy receptor's job — direct recognition of an
ER-luminal client by a receptor's luminal domain (CCPG1's CIRs; calnexin acting as
RETREG1's luminal co-receptor is the adjacent case). Raised as a
`suggested_questions` entry rather than a `proposed_new_terms` entry, because the
right shape (an MF under `GO:0160247`? a BP under `GO:0061709`?) is a question for
the GO editors, and because only two CCPG1 cargoes are characterised so far.
