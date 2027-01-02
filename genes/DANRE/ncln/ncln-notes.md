# ncln (zebrafish nicalin, Q6NZ07, ZFIN:ZDB-GENE-030131-8788) — review journal

## Why this gene was picked

`ncln` is the **only seed** behind one PAINT node assertion that propagates across the nicalin family
(PTHR31826): `PANTHER:PTN000782122` → `GO:0009966 regulation of signal transduction`, WITH/FROM
`PANTHER:PTN000782122|ZFIN:ZDB-GENE-030131-8788` only. The QuickGO IBA rows that descend from that
node reach 102 proteins in 74 species. So a doubtful assertion here is spread widely, and the review
had to settle both the gene's own rows and whether the node should carry the term.

## How the source files here were made

- `ncln-uniprot.txt`, `ncln-goa.tsv` and the `ncln-ai-review.yaml` stub (every GOA row, `action:
  PENDING`) were produced for me before the review started, by the repo's own fetch code
  (EBI dbfetch for UniProt, QuickGO for GOA). I did not edit the two fetched files.
- `publications/PMID_15257293.md` and `publications/PMID_28274275.md` were already cached. I cached
  the following with `pubs.py` (Europe PMC/PMC): PMID:32820719, PMID:36261522, PMID:36261528,
  PMID:38866426, PMID:20538592, PMID:17261586, PMID:19609303, PMID:24567339, PMID:34224731,
  PMID:38253686, PMID:41162385, PMID:41476177, PMID:36374934, PMID:16908989. Of these,
  PMID:36261522, PMID:20538592, PMID:17261586 and PMID:16908989 are **abstract-only**, so only their
  abstracts are quoted.
- No `-deep-research-*.md` file exists for this gene and none was written (that name is reserved for
  provider output).
- GO ids used in the review were checked live at
  `https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/<id>` (label + `isObsolete: false`);
  GO ancestry was read from the local `go-basic.obo`.
- Family context: the PTHR31826 metadata and member list were read from InterPro and are not
  committed; the node's recipient list came from QuickGO IBA rows for the node.

## Literature

### PMID:15257293 — Haffner et al. 2004, "Nicalin and its binding partner Nomo are novel Nodal signaling antagonists" (full text cached)

This is the founding paper and the source of six of the seventeen GOA rows. What it actually shows,
gene by gene, matters for every one of them.

Identification and biochemistry (human cells): nicalin is a nicastrin relative with a dead peptidase
domain — [source: PMID:15257293 "Similar to Nicastrin, Nicalin lacks the amino-acid conservation required for catalytically active aminopeptidases"] — found in a ~500–550 kDa complex distinct from γ-secretase,
whose major partner is pM5, renamed Nomo.

Localisation: the only ER statement in the paper is [source: PMID:15257293 "In iodixanol density gradients, endogenous Nicalin as well as Nomo cofractionized with endoplasmic reticulum (ER) membranes (data not shown)"] — human cell lines, result not shown, no zebrafish localisation experiment anywhere in the
paper. The fish `GO:0005789` IDA row (BHF-UCL, 2012) therefore rests on a cross-species inference; the
location itself is not in doubt (see the translocon papers below), so the row is kept and a `CHECK`
source defect records the evidence-code question.

Zebrafish gain of function: [source: PMID:15257293 "simultaneous injection of both RNAs led to cyclopic embryos (27% of cases, n =26)"], and only when both are injected —
[source: PMID:15257293 "ectopic expression of Nomo and Ncl1, but not of each factor alone, interferes with midline development, a known Nodal target"].

Zebrafish loss of function: **negative** — [source: PMID:15257293 "Blocking ncl1 activity by the injection of antisense oligonucleotides (ncl1-grip) into wild-type zebrafish oocytes did not trigger a specific phenotype (data not shown)"], with the authors' own explanation
[source: PMID:15257293 "The failure to get a phenotype in ncl1 knockdown embryos might result from an incomplete downregulation of ncl1 expression or the presence of an ncl1 -redundant factor."]. The
in vivo evidence that the complex antagonises Nodal comes from *nomo*, not from *ncl1*: nomo knockdown
enlarges the hatching gland and rescues ectopic Lefty.

