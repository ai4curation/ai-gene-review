# SGCZ (zeta-sarcoglycan, UniProtKB:Q96LD1) — review notes

Human gene with **no positive experimental GO evidence** in GOA: 26 rows, all IBA (4), IEA (6),
NAS (3) or TAS (13). Everything known about the human protein itself is inference; the
experimental work on zeta-sarcoglycan is in mouse, hamster, zebrafish and heterologous cells.

## What the protein is

- 299 aa, single-pass **type II** membrane protein: cytoplasmic 1–37, TM 38–58
  ("Helical; Signal-anchor for type II membrane protein", ECO:0000255), extracellular 59–299,
  with two predicted N-glycosylation sites (Asn62, Asn110) and a C-terminal disulfide
  (Cys273–Cys289) [file:human/SGCZ/SGCZ-uniprot.txt].
- UniProt FUNCTION is entirely by similarity (ECO:0000250): "Component of the sarcoglycan
  complex, a subcomplex of the dystrophin-glycoprotein complex which forms a link between the
  F-actin cytoskeleton and the extracellular matrix." Subcellular location likewise
  ("Cell membrane, sarcolemma {ECO:0000250}", "Cytoplasm, cytoskeleton {ECO:0000250}").
- Family: "Belongs to the sarcoglycan beta/delta/gamma/zeta family"; InterPro IPR006875
  (Sarcoglycan) and IPR039972 (Sarcoglycan_gamma/delta/zeta); PANTHER PTHR12939 SARCOGLYCAN,
  subfamily PTHR12939:SF5 ZETA-SARCOGLYCAN.
- PE 1 (protein level, proteomics identification only — not evidence of function).
- HPA: "Tissue enhanced (ovary)". The gene hosts **miR-383** in an intron.

## Key primary literature

### PMID:12189167 — Wheeler, Zarnegar & McNally 2002, Hum Mol Genet (founding paper)
The paper that identified zeta-sarcoglycan. Abstract only in cache.
- "We generated a zeta-sarcoglycan-specific antibody and found that zeta-sarcoglycan associated
  with other members of the sarcoglycan complex at the plasma membrane."
- "Additionally, zeta-sarcoglycan was reduced at the membrane in muscular dystrophy, consistent
  with a role in mediating membrane stability."
- "zeta-Sarcoglycan was also found as a component of the vascular smooth muscle sarcoglycan
  complex."
- **Species is not stated in the abstract.** MGI's IDA row for GO:0016012 on mouse Sgcz
  (UniProtKB:Q8BX51) is keyed to this paper (checked in QuickGO), so the curator read mouse
  experiments in it; no human experiment can be claimed from the abstract.

### PMID:16635485 — Shiga et al. 2006, Exp Cell Res
Co-transfection of all six SGs plus dystroglycan into CHO cells.
- "Immunoprecipitation analysis showed that zeta-SG or gamma-SG formed a SGC with beta-SG and
  delta-SG plus alpha-SG or epsilon-SG, revealing that zeta-SG can form two types of SGCs
  (alpha-beta-zeta-delta or epsilon-beta-zeta-delta)."
- "This result indicates the functional resemblance of zeta-SG to gamma-SG rather than delta-SG"
- "the zeta-SG transcript was especially abundant in the brain" (RT-PCR, mouse tissues).
- This is the strongest direct evidence that zeta-SG is a **sarcoglycan-complex subunit**, and it
  shows zeta substitutes for **gamma**, with delta retained.

### PMID:17397833 — Cai et al. 2007, Exp Neurol (Schwann cells)
- "we showed that the Schwann cell sarcoglycan complex consists of epsilon-, beta-,
  delta-sarcoglycan and the newly identified zeta-sarcoglycan subunit"
- Myelin instability was shown in sarcoglycan-deficient BIO14.6 **hamsters** (delta-SG null), so
  the myelin phenotype is the complex's, not zeta's. Species of the composition experiment is not
  stated in the abstract. Only non-muscle complex membership shown for zeta itself.

### PMID:17438352 — Anastasi et al. 2007, J Histochem Cytochem (human smooth muscle)
Keyed to four BHF-UCL TAS rows (and to nothing else in GOA — checked by reference in QuickGO:
all four rows are on SGCZ, all dated 2011-08-19).
- "The sarcoglycan complex (SGC) is a multimember transmembrane complex interacting with other
  members of the dystrophin-glycoprotein complex (DGC) to provide a mechanosignaling connection
  from the cytoskeleton to the extracellular matrix."
