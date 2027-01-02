# SAE2 (COM1 / YGL175C) curation notes

UniProt `P46946`, 345 aa, SGD `S000003143`. Reviewed for the
[Yeast DNA Repair & Chromatin Dynamics](../../../projects/YEAST_DNA_REPAIR_CHROMATIN.md)
project (issue #3963, "Homologous Recombination - Early Steps": MRE11, RAD50, XRS2, SAE2).

No provider deep-research file could be generated: no Perplexity/OpenAI/Falcon API key is
configured in this environment, so the research below is recorded here with verbatim
`[source: PMID:x "..."]` provenance rather than as a fabricated `-deep-research-<provider>.md`
file. The SGD curated gene description was fetched machine-side as
`SAE2-deep-research-sgd.md`.

## One-paragraph summary

Sae2 is the budding-yeast member of the Sae2/Ctp1/CtIP family and the activator that
licenses the Mre11 nuclease inside the Mre11-Rad50-Xrs2 (MRX) complex. Cdk1 phosphorylation
of Ser-267, plus Mec1/Tel1 phosphorylation of five (S/T)Q sites, converts Sae2 into the
form that switches MRX from a 3'->5' exonuclease into a 5'-strand-specific dsDNA
endonuclease. That incision removes covalently bound end blocks (Spo11 in meiosis, Ku,
hairpins, topoisomerase adducts) and creates the entry sites that Exo1 and Sgs1-Dna2 extend
into long 3' single-stranded tails for Rad51. The same activity turns the DNA damage
checkpoint off again, by clearing MRX from the break. Sae2 is a nuclear protein that is
held as inactive oligomers and released transiently by phosphorylation.

## The one substantive controversy: is Sae2 itself a nuclease?

This matters because it decides what to do with the `GO:0004520` DNA endonuclease activity
row and with UniProt's protein name.

**2007, the original claim.** Lengsfeld et al. reported that
[source: PMID:18042458 "recombinant Sae2 binds DNA and exhibits endonuclease activity on single-stranded DNA independently of Mre11/Rad50 complexes, but hairpin DNA structures are cleaved cooperatively in the presence of Mre11/Rad50 or Mre11/Rad50/Xrs2"], and that
[source: PMID:18042458 "Truncation and missense mutants of Sae2 inactivate this endonuclease activity in vitro and fail to complement Deltasae2 strains in vivo for meiosis and recombination involving hairpin intermediates"]. This is the source of UniProt's
`RecName: Full=DNA endonuclease SAE2` and `EC=3.1.-.-`, and of the Reactome-assigned
`GO:0004520` GOA row.

**2014 onwards, the activity is placed in Mre11.** Cannavo & Cejka reconstituted the
reaction from purified proteins and concluded that
[source: PMID:25231868 "Sae2 promotes dsDNA-specific endonuclease activity by the Mre11 subunit within the MRX complex"], with
[source: PMID:25231868 "Sae2 is the key regulator of this process"]. The decisive control is the
active-site mutant: in the Cejka lab's reconstituted ensemble,
[source: PMID:29321177 "MRX–Sae2 that harbors the Mre11 (H125L/D126V) nuclease-dead mutant (Bressan et al. 1998) lacks DNA cleavage activity"], and the same holds for the
protein-blocked substrates -
[source: PMID:29321177 "MRX variants that harbor either the Mre11 (H125L/D126V) nuclease-dead mutant or a mutation (K40A, K40E, or K40R) in the Rad50 Walker A motif lack the ability to endonucleolytically cleave the nucleosomal substrate"] - while
[source: PMID:29321177 "Neither Sae2 nor CtIP showed any nuclease activity alone"]. The 2019 paper describes the system
as an ensemble in which Sae2 licenses both Mre11 activities, with
[source: PMID:30819891 "Phosphorylated Sae2, along with stimulating the MRX endonuclease as shown previously, also overcomes this inhibition to promote the 3' -> 5' exonuclease of MRX"].

**InterPro has already acted on this.** The family-defining domain entry has been renamed
and its description states that
[source: file:interpro/interpro/IPR013882/IPR013882-metadata.yaml "Although proteins containing this domain were described as endonucleases, it is now known that they actually function as endonuclease activators that cooperates with the MRE11-RAD50-NBN (MRN) complex"].
`IPR013882` is now "DNA endonuclease activator Ctp1, C-terminal" and `PF08573` is
"DNA endonuclease activator SAE2/CtIP C-terminus".

**SGD has already acted on it too.** All four `GO:0170053` nuclease activator activity rows
on SAE2 come from SGD, and one of them re-reads the 2007 paper itself (`IMP`,
PMID:18042458). So the curators have moved the claim from catalysis to activation; the
remaining `GO:0004520` row is Reactome's, keyed to the same 2007 paper.

**What the Mre11 active-site control does and does not show** (added 2026-12-16, after PR
review). Every substrate in PMID:29321177 is duplex - Ku-occluded 70/100 bp ends, a
site-specific nucleosome, other internal protein blocks - whereas the 2007 claim was
cleavage of *single-stranded* DNA. So the nuclease-dead-Mre11 ensemble result settles which
subunit performs the endonucleolytic chemistry of the MRX-Sae2 resection reaction; it is not
a test of an intrinsic Sae2 ssDNA activity and cannot refute one. The companion
"Neither Sae2 nor CtIP showed any nuclease activity alone" control is also run on duplex
substrates (Fig. 1A, Supplemental Fig. S1E). The review's `reason` fields are worded
accordingly, and the unreplicated ssDNA measurement is left in `knowledge_gaps` rather than
treated as refuted.

**Verdict used in the review.** `GO:0004520` is `REMOVE`, with a `WRONG_TERM` source defect
filed against Reactome (corrected value `GO:0170053`) and an `OUTDATED_STATEMENT` defect
against UniProt's `DE`/EC fields. The removal is the wrong-subunit case - the term names an
activity performed by a different subunit of the same ensemble, as with the thiolase MF
removed from HADHA in `projects/ENZYME_SPECIFICITY.md` - rather than a promiscuity-tier call,
whose `REMOVE` criteria are keyed to a paralog's noise-level activity and do not fit here.
The honest residual uncertainty is recorded as a knowledge
gap: no nuclease-dead *Sae2* separation-of-function allele exists, because the only
candidate, G270D, is not separation-of-function -
[source: file:yeast/SAE2/SAE2-uniprot.txt "G->D: Abolishes DNA-binding and endonuclease activity."].

## Core activity and its regulation

* **Activator of the MRX endonuclease.** Four independent `IDA`/`IMP` rows, from three
  papers of two labs (PMID:25231868, PMID:29321177, PMID:30819891, PMID:18042458), support
  `GO:0170053`. This is the core molecular function.
* **DNA binding.** UniProt records `REGION 21..172 /note="DNA-binding"`, and the 2007 paper
  demonstrated direct binding (`GO:0003690`). G270D abolishes it.
* **Cdk1 control.** [source: PMID:20150422 "phosphorylation of Sae2 Ser-267 by cyclin-dependent kinase 1 (Cdk1) is required to initiate meiotic DSB resection by allowing Spo11 removal from DSB ends"]; the `GO:0000706` `IGI` row's partner is CDC28 (`SGD:S000000364`).
* **Mec1/Tel1 control.** [source: PMID:18670132 "phosphorylation of the three C-terminal phosphorylation sites is necessary for DSB end resection and that phosphorylation of the two N-terminal phosphorylation sites is required for the efficient initiation of DSB end resection"].
* **Oligomeric control.** [source: PMID:24344201 "Sae2 exists in the form of inactive oligomers that are transiently released into smaller active units by this series of phosphorylations"], and [source: PMID:24344201 "DNA damage also triggers removal of Sae2 through autophagy and proteasomal degradation"]. This is what the two `GO:0042802` identical
  protein binding rows are about: real, regulatory, but not the core activity.

## Short-range resection, then Exo1/Sgs1

[source: PMID:18806779 "First, the Mre11 complex and Sae2 remove a small oligonucleotide(s) from the DNA ends to form an early intermediate."] and
[source: PMID:18806779 "The early processing step that generates partly resected intermediates is dependent on Sae2."] The `GO:0000729` `IGI` partners in that paper are RAD51
(`SGD:S000000897`) and EXO1 (`SGD:S000005559`). Clerici et al. add end bridging:
[source: PMID:16162495 "Sae2 participates in DSB single strand annealing repair by ensuring both resection and intrachromosomal association of the broken ends"] (this paper carries no GOA
annotations anywhere - checked by reference query in QuickGO - so it is uncurated, not
declined).

## Checkpoint attenuation: proposed as a NEW row

[source: PMID:16374511 "cells lacking Sae2 fail to turn off both Mec1- and Tel1-dependent checkpoints activated by a single irreparable DSB, and delay Mre11 foci disassembly at DNA breaks, indicating that Sae2 may negatively regulate checkpoint signalling by modulating MRX association at damaged DNA"], and
[source: PMID:16374511 "high levels of Sae2 prevent checkpoint activation and impair MRX foci formation in response to unrepaired DSBs"]. Independently,
[source: PMID:26490958 "the deletion of RAD9 rescued the DNA damage sensitivity of cells with dysfunctional Slx4-Rtt107 and Sae2 pathways very well (Figures 5E and 6), strongly suggesting that the defects in dampening the DDC and resecting the DSBs cause cell lethality."]

Checks run before proposing `GO:2000002` negative regulation of DNA damage checkpoint:

* **Participation test.** Sae2 performs the work - it is the activator whose action clears
  MRX from the break, and over-expression suppresses checkpoint activation. It is not the
  substrate of the regulation.
* **Comparator check (by term id, so a positive is returnable).** QuickGO
  `goId=GO:2000002&goUsage=descendants&taxonId=559292` returns 10 rows: RAD53 and ASF1
  (`GO:2000002`), and PPH3, PSY2, PSY4 (`GO:1904290`). 382 annotations exist across all
  taxa. So yeast regulators of this kind do carry the term, and the absence on SAE2 is a
  gap, not a convention.
* **Decline check.** PMID:16374511 has zero GO annotations in any database, so it is an
  uncurated paper rather than one a curator read and declined to use.

## Localisation at the break: proposed as a NEW row

[source: PMID:18670132 "Sae2p was localized on meiotic chromosomes in the rad50S and mre11-H125R mutants, which accumulate DSB ends."] and
[source: PMID:18670132 "colocalization of Sae2p with Mre11p and recombinant formation were observed in the N-terminally mutated and the C-terminally mutated strains"]. UniProt records
[source: file:yeast/SAE2/SAE2-uniprot.txt "Accumulates in foci at the precise time when MRE11 foci disassemble and RAD52 foci assemble"]. `GO:0035861` site of double-strand break is carried
by 27 *S. cerevisiae* S288C gene products including MRE11, RAD52 and RAD9, so the comparator
check is positive and SAE2's absence is a gap.

QuickGO counts re-run by term id on 2026-12-16, after the PR review queried the all-taxa
figure (`/QuickGO/services/annotation/search?goId=GO:0035861&goUsage=exact`, reading
`numberOfHits`):

```
goUsage=exact                                   -> 65371
goUsage=exact, taxonId=559292                   -> 27      (S288C)
goUsage=exact, taxonId=4932                     -> 36
goUsage=exact, evidenceCode=ECO:0000501 (IEA)   -> 62889
goUsage=exact, evidenceCode=ECO:0000352 (manual)->  2482
goUsage=exact, evidenceCode=ECO:0000314 (IDA)   ->   282
no goId, taxonId=559292 (filter control)        -> 136331
```

The 65371 figure reproduces and is not an unfiltered total - the filter control returns a
different, larger number - but 96% of it is IEA, so the all-taxa count says little and the
yeast set named above is what licenses the row.

## Rows that look wrong

**`GO:0042138` meiotic DNA double-strand break formation (`IGI` with PCH2,
PMID:22745819).** The full text of that paper is cached. It uses sae2Δ as an assay
*background*, because it is one of the rad50S-like mutants in which unresected,
Spo11-bound DSBs accumulate and can be detected:
[source: PMID:22745819 "We took advantage of the sae2 mutant, one of the rad50S-like mutants in which meiotic DSBs accumulate with the Spo11 protein covalently bound to DSB ends."] The
conclusion drawn from the genetic interaction is about **Pch2**:
[source: PMID:22745819 "In the sae2 mutant background, the absence of Pch2 leads to a substantial reduction in DSB formation."] The paper does also report
[source: PMID:22745819 "DSB formation was reduced in the sae2 background in all six chromosomes examined (VII, II, III, IX, XI and VI)"], so the sae2Δ phenotype is real - but it is a
downstream consequence of failing to process Spo11-bound ends, not participation in making
the breaks. Spo11 makes the breaks; the same literature is explicit that
[source: PMID:20150422 "budding yeast sae2 Δ cells and rad50s separation-of-function mutants allow DSB formation but are totally defective in Spo11 removal from DSB ends"]. Reviewed as
`MARK_AS_OVER_ANNOTATED` with a `WRONG_TERM` source-defect query to SGD (the supportable
term for Sae2 in this paper is `GO:0000706`), not as `REMOVE`, because the phenotype itself
is not in doubt. Contrast MRE11, which *is* genuinely required for Spo11-dependent DSB
formation through its structural role.

**`GO:0030870` Mre11 complex (`part_of`, `IDA`, PMID:25231868).** GO defines this term as a
"Trimeric protein complex ... In Saccharomyces cerevisiae, the complex comprises Mre11p,
Rad50p, and Xrs2p" (QuickGO). Sae2 is not a fourth subunit: the literature calls the working
unit an ensemble, not a complex ("the Mre11-Rad50-Xrs2 and Sae2 nuclease ensemble",
PMID:30819891 title), the proteins are purified separately, and what PMID:25231868 shows is
that the reaction
[source: PMID:25231868 "requires the ATPase activity of Rad50 and physical interactions between MRX and Sae2"] - an interaction requirement, which the two `GO:0005515` `IPI` rows (MRE11
`P32829`, XRS2 `P33301`) already record. Reviewed as `MARK_AS_OVER_ANNOTATED` with a
`WRONG_TERM` source-defect query to SGD.

## Policy notes for individual rows

* **Cytoplasm (`GO:0005737`, `HDA` + `IEA`).** `projects/CYTOPLASM.md`: never `ACCEPT` in a
  eukaryote. The review asserts no location that GO places under cytoplasm (nucleus,
  nucleoplasm and site of double-strand break are not), so these are not `TOO_GENERAL`
  either; and a GFP-localisation screen category plus a Swiss-Prot subcellular-location
  mapping do not resolve cytosol. Both rows are `KEEP_AS_NON_CORE`. The cytoplasmic pool is
  probably the inactive oligomer/degradation pool of PMID:24344201.
* **`GO:0006308` DNA catabolic process (two rows, PMID:18042458).** `GO:0000729` is *not* a
  descendant of `GO:0006308` (checked in QuickGO: 16 ancestors, `GO:0006308` absent), so
  this is a lateral correction rather than a refinement: `MODIFY` to `GO:0000729`, the term
  the same claim carries on three other rows.
* **`GO:0006281` DNA repair (`IEA`, InterPro `IPR013882`).** Correct but general, and the
  signature is family-specific rather than generic - it is the C-terminal domain that
  defines the Sae2/Ctp1/CtIP resection activators - so the row's own evidence reaches
  `GO:0000729`. `MODIFY`, as a refinement request to InterPro2GO.
* **`GO:0010791` DSB processing involved in repair via SDSA (`IMP`, PMID:23254329).** A
  precomposed "X involved in Y" term. X = `GO:0000729`; Y (SDSA) is the assay context - that
  paper measures sister-chromatid recombination in the TINV system - whereas Sae2's step is
  the common short-range resection upstream of every homology-directed sub-pathway
  ([source: PMID:23254329 "It is initiated by the endonucleolytic attack of the DNA end by the combined action of Sae2 and the Mre11-Rad50-Xrs2 (MRX) complex in budding yeast"]).
  `MODIFY` to X with `context_dropped: true`.
* **`GO:0000723` telomere maintenance and `GO:0031860` telomeric 3' overhang formation
  (both `IMP`, PMID:19595717).** Kept as a deliberate pair rather than collapsed. The paper
  supports both separately: overhang processing
  ([source: PMID:19595717 "Sae2 and the Sgs1 RecQ helicase control two distinct but partially complementary pathways for nucleolytic processing of S. cerevisiae telomeres"]) and
  length maintenance, the latter only in the double mutant
  ([source: PMID:19595717 "both length maintenance and G strand overhang generation at native telomeres are affected in sae2Delta sgs1Delta cells"]). Both `KEEP_AS_NON_CORE`: real, but
  a redundant side-pathway rather than Sae2's core role.
* **`GO:0005515` protein binding, two `IPI` rows.** Removed under the project's
  protein-binding policy; the partners (MRE11, XRS2) are recorded in the notes and the
  reason text, and the informative version of the claim is `GO:0170053`.
* **`GO:0005654` nucleoplasm (`TAS`, Reactome `R-SCE-981784`).** The event
  ("Removal of SPO11 and Resection of 5' Ends of DNA (yeast)") is a genuine yeast event and
  the compartment is plausible, but it is a pathway-model assertion with no sub-nuclear
  experiment behind it; `KEEP_AS_NON_CORE`, with the informative location added as the
  `GO:0035861` NEW row.

## Curated UniProt roles deliberately not proposed as NEW rows

Added 2026-12-16 after the PR review noted these were neither annotated nor declined. The
curated `CC FUNCTION` block carries three further roles with `ECO:0000269` PubMed evidence
that this review does **not** turn into `NEW` process rows:

* [source: file:yeast/SAE2/SAE2-uniprot.txt "With TEL1, promotes microhomology-mediated end joining (MMEJ) but inhibits non-homologous end joining (NHEJ), likely by regulating MRE11-dependent ssDNA accumulation at DNA break"]. UniProt's own hedge names the mechanism:
  the work Sae2 performs is licensing MRE11 resection, and the MMEJ/NHEJ split is what that
  resection does to the downstream choice of pathway. Under the participation test in
  `CLAUDE.md`, the entity performing MMEJ is the annealing and fill-in machinery
  (Pol4/Rad1-Rad10/Lig4), not Sae2; `GO:0000729` already states Sae2's step. A
  pathway-balance term would also need the sign to be evidence-backed in both directions on
  Sae2 alone, which the `with TEL1` framing does not give.
* [source: file:yeast/SAE2/SAE2-uniprot.txt "impairs the formation of palindromic structures in the genome"]. This is the hairpin-opening activity of the MRX-Sae2 ensemble read out as a
  genome-stability phenotype. It is the same `GO:0000729` step applied to a hairpin end, and
  the genome-level outcome is a consequence, not separate Sae2 work.
* [source: file:yeast/SAE2/SAE2-uniprot.txt "Involved in homing efficiency of VMA1 intein VDE and in repair of transposon excision sites"]. Both are assays in which a defined break is made by
  another enzyme (VDE endonuclease, transposase) and then resected; `sae2` mutants fail at
  the resection step. Necessity for the assay outcome, again supplied by `GO:0000729`.

None of the three is doubted; they are all consequences of the one resection step the review
does annotate, which is why no additional term is proposed. Recorded here so the decision is
explicit rather than silent.

## Open questions

1. Does Sae2 retain any catalytic contribution in vivo? A separation-of-function allele that
   kills a putative Sae2 active site without touching DNA binding or MRX activation has
   never been built, because G270D does both.
2. GO has `GO:0106300` protein-DNA covalent cross-linking repair, but in yeast it is carried
   only by WSS1 (and by YMR114C electronically) - not by MRE11, RAD50 or TDP1 (QuickGO by
   term id, 3 yeast rows). Spo11 and Top1 adduct removal by MRX-Sae2 is squarely
   protein-DNA cross-link repair, so either the term's intended scope is narrower than its
   name (proteolytic DPC repair only) or the nucleolytic route is systematically unannotated.
   Worth asking GO rather than annotating unilaterally.
3. Reactome `R-SCE-981784` models Sae2 as a catalytic entity. If Reactome repoints the
   catalysis to Mre11, the derived `GO:0004520` row disappears; that is the upstream fix
   requested.

## 2026-12-24: correction from the re-review of this review's REMOVE rows

The knowledge gap recorded above rested on the statement that no nuclease-dead *Sae2*
separation-of-function allele exists, the only candidate being G270D, which also abolishes DNA
binding. That is no longer true as written. Arora et al., from the same laboratory as the 2007
ssDNA-cleavage paper, report exactly that experiment
[source: PMID:28970327 "Here we identify and characterize separation-of-function mutants that lack intrinsic nuclease activity or the ability to promote Mre11 endonucleolytic activity."], state the
premise this review had treated as unreplicated
[source: PMID:28970327 "Sae2 has intrinsic endonuclease activity, but the role of this activity has not been assessed independently from its functions in promoting Mre11 nuclease activity."], and assign
the intrinsic activity a role
[source: PMID:28970327 "In contrast, Sae2 nuclease activity is essential for DNA repair when the Mre11 nuclease is compromised."].

This does not disturb where the chemistry of the MRX-Sae2 resection reaction lives. Cannavo and
Cejka attribute the incision to the Mre11 subunit, the Mre11 active-site mutant ensemble cuts
nothing, InterPro renamed the family domain to "DNA endonuclease activator", and SGD annotates the
2007 paper itself to `GO:0170053`. What it disturbs is the further claim that Sae2 has no activity
of its own on any substrate, which the duplex-substrate controls do not test.

Changes made in the review as a result:

- `GO:0004520` (EXP, `PMID:18042458`): `REMOVE` to `UNDECIDED`. Both papers are abstract-only here,
  the 2017 work has not been reproduced outside that laboratory, and Cannavo et al. found no
  activity for Sae2 alone in their own assays, so the question needs a curator with both full texts.
- Reactome `R-SCE-981784` defect: `REPOINT`/`PROBABLE` to `CHECK`/`SUSPECTED`.
- UniProt `OUTDATED_STATEMENT` defect: confidence `PROBABLE` to `SUSPECTED`.
- `knowledge_gaps[0]` rewritten around what is actually open: whether the intrinsic activity
  matters in vivo when Mre11 is intact, which the 2017 alleles bear on but do not settle.
- The two bare protein-binding rows for Mre11 and Xrs2 (`PMID:25231868`) moved from `REMOVE` to
  `MODIFY` with `GO:0170053`, since the paper that reports the contact is the one that shows what
  Sae2 does to the complex it binds.