Direct signalling assay: [source: PMID:15257293 "Addition of increasing amounts of Nicalin or Nomo expression plasmids to the transfection mix resulted in a dose-dependent inhibition of Nodal signaling, whereas expression of Nicastrin had no effect."] and the same for Activin. But the constructs are human:
[source: PMID:15257293 "For expression studies, full-length human Nicalin (acc. no. BG422523 ) and human Nomo (acc. no. AL832855 ) were subcloned into the pCDNA4/TO/myc-His vector (Invitrogen)."], used in the
reporter assay as [source: PMID:15257293 "varying amounts of pcDNA4/myc-Nicalin or pcDNA4/myc-Nomo"]. So the
one *direct assay* of signalling inhibition in this paper is of **human NCLN**, which is why the ZFIN
`GO:0009966` **IDA** row is flagged (`CHECK`, `WRONG_EVIDENCE_CODE`, PROBABLE): the zebrafish protein's
only assay in the paper is a co-overexpression phenotype, which is a perturbation (IGI with nomo, or
ISS from human), not a direct assay.

**No left/right asymmetry experiment exists in this paper.** The markers scored are `gsc`, `hgg1`,
`hlx1` (anterior axial mesendoderm), `znot` (anterior notochord) and `sox17` (endoderm); "left–right"
occurs once, in the Introduction, listing what Nodals do in general. The phenotype is explicitly
framed as [source: PMID:15257293 "a phenotype that can arise from a defect in mesendoderm patterning mediated by the Nodal signaling pathway"], and the model as [source: PMID:15257293 "we propose that the Nomo/Ncl1 complex is a new modulator of the Nodal pathway that acts dose-dependently to attenuate Nodal signaling and refine patterning of the mesendoderm"]. Hence `GO:0003140 determination of left/right
asymmetry in lateral mesoderm` (IMP, BHF-UCL 2023) is MARK_AS_OVER_ANNOTATED, with a
`CHECK` source defect. The same curation attached `part_of(GO:0003140)` as an
annotation extension to the `GO:1900108` rows and transferred both terms to human NCLN (Q969V3) by
ISS from this accession, so the correction travels.

Mechanistic hypothesis the authors themselves prefer: [source: PMID:15257293 "The ER localization of Nomo and Nicalin may suggest that this new inhibitory complex could act by yet another mechanism, possibly by modifying and/or trapping Nodal pathway components that route through the ER."] — i.e. the signalling
effect may be downstream of ER handling of membrane proteins, which is what the 2020–2024 structural
work established. Conservation: [source: PMID:15257293 "both proteins are highly conserved from C. elegans to mammals and in plants"]. Expression: [source: PMID:15257293 "ncl1 is strongly and ubiquitously expressed at early stages of somitogenesis"].

### PMID:28274275 — Gui et al. 2017, Hirschsprung WES (full text cached)

The ENS rows. `NCLN:Q166*` is a de novo nonsense mutation in one proband; the zebrafish work is the
functional follow-up. Loss of distal enteric neurons after `ncl1` knockdown
[source: PMID:28274275 "Kaede-expressing enteric neurons were absent in the distal intestine at 5 dpf"], with
the p53 control [source: PMID:28274275 "co-injection of p53 morpholino with dennd3a and b, ncl1, nup98, or tbata SBMOs resulted in the same phenotype"], a second non-overlapping morpholino
[source: PMID:28274275 "We verified the results by repeating the knockdown experiment with a second, non-overlapping translation-blocking morpholino (TBMO) against dennd3a and b, ncl1, nup98, or tbata and the HSCR-like phenotype was reproduced"], and genetically
[source: PMID:28274275 "CRISPR knockout of dennd3a and b, ncl1, nup98, and tbata all resulted in the loss of enteric neurons in 5-dpf larvae"]. The authors' caveat is for `ncl1` specifically:
[source: PMID:28274275 "Intriguingly, there was no significant reduction in ncl1 expression in the ncl1 SBMO-injected embryos"]. So the CRISPR row is the strong one and the two morpholino rows rest on the
phenotype; all three are KEEP_AS_NON_CORE — `ncln` encodes a translocon subunit, and missing enteric
neurons is a downstream consequence, which is also how `acts_upstream_of_or_within` reads.