- "our immunofluorescence and molecular results showed, for the first time, that all sarcoglycans
  are always detectable in all observed samples"
- "one intriguing possibility is the existence of a pentameric or hexameric complex considering
  zeta-sarcoglycan of SGC"
- This is an **expression/localisation survey of adult normal human smooth muscle**. It supports
  complex membership and presence in human tissue; it assays neither development nor homeostasis
  nor membrane remodelling. The predecessor study PMID:16077941 frames the same hypothesis
  ("the other, in smooth muscle, containing beta-, delta-, zeta- and epsilon-sarcoglycan").

### PMID:19899002 — Pilgram et al. 2010, Mol Neurobiol (review; basis of the ComplexPortal NAS rows)
Full text cached. Keyed to the three ComplexPortal NAS rows via CPX-2453,
"Dystrophin glycoprotein complex, CNS variant".
- Supports the generic location: "in all organisms studied thus far, the different DGCs localize
  to the plasma membrane".
- Expression (Table 2, human/mouse): "ζ-SarcoglycanBrain, skeletal muscle, kidney, spleen,
  pancreas" — note the contrast with "ε-SarcoglycanSmooth, skeletal and cardiac muscle, lungs,
  liver, kidney, brain, Schwann cells, retina". **No heart for zeta.**
- CNS: "Some neuronal cell types also express the ε- and ζ-sarcoglycans, but sarcoglycans are
  more predominantly expressed in muscle."
- And, decisively against the CNS-complex claim: "The composition of the sarcoglycan–sarcospan
  complex is not known for this tissue, but δ- and ε-sarcoglycan are detected in brain samples."
  So the review the CNS-variant complex is cited to says the brain sarcoglycan composition is
  unknown and does not place zeta in it. It supports **expression**, not membership of a CNS DGC
  and not participation in synaptic signalling.

### PMID:22593182 — Yin et al. 2012, Mol Endocrinol (mouse granulosa cells)
- "Luciferase and chromatin immunoprecipitation assays revealed that SF-1 specifically bound to
  the promoter region of SGCZ and directly transactivated miR-383 in parallel with SGCZ."
- About transcriptional control of the locus (and of its intronic miR-383) in **mouse** ovarian
  granulosa cells; says nothing about the protein. Interesting beside HPA's ovary-enhanced
  expression of human SGCZ.

### PMID:24792710 — Peall et al. 2014, Neuroscience
- "No pathogenic SGCZ mutations were identified." 54 SGCE-mutation-negative myoclonus-dystonia
  patients, all exons sequenced. A negative candidate-gene result, not a function.
  PMID:19472918 similarly screened zeta-sarcoglycan among LGMD candidate genes and reached no
  correlation. SGCZ therefore has **no established human disease association**.

## The two cardiac IBA rows

Both GO:0048738 (cardiac muscle tissue development) and GO:0060047 (heart contraction) come from
PAINT node PTN000309848 of PTHR12939. The local PAINT extract
(interpro/panther/PTHR12939/PTHR12939-paint.tsv) records their seeds as MGI:MGI:1346525 plus
ZFIN:ZDB-GENE-030131-3684 (the GOA row, fetched earlier, lists only the MGI seed and the node).
The PANTHER host is blocked in this environment, so `just phylo` could not be run and no
`SGCZ-phylo.yaml` exists; the node placement itself was not inspected.

What could be checked offline and online:

- PTHR12939 is the **gamma/delta/zeta** clade, not all sarcoglycans: its member inventory
  (interpro/panther/PTHR12939/PTHR12939-entries.csv) lists only gamma-, delta- and
  zeta-sarcoglycans, with human SGCZ as PTHR12939:SF5 and human SGCD (Q92629) as PTHR12939:SF6.
  Alpha-, beta- and epsilon-sarcoglycan are elsewhere — consistent with QuickGO, where only SGCD
  and SGCG (and SGCZ) carry the two cardiac IBAs among the human sarcoglycans.