Note the paper's own rationale for `NCLN` is a citation of the 2004 paper
[source: PMID:28274275 "Nicalin (NCLN) is a key component of a protein complex that antagonizes Nodal signaling"] — it adds no new signalling data.

### The multi-pass translocon papers — what nicalin actually does

[source: PMID:32820719 "Here we describe a ~ 360 kDa ribosome-associated complex comprising the core Sec61 channel and five accessory factors: TMCO1, CCDC47 and the Nicalin-TMEM147-NOMO complex"];
[source: PMID:32820719 "Affinity purification via a Flag tag on Nicalin recovered TMCO1, CCDC47 and NOMO in the ribosome-bound fraction"]; [source: PMID:32820719 "place the luminal Nicalin domain near translocated segments of the nascent chain"]; and loss of nicalin lowers a polytopic client
[source: PMID:32820719 "Similar reductions were observed in Nicalin (2.4-fold), TMCO1/Nicalin (2.8-fold) and TMCO1/CCDC47 (3.8-fold) single- and double-knockout cells"] (EAAT1). The subcomplex nomenclature:
[source: PMID:36261522 "This 'multipass translocon' is distinguished by three components that selectively bind the ribosome-Sec61 complex during multipass protein synthesis: the GET- and EMC-like (GEL), protein associated with translocon (PAT) and back of Sec61 (BOS) complexes"] with
[source: PMID:36261522 "cells lacking these components show reduced multipass protein stability"];
[source: PMID:36261528 "Human BOS complex, comprised of TMEM147, Nicalin, and NOMO"];
[source: PMID:38866426 "The BOS complex comprises TMEM147, nicalin (NCLN), and one of the three nearly identical paralogs of nodal modulator (NOMO) 1, NOMO2, or NOMO3, collectively referred to as NOMO"].
Honest about the gap: [source: PMID:38866426 "The function of the BOS complex is poorly understood"].
Earlier: [source: PMID:20538592 "Like Nicalin and NOMO, it localizes to the endoplasmic reticulum and is expressed during early zebrafish development"]; and nicalin as the assembly/stability determinant
[source: PMID:17261586 "we found that Nicalin and NOMO became unstable in the absence of the respective binding partner"].

### The worm homolog nra-2 (A5JYX8, WB:WBGene00011488) — a seed of the ER-membrane node

`nra-2` is the nicalin of *C. elegans* [source: PMID:19609303 "NRA-2 resembles vertebrate Nicalin"] and sits
with `nra-4` (the NOMO homolog) in an ER complex that sets receptor composition:
[source: PMID:19609303 "Cell-surface expression of different subunits of the 'levamisole-sensitive' nAChR (L-AChR) is differentially affected in the absence of NRA-2 or NRA-4, suggesting that they control nAChR subunit composition or allow only certain receptor assemblies to leave the ER"]. Crucially for
family-level reasoning, the activity is interchangeable across ~700 Myr:
[source: PMID:19609303 "Human Nicalin cDNA, fused to GFP, was expressed in muscle cells of nra-2(ok1731) mutants, which caused partial rescue of levamisole and nicotine resistance phenotypes"]. The second
worm paper is the same kind of defect in another polytopic channel class:
[source: PMID:24567339 "Cell biological assays in C. elegans neurons show that NRA-2 controls the distribution of MEC-10(d) between the endoplasmic reticulum and the cell surface"] and
[source: PMID:24567339 "We propose that nicalin/NRA-2 functions in a quality control mechanism to retain mutant channels in the endoplasmic reticulum"]. Its GOA rows are `GO:0065003` and `GO:0090313` (IMP)
plus ER localisation (IDA/EXP) — note that `nra-2`'s own `GO:0009966` row is **the IBA from this very
node**, not independent support, and the same is true of human, mouse, rat, dog and chicken NCLN.
Every `GO:0009966` row in the family is either this IBA or the InterPro2GO IEA; the only experimental
rows anywhere are the two ZFIN rows on this gene.