- The zebrafish seed's own grounding is delta-sarcoglycan: zebrafish *sgcd* carries GO:0048738 by
  IMP from PMID:16650823 and GO:0060047 by IMP from PMID:19800866 (QuickGO, exact-term query).
  PMID:16650823 states "Delta-sarcoglycan, one member of the sarcoglycan complex, is a very
  conservative muscle-specific protein exclusively expressed in the skeletal and cardiac muscles
  of vertebrates", and "These data together suggest that delta-sarcoglycan plays an important
  role in early heart and muscle development".
- The mouse seed could not be resolved: QuickGO no longer indexes MGI gene ids
  (`geneProductId=MGI:MGI:1346525` is rejected) and the Alliance host is unreachable here. ~~No
  experimental row for either cardiac term appears on mouse Sgcg (P82348), Sgcd (P82347) or Sgcz
  (Q8BX51) in QuickGO's UniProt-keyed view, so the mouse seed's own evidence was not
  inspectable.~~ **[Superseded 2026-12-19 — see "Independent review fixes" below.** That holds only
  at exact-term level. Mouse Sgcd carries four experimental heart rows at descendant level. Sgcg
  and Sgcz carry none, and the mouse seed is still unresolved.**]**

Reading: the cardiac claims are delta-sarcoglycan's (and, in human disease, gamma's), placed at
the clade ancestor and inherited mechanically by zeta, whose reported distribution is brain,
skeletal muscle, kidney, spleen, pancreas and ovary and which has never been reported in
cardiomyocytes. The same node's **cellular-component** placements are a different matter and are
accepted below: mouse Sgcz has its own IDA for GO:0016012 from PMID:12189167, and GO's definition
of GO:0016012 names zeta-sarcoglycan explicitly. The dispute is with the node's reach for two
organ-level physiology terms, not with the node.

A second point stands against the cardiac rows independently of the tree: a structural
transmembrane subunit that keeps a membrane intact does not perform heart contraction or cardiac
tissue development. Deficiency of a sarcoglycan destabilises the complex and the sarcolemma, and
cardiomyopathy follows — necessity, not participation.

## Reactome rows

Seven cached Reactome events (reactome/R-HSA-*.md) model DGC biogenesis; SGCZ enters as a
smooth-muscle alternative subunit of the SGC set. They generate 13 TAS rows.

- Plasma membrane (R-HSA-9913333, -9913336, -9913339, -9914537): the location is right, though
  the cached summaries of -9913333 and -9914537 are about DAG1/laminin/agrin binding and never
  name a sarcoglycan. The location for zeta rests on PMID:12189167.
- ER membrane (R-HSA-9913330, -9913338) and Golgi membrane (R-HSA-9913332, -9913336, -9913338):
  these are **assembly transit**, modelled rather than measured — "After binding together in the
  ER, the tetrameric sarcoglycan complex translocates to the Golgi, where it interacts with the
  forming dystroglycan complex (reviewed in Tarakci and Bergman, 2016)". No ER- or Golgi-specific
  assay on SGCZ or on any sarcoglycan is cited. Per CLAUDE.md ("transit is not residence"), these
  are over-annotations of the mature protein's location.
- **Defect found in R-HSA-9913330.** Its summary says "In smooth muscle tissue, SGCD and SGCA are
  replaced by SGCZ and SGCE, respectively". That is the wrong substitution and contradicts the
  event's own display name, "SGCG,SGCZ and SGCA, SGCE bind SGCB:SGCD", in which SGCZ binds a
  SGCB:**SGCD** core. Shiga 2006 settles it: zeta-SG is the functional homologue of **gamma**-SG,
  forming alpha-beta-zeta-delta or epsilon-beta-zeta-delta. Anastasi 2005 (PMID:16077941) frames
  the smooth-muscle complex the same way, "containing beta-, delta-, zeta- and
  epsilon-sarcoglycan". Recorded as a WRONG_STATEMENT source defect (CHECK, PROBABLE).

## The cytoskeleton row

GO:0005856 (IEA, GO_REF:0000044, UniProtKB-SubCell:SL-0090) comes from UniProt's by-similarity
"Cytoplasm, cytoskeleton". The repository has already adjudicated exactly this pattern for this
family in projects/SL/SL-0090-CYTOSKELETON.md ("Pattern B — association is not residence"), where
human SGCA and SGCE were MODIFYed to GO:0042383 / GO:0016010: "a protein that associates with the
cytoskeleton *through a named complex* can be annotated to the complex, which says exactly what
the evidence supports and drops the false implication of membership." SGCZ is a type II
transmembrane protein with a 37-residue cytoplasmic tail; the cytoskeletal link is the DGC's, as
UniProt's own FUNCTION sentence says. Followed here: MODIFY to GO:0016012, which the gene already
carries.

## Comparator checks run before deciding on NEW rows (none added)

Queried QuickGO for the whole human complex (SGCA Q16586, SGCB Q16585, SGCG Q13326, SGCD Q92629,
SGCE O43556, SSPN Q14714; each query returned non-empty results, so the negatives are real):

- **Molecular function.** No sarcoglycan carries any MF term beyond bare GO:0005515 protein
  binding, except SGCA's GO:0005509 calcium ion binding (IEA). There is no GO convention of
  giving sarcoglycans a structural-molecule MF, so GO:0005198 / GO:0008307 for SGCZ would invent
  one. Not proposed; raised as a question instead.
- **GO:0005887 integral component of plasma membrane.** Carried by no sarcoglycan. Not proposed.
- **GO:0016011 dystroglycan complex.** Carried by SGCA/SGCB/SGCD/SGCG (IEA) and not SGCZ — but
  GO:0016012 is already a descendant of GO:0016011 (QuickGO ancestors), so asserting it would be
  redundant, not added coverage.
- **GO:0031594 neuromuscular junction.** Carried by SGCA/SGCB/SGCD/SGCG/SSPN by NAS from the same
  ComplexPortal source; and PMID:39843456 shows SGC enrichment at the NMJ post-synaptic membrane
  in mouse — but for "the four sarcoglycan transmembrane proteins (alpha, beta, gamma and
  delta)", not zeta. No zeta evidence; not proposed.
- **Myelin sheath / abaxonal region.** Zeta is in the Schwann cell complex (PMID:17397833), but
  the abstract does not state the species of that experiment and the localisation statement there
  is about the other three subunits; a human CC row from it would be the kind of species-blurred
  transfer this project rejects. Left as a suggested experiment.

## Open questions

- Does human zeta-sarcoglycan assemble into a sarcoglycan complex in any human cell, as opposed
  to CHO cells expressing the mouse/human cDNAs? There is still no co-immunoprecipitation from
  human tissue.
- Which complex does it join in brain, where its transcript is most abundant? The one review
  cited for a CNS DGC says the composition is unknown.
- Why is the human gene ovary-enhanced, and is that a protein-level fact or an artefact of being
  the miR-383 host transcript?
- No GO term expresses "structural subunit of the sarcoglycan complex"; the family's uniform
  absence of an MF term may be an ontology gap rather than a curation one.

## Independent review fixes

Applied 2026-12-19 after an independent review of this batch.

### 1. Mouse delta-sarcoglycan does carry cardiac rows (both cardiac IBA reasons reworded)

The earlier claim that "no experimental row for this term appears on mouse Sgcg, Sgcd or Sgcz"
is true only at exact-term level, and both cardiac reasons rested part of their weight on it.
Checked in QuickGO on 2026-12-19 (`geneProductId=UniProtKB:<acc>`, all rows):

| gene | term | code | qualifier | reference | assigned_by |
|---|---|---|---|---|---|
| mouse Sgcd (P82347) | GO:0055013 cardiac muscle cell development | IMP | acts_upstream_of_or_within | PMID:23695275 | MGI |
| mouse Sgcd (P82347) | GO:0060048 cardiac muscle contraction | IMP | acts_upstream_of_or_within | PMID:23695275 | MGI |
| mouse Sgcd (P82347) | GO:0086003 cardiac muscle cell contraction | IMP | acts_upstream_of_or_within | PMID:10481911 | MGI |
| mouse Sgcd (P82347) | GO:0003015 heart process | IMP | acts_upstream_of_or_within | PMID:23695275 | MGI |

Term relations checked against QuickGO's ancestor service (`relations=is_a,part_of`):
GO:0055013 is a descendant of GO:0048738; GO:0060048 and GO:0086003 are descendants of
GO:0060047. **GO:0003015 heart process is not** — it is GO:0060047's *parent* (its own ancestor
set is GO:0003008, GO:0003013, GO:0032501, GO:0008150 only), so the independent reviewer's note
that all three contraction-branch rows sit "under GO:0060047" is wrong for that one. The reason
texts now say so explicitly.