## Seed and node

**PTN000782122 → GO:0009966 `regulation of signal transduction` (IBA, 2024-02-06; sole seed
ZFIN:ZDB-GENE-030131-8788 = this gene).**

*Does the seed hold?* Partly. PMID:15257293 does show that the Nicalin–Nomo complex inhibits Nodal-
and Activin-driven transcription, so "this gene regulates a signalling pathway" is **true** for
zebrafish `ncln` and is not removed anywhere in this review. But the seed is weaker than a single IDA
plus IMP pair suggests: the fish gene's knockdown produced **no** phenotype, the embryo phenotype
required co-injection with *nomo*, and the direct reporter assay used **human** NCLN plasmids. The
IDA code is therefore questionable for the fish protein (recorded as a `CHECK` defect), and both ZFIN
rows are marked TOO_GENERAL because the gene already carries the pathway-specific
`GO:1900108 negative regulation of nodal signaling pathway` from the same paper.

*Does the spread hold?* **No.** Two independent reasons, neither needing the tree:

1. *Taxon.* The IBA reaches 102 proteins in 74 species, including Arabidopsis At3g44330 (Q9M292), rice
   (Q6Z1Y4), Brassica, poplar, moss and *Marchantia* nicalins, *Plasmodium falciparum* (Q8IJR2),
   *Trypanosoma brucei* (Q57VT6), *Leishmania* (Q4Q990), *Dictyostelium* (Q55CJ8), *Paramecium*
   (A0C0K3) and *Trichomonas* (A2EP71). Nodal exists only in chordates and TGF-β signalling only in
   animals; no function of any kind has been assayed for a non-animal nicalin.
2. *Granularity.* The term placed at the node is the generic **parent** of the only claim the seed
   supports. For the seed itself the specific child is already annotated, so the IBD gives 101 other
   proteins a statement that says nothing checkable and does not describe what the family does — which
   is, as established by cryo-EM and knockouts in human and dog cells, insertion of multi-pass
   membrane proteins at the ER translocon as the nicalin subunit of the BOS subcomplex. That role is
   propagated separately (UniProt/ARBA `GO:0160063`, `GO:0160064`) and is the better family-level
   annotation.

Proposed PAINT action: **REMOVE_IBD** at PTN000782122 for `GO:0009966`, because the term sits at the
wrong node (a PTHR31826 family review is drafted but not in the repository yet). Nothing true is lost, because the
pathway-specific term already covers the vertebrate case. The
InterPro2GO mapping `IPR016574 (Nicalin) → GO:0009966` has the same 2004 origin and should be
revisited with it (`rules/arba/_interpro2go.txt` line for IPR016574).

**PTN000782122 → GO:0005789 `endoplasmic reticulum membrane` (IBA, `is_active_in`, 2026-05-29; four
seeds: human Q969V3, dog A0A8I3NGV2, worm WBGene00011488 and this gene).** Assessed **SOUND**, and
ACCEPTed on the gene. The gene appearing among its own WITH/FROM is expected (it has its own
experimental row) and is not circularity. Nicalin is an ER-resident single-pass type I membrane
protein in every organism examined, its partners are ER proteins, and the activity acts there.

## Rows not kept as they stand

- `GO:0003140` (IMP) → **MARK_AS_OVER_ANNOTATED**; the paper contains no laterality assay (above).
  `WRONG_TERM` / `CHECK` / PROBABLE.