Mouse Sgcg (P82348, 22 rows) and mouse Sgcz (Q8BX51, 14 rows) carry no experimental row on either
cardiac term or any descendant — only the same GO_Central IBAs. So the mammalian grounding for
the node's cardiac reach is real and it is delta-sarcoglycan's.

Both reasons now quote this adverse evidence and answer it on two grounds rather than on absence
of data: every one of those Sgcd rows is qualified `acts_upstream_of_or_within`, not
`involved_in`, which is MGI itself recording a knockout phenotype upstream of the outcome rather
than a step the protein performs (the participation argument, in the source resource's own hand);
and they are rows on delta-sarcoglycan, which the node already assumes. The verdicts
(MARK_AS_OVER_ANNOTATED on both) stand, resting on zeta's tissue distribution and the
participation test.

### 2. The zebrafish seed was cited to the wrong file

Four places in the YAML attributed "the zebrafish seed recorded in the family's PAINT extract" to
`interpro/panther/PTHR12939/PTHR12939-entries.csv`. That file is a ten-protein representative
subset (human, mouse, hamster, bovine, dog) with **no zebrafish row**; it cannot carry a seed.
The seeds are in `interpro/panther/PTHR12939/PTHR12939-paint.tsv`, which was present in the
repository and uncited in the YAML (this notes file had it right from the start, above). Fixed:

- a `references` entry was added for the PAINT export, with a finding and `reference_review`,
  matching how CDH8 cites its own `PTHR24027-paint.tsv` in this batch;
- the row for each cardiac term is quoted verbatim in that row's `supported_by`
  (`PTHR12939\tPTN000309848\tGO:0048738\tP\tIBD\tfalse\tMGI:MGI:1346525|ZFIN:ZDB-GENE-030131-3684`,
  and the GO:0060047 equivalent);
- `file:interpro/panther/PTHR12939/PTHR12939-paint.tsv` was added to both rows'
  `additional_reference_ids`;
- `source_id: ZFIN:ZDB-GENE-030131-3684` was added to both rows'
  `propagation_review.source_entities`, as SUPPORTS_SOURCE_BUT_NOT_TARGET;
- the `entries.csv` `reference_review` now says it holds no zebrafish row and is not the source of
  the seed identifications.

The zebrafish seed's identity was re-verified: QuickGO rejects `ZFIN:ZDB-GENE-030131-3684` as a
gene product id, so it was checked by term and taxon instead — `goId=GO:0048738&taxonId=7955`
with ECO:0000315 returns zebrafish *sgcd* IMP from PMID:16650823, and the GO:0060047 query returns
*sgcd* IMP from PMID:19800866, both ZFIN-assigned and both `acts_upstream_of_or_within`.

### 3. The cytoskeleton source defect: explanation reworded, slot kept

The UNIPROT `WRONG_TERM` defect on the GO:0005856 row carries `slot: GO_ID` with
`requested_change: REPOINT`, while its explanation said "the SL to GO mapping is faithful; the
underlying location assignment is what should change", which reads as a request against a
different field. The independent reviewer offered either `slot: localization` or a reworded
explanation. **Rewrote the explanation and kept `slot: GO_ID`.** Reason for the choice: in this
corpus `slot: localization` is used only for the Affinage API record's own `localization` field
(34 of 35 occurrences are `resource: AFFINAGE`; the other is `resource: OTHER`), never for a
UniProt entry, and the schema asks for "the source's own name for" the field. The explanation now
states plainly that the GO row is what should be repointed — GO:0016012 in place of GO:0005856 —
that nothing is asked of the SL-0090 mapping itself, and that the keyword and the by-similarity
location line would have to follow.

### Validation

`ai-gene-review validate --verbose` on the review file: valid, with the same three warnings as
before these fixes — the two `missing_tree_evidence` warnings on the cardiac rows (PANTHER's data
host is blocked here, so `just phylo` cannot be run and no `SGCZ-phylo.yaml` exists; the PAINT
export gives the seeds but not the tree, so it does not clear the warning) and the generic
reference-validation notice. `quote_check` on the file: 100 quotes verified, 0 not found, 0
unchecked.