- `GO:0009966` ×4 (IBA, IDA, IEA, IMP) → **TOO_GENERAL**; true but subsumed by `GO:1900108`, which is
  kept. The IDA row additionally carries a `WRONG_EVIDENCE_CODE` / `CHECK` / PROBABLE defect (human
  protein assayed).
- `GO:0016020` (IEA, InterPro) → **TOO_GENERAL**; `GO:0005789` is accepted.
- `GO:0048484` ×3 (IMP) → **KEEP_AS_NON_CORE**; downstream developmental requirement.
- `GO:1900108` (IMP) → **KEEP_AS_NON_CORE** rather than ACCEPT: well supported but one-sided
  (gain-of-function in fish, human protein in the reporter), and mechanistically likely a consequence
  of the biogenesis role.
- `GO:0005789` (IDA) → kept (**ACCEPT**) with a `WRONG_EVIDENCE_CODE` / `CHECK` / SUSPECTED defect.

No `NEW` rows were proposed: `GO:0160063`, `GO:0160064`, `GO:0043022` and `GO:0005789` already cover
the core, and nothing else cleared the bar in CLAUDE.md.

## Rows whose fate elsewhere depends on this review

- Human **NCLN** (Q969V3): `GO:0003140` ISS and `GO:1900108` ISS (with `part_of(GO:0003140)`) are both
  transferred from this accession by BHF-UCL and inherit the `GO:0003140` problem; its `GO:0009966`
  IBA comes from the node assessed here.
- Dog (A0A8I3NGV2), mouse (Q8VCM8), rat (Q5XIA1), chicken (Q5ZJH2) NCLN and *C. elegans* `nra-2`
  (A5JYX8) each carry the same `GO:0009966` IBA from PTN000782122, and so do ~95 further proteins
  including the plant and protist sequences listed above.

## What could not be checked here

- **The PANTHER tree.** `data.pantherdb.org`, `rest.uniprot.org` and `zfin.org` are blocked from this
  environment, so `just phylo` / `just phylo-family` could not run; there is no `ncln-phylo.yaml`, no
  `PTHR31826-paint.tsv` and no `PTHR31826-tree-nodes.yaml`. No node taxon, event, depth, seed-bracketing
  or ortholog/paralog relationship is asserted here. Everything said about PTN000782122 comes from the QuickGO IBA rows it heads.
  (`missing_tree_evidence` warnings are expected on the rows that argue against the node.)
- **Subfamily membership.** The fetched `PTHR31826-entries.csv` leaves the subfamily column empty for
  all seven reviewed members, and the PANTHER member index cannot be built here, so the five declared
  subfamilies (SF0, SF3, SF6, SF7, SF8 — names copied verbatim from `panther.obo`) carry names only and
  no `representative_members`. Note the names are two labels for one protein ("NICALIN", "BOS COMPLEX
  SUBUNIT NCLN"), not two functions.
- **ZFIN's own records.** Which experiment (overexpression figure or reporter figure) each 2004 ZFIN
  row was filed against, and the phenotype/STR statements behind them, could not be read (zfin.org
  blocked). The evidence-code defects are therefore `CHECK` requests, not corrections.
- **A second zebrafish nicalin.** PMID:15257293 mentions a second homolog, `ncl2`, at 47% identity to
  human nicalin and "not transcribed at appreciable levels during early embryogenesis". It is not in
  the reviewed-member list for PTHR31826 and was not pursued; if it exists as a current gene model, the
  "redundant factor" the authors invoke for the negative `ncl1` knockdown may be it.
- **Non-animal nicalins.** No assay of any kind was found for a plant, fungal or protist member; this
  is recorded as a knowledge gap rather than as a claim.

## Second review, 2026-12-27

An independent agent reviewed the files. Changes: GO:0003140 is MARK_AS_OVER_ANNOTATED with a CHECK request, not MODIFY to GO:0048382,
because the effect needs overexpression of both partners; ribosome binding is a contributes_to function; the family verdict on
GO:0009966 asks for retirement only.
