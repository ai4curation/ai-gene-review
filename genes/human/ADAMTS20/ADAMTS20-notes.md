# ADAMTS20 (human, UniProtKB:P59510) — review notes

## Why this gene is in the batch

GOA carries 21 rows on P59510 and not one of them is a positive experimental
annotation on the human protein: 12 IEA, 4 IBA, 4 ISS and 1 TAS. The counts were
taken with a CSV parser over the gene's own `ADAMTS20-goa.tsv` (21 data rows,
13 distinct GO terms, no byte-identical duplicate rows), and QuickGO, queried as
`annotation/search?geneProductId=UniProtKB:P59510&limit=100` on 2027-01-01,
returns the same 21 rows, so the local file is complete and current.

By reference: 5 rows from GO_REF:0000107 (Ensembl Compara ortholog projection),
4 from GO_REF:0000033 (PAINT), 4 from GO_REF:0000024 (manual ISS), 3 from
GO_REF:0000002 (InterPro2GO), 2 from GO_REF:0000120, 1 from GO_REF:0000044
(UniProt subcellular-location keyword) and 1 from PMID:22261194. By aspect:
10 BP, 7 MF, 4 CC.

## What the protein is

- 1910 aa, 214720 MW, sequence version 3, entry version 190 — read off the
  `SQ   SEQUENCE   1910 AA;  214720 MW;` line of the gene's own
  `ADAMTS20-uniprot.txt`, not from a paper. The founding human paper reported
  1911 residues: [source: PMID:12514189 "two metalloproteases, ADAMTS-9 (1935 amino acids) and ADAMTS-20 (1911 amino acids) are orthologs of GON-1"]
  The one-residue difference is a later sequence revision, not a discrepancy to file.
- Domain layout from the UniProt feature table: signal peptide 1-21, propeptide
  22-253 (removed by furin:
  [source: file:human/ADAMTS20/ADAMTS20-uniprot.txt "The precursor is cleaved by a furin endopeptidase."]),
  mature chain 254-1910, peptidase M12B 259-467, disintegrin 468-555, fifteen
  TSP type-1 repeats (556-611 then 846-1710), a spacer region 724-846, and a
  C-terminal GON domain 1711-1910.
- The catalytic apparatus is intact. The entry gives ACT_SITE 404 and catalytic
  Zn BINDING at 403, 407 and 413; residues 398-418 of the entry's own sequence
  read `AFTIAHELGHTLGVQHDDNPR`, i.e. the canonical metzincin HEXXHXXGXXH motif
  H403-E404-…-H407-…-H413. A further Zn BINDING site at Cys201, annotated
  "in inhibited form", sits inside the propeptide and is the cysteine switch of
  the latent zymogen. The record also carries
  [source: file:human/ADAMTS20/ADAMTS20-uniprot.txt "PROSITE; PS00142; ZINC_PROTEASE; 1."]
  and [source: file:human/ADAMTS20/ADAMTS20-uniprot.txt "Note=Binds 1 zinc ion per subunit."]
- PANTHER places it in PTHR13723:SF165; the subfamily label was read with
  `grep -A1 "^id: PANTHER:PTHR13723:SF165$" interpro/panther/panther.obo`, which
  prints `A DISINTEGRIN AND METALLOPROTEINASE WITH THROMBOSPONDIN MOTIFS 20`, and
  the same id is on the UniProt record:
  [source: file:human/ADAMTS20/ADAMTS20-uniprot.txt "PANTHER; PTHR13723:SF165; A DISINTEGRIN AND METALLOPROTEINASE WITH THROMBOSPONDIN MOTIFS 20; 1."]
  `PTHR13723-entries.csv`, a representative-entry subset and so a lead rather than
  proof, puts human P59510 and mouse P59511 in that same subfamily:
  [source: file:interpro/panther/PTHR13723/PTHR13723-entries.csv "P59510,A disintegrin and metalloproteinase with thrombospondin motifs 20,protein,9606,Homo sapiens,Homo sapiens (Human),ADAMTS20,1910,PTHR13723:SF165,A DISINTEGRIN AND METALLOPROTEINASE WITH THROMBOSPONDIN MOTIFS 20,True"]
- Location per UniProt:
  [source: file:human/ADAMTS20/ADAMTS20-uniprot.txt "Secreted, extracellular space, extracellular matrix"]
  and [source: file:human/ADAMTS20/ADAMTS20-uniprot.txt "Cell projection, cilium"]
  with [source: file:human/ADAMTS20/ADAMTS20-uniprot.txt "Note=Localized adjacent to the basal body."]
  The matrix line carries ECO:0000250 (by similarity from ADAMTS9, Q9P2N4); the
  cilium line carries ECO:0000269|PubMed:30814516, i.e. experimental evidence on
  the human entry, and the basal-body note is again by similarity.
- Matrix retention is a property of the ancillary domains, not the protease domain:
  [source: file:human/ADAMTS20/ADAMTS20-uniprot.txt "The spacer domain and the TSP type-1 domains are important for a tight interaction with the extracellular matrix."]
- Expression is very low. UniProt:
  [source: file:human/ADAMTS20/ADAMTS20-uniprot.txt "Very sparingly expressed, although is detected at low levels in testis, prostate, ovary, heart, placenta, lung and pancreas"]
  The cross-reference line reads
  [source: file:human/ADAMTS20/ADAMTS20-uniprot.txt "HPA; ENSG00000173157; Not detected."]
  This is context only; no verdict below rests on it.

## Key primary literature

### PMID:12514189 — Somerville 2003, JBC (abstract only in cache)

Defines the GON-ADAMTS subfamily and is UniProt reference 1 for P59510. Human
ADAMTS20 content is limited to sequence and expression:
[source: PMID:12514189 "ADAMTS20 is very sparingly expressed, although it is detectable in epithelial cells of the breast and lung."]
All of the biochemistry in the paper is on ADAMTS-9, used as the subfamily
surrogate, including the key domain result:
[source: PMID:12514189 "the ancillary domains of ADAMTS-9, including the TSRs, are required both for specific extracellular localization and for its versicanase and aggrecanase activities"]
No ADAMTS20 enzymology here.

### PMID:12562771 — Llamazares 2003, JBC (abstract only in cache)

[source: PMID:12562771 "We have cloned a mouse brain cDNA encoding a new protein of the ADAMTS family"]
and [source: PMID:12562771 "This recombinant ADAMTS-20 hydrolyzed a synthetic peptide used for assaying matrix metalloproteinases."]
The abstract does not state the species of the recombinant protein that was
assayed. MGI curated this paper as mouse evidence: QuickGO (2027-01-01) shows
mouse P59511 carrying `enables GO:0004222` IDA and `involved_in GO:0006508` IDA
from PMID:12562771, both assigned by MGI, and no human row cites it. This review
therefore treats the peptidolysis result as evidence on the mouse protein and does
not present it as human. Expression:
[source: PMID:12562771 "Expression analysis demonstrated that ADAMTS-20 transcripts can be detected at low levels in several human and mouse tissues, especially in testis."]
An erratum exists (PMID:30054291, J Biol Chem 2018;293:11785); its content could
not be read here (no abstract in PubMed or Europe PMC), so nothing is concluded
from it. The paper is not retracted and `is_invalid` is not set.

### PMID:18454205 — Silver 2008, PLoS Genetics (full text cached)

The substrate paper, entirely in mouse. ADAMTS20 cleaves versican in a cell-based
assay — [source: PMID:18454205 "While secreted media from 293 cells alone exhibited little to no cleavage of versican, versican processing was evident in secreted media from 293 cells expressing Adamts20"]
— the construct being mouse Adamts20 and the versican source species not stated in
the accessible text; and
[source: PMID:18454205 "These results show that in vitro, versican is a substrate for cleavage by ADAMTS20."]
In vivo, in mouse skin:
[source: PMID:18454205 "Collectively, these results show that ADAMTS20 cleaves versican in vitro and that it is required for versican cleavage in skin in vivo."]
The pigmentation phenotype is melanoblast survival, not migration:
[source: PMID:18454205 "The average percentage of apoptotic melanoblasts was significantly increased in bt9J/bt9J;Dct-LacZ sections relative to bt9J/+;Dct-LacZ sections (compare 8.4% to 1.2%, p<0.00005)"]
(8.4 / 1.2 = 7-fold, which is the figure the Affinage record gives; it checks out),
with melanoblast number unchanged at E12.5, and
[source: PMID:18454205 "These results show that in the absence of Adamts20, melanoblasts are unable to respond to sKitl, indicating that Kit signaling is disrupted in bt9J/bt9J mutants."]

### PMID:30814516 — Nandadasa 2019, Nat Commun (full text cached)

The ciliogenesis paper, and the only source of experimental evidence on the
**human** ADAMTS20 protein itself. Mono-specific antibodies put endogenous
ADAMTS20 at the cilium base in primary human dermal fibroblasts (HDFs):
[source: PMID:30814516 "ADAMTS20 antibodies similarly stained the base of the primary cilium of HDFs and NIH-3T3 cells respectively, but not RPE-1 cells, which do not express ADAMTS20"]
[source: PMID:30814516 "Focal ADAMTS20 staining (red) is present at the base of the primary cilium of NIH-3T3 cells (e), and HDFs (f), but not RPE-1 cells (g)."]
[source: PMID:30814516 "ADAMTS20 (red) is adjacent to the basal body"]
The functional result is a catalysis-dependent rescue in human cells:
[source: PMID:30814516 "Overexpression of ADAMTS9 and ADAMTS20 in RB4 and D12 cells restored ciliogenesis, but importantly, their catalytically inactive mutants did not"]
[source: PMID:30814516 "Note presence of the primary cilium in D12 cells transfected with either wild-type ADAMTS9 or ADAMTS20, but not in the corresponding catalytically inactive (E/A) mutants"]
Mouse genetics agrees:
[source: PMID:30814516 "Adamts20 is expressed more laterally than Adamts9 in the neural epithelium and at much lower levels in the ventral midline"]
and the `Adamts9Gt/Gt; Adamts20Bt/Bt` compound mutants have ciliopathy-like
malformations with few primary cilia in the neural tube.

**Species caveat that matters for every verdict here.** The ADAMTS20 expression
construct used in this paper and in PMID:37169079 is the mouse protein:
[source: PMID:37169079 "Plasmids encoding full-length human ADAMTS9 and mouse ADAMTS20 and their catalytically inactive mutants (E/A) in pcDNA3.1 Myc/His vector were previously described"]
So the rescue and shedding experiments demonstrate the activity of the mouse
orthologue acting in human cells; the only endogenous-human-protein observation
is the HDF immunostaining. The granularity is also imperfect for GO:0005929: the
vesicle pool characterised in this paper is intracellular, lateral to the distal
appendages and close to the cell surface, and that characterisation (Rab11
co-staining, immuno-EM, clathrin and LRP1/LRP2 dependence) was done for ADAMTS9,
not for ADAMTS20.

### PMID:37169079 — Mead 2023, Mol Cell Proteomics (full text cached)

Identifies MT1-MMP (MMP14) as a substrate. For ADAMTS20 the evidence is a
co-expression experiment with an active-site-mutant control:
[source: PMID:37169079 "Co-expression of ADAMTS20 with Flag-tagged MT1-MMP in HEK293T cells demonstrated the presence of a 15 kDa, anti-Flag–reactive species but not the 60 kDa species in the medium, whereas neither were seen when catalytically inactive ADAMTS20 was co-expressed"]
The cleavage site is **not** mapped for ADAMTS20:
[source: PMID:37169079 "Although the precise ADAMTS20 cleavage site is unknown, the size of the catalytic domain fragment released into the medium suggested that ADAMTS20 cleaves MT1-MMP similarly to ADAMTS9"]
and the hemopexin-domain site belongs to ADAMTS9:
[source: PMID:37169079 "A C-terminally semitryptic MT1-MMP peptide with greater abundance in WT RPE-1 medium identified a second ADAMTS9 cleavage site in the MT1-MMP hemopexin domain."]
Shedding is not the ciliogenesis mechanism:
[source: PMID:37169079 "MT1-MMP knockdown in gene-edited ADAMTS9/20-deficient cells restored focal adhesions but not ciliogenesis."]

UniProt's human FUNCTION line does attribute the Tyr314-Gly315 site to ADAMTS20
("catalyzes the shedding of the endopeptidase MMP14 (at the '314-Tyr-|-Gly-315'
site)"), but it tags that statement ECO:0000250 (by similarity from P59511 and
Q9P2N4). That is an inference the record labels as one, not a misstatement, so it
is recorded here as a nuance and **not** filed as a source defect.

### PMID:31600785 — Holdener 2019, Hum Mol Genet (abstract only in cache)

Mouse B3glct knockouts phenocopy Adamts20 loss:
[source: PMID:31600785 "We provide strong genetic and biochemical evidence that hydrocephalus and white spotting in B3glct mutants resulted from loss of ADAMTS20"]
[source: PMID:31600785 "these results provide compelling evidence that ADAMTS9 and ADAMTS20 were differentially sensitive to B3GLCT inactivation"]
The abstract states no assay on the human protein and names no perturbation of
human ADAMTS20. A corrigendum exists (PMID:32533185, Hum Mol Genet
2020;29:2986-7); its content could not be read here. This bears on the TSR
O-glucosylation dependence that UniProt records:
[source: file:human/ADAMTS20/ADAMTS20-uniprot.txt "Fucosylation mediates the efficient secretion of ADAMTS family members."]

### PMID:22261194 — Barallobre-Barreiro 2012, Circulation (abstract only in cache)

The reference behind the single TAS row. It is a **porcine** cardiac ECM
proteomics study:
[source: PMID:22261194 "ECM proteins were sequentially extracted and identified by liquid chromatography tandem mass spectrometry."]
with a human validation step:
[source: PMID:22261194 "novel cardiac ECM proteins identified by proteomics were validated in human left ventricular tissue acquired from ischemic cardiomyopathy patients at cardiac transplantation"]
The cached abstract never names ADAMTS20; the >100 ECM proteins sit in
supplementary tables that are not in this cache. A reference-level view in
QuickGO (`annotation/search?reference=PMID:22261194&limit=200`, 2027-01-01)
returns 131 annotations from this paper, of which the GO:0031012 rows break down
as 35 pig `colocalizes_with` HDA, 1 pig `located_in` HDA, 1 HDA in taxon 6253,
34 human `colocalizes_with` ISS and 10 human `colocalizes_with` TAS. Of the two
ADAMTS proteins actually identified in the pig matrisome — F1S6D3 (ADAMTS8) and
F1SFS3 (ADAMTS9) — each got a human ISS row naming that pig protein in WITH/FROM
(Q9UP79 from F1S6D3, Q9P2N4 from F1SFS3). No pig ADAMTS20 was identified, and
human ADAMTS20 instead received one of the ten donor-less TAS rows, alongside
AGRN, ADAMTS3, COL3A1, COL4A2, FREM3, LAMA1, COL18A1, HMCN1 and COL20A1. That
asymmetry is the basis of the `WRONG_EVIDENCE_CODE` query filed on the row; the
*claim* (ADAMTS20 in the extracellular matrix) is not in doubt and the row is kept.

## Reactome

The UniProt record cross-references two Reactome pathways, R-HSA-5083635
(Defective B3GALTL causes PpS) and R-HSA-5173214 (O-glycosylation of TSR
domain-containing proteins). Neither produces a GOA row on this gene, so no row
is judged against them. Only R-HSA-5173214 has a cached entry under `reactome/`;
it does not name ADAMTS20 in its summary and states that membership of this
reaction set is itself an inference:
[source: Reactome:R-HSA-5173214 "In the two reactions described here, the TSR1 domain-containing proteins with similarity to the experimentally confirmed ones are included as putative substrates."]
R-HSA-5083635 has no cached file here and nothing is quoted from it.
The Affinage record grounds ADAMTS20 in two other Reactome pathways
(R-HSA-1474244, R-HSA-1266738); neither is cross-referenced from the UniProt
entry and neither is cached here, so that grounding could not be checked either
way and no defect is asserted about it.

## PANTHER / PAINT

`data.pantherdb.org` is blocked in this environment, so `just phylo` could not be
run and no `ADAMTS20-phylo.yaml` exists; the tree itself was not inspected. What
was read instead is the cached PAINT extract
`interpro/panther/PTHR13723/PTHR13723-paint.tsv` and the node report
`PTHR13723-tree-nodes.yaml`. All four IBA rows come from one node:
[source: file:interpro/panther/PTHR13723/PTHR13723-tree-nodes.yaml "PTN000347317 GO:0004222 IBD: PAINT node PTN000347317 is a speciation node at Unikonts, with 656 leaves in 36 species and 46 subfamilies."]
and for each of the four terms the report records that the seeds all sit in one
branch below the node, whose root is PTN004434555, one step down.

**Seed comparison, item by item, extract against GOA row.** The extract
post-dates three of the four rows, so the lists are not identical:

- GO:0031012 (extract 20260529, GOA row 20260529): 16 seeds in the extract and 16
  in the row's WITH/FROM beside the PANTHER node; the two lists match item for item.
- GO:0004222 (extract 20260828, GOA row 20250412): the extract has 10 seeds, the
  row 9. The extract **adds** UniProtKB:Q9P2N4 (ADAMTS9), which the older row
  predates.
- GO:0006508 (extract 20260828, GOA row 20260529): 13 seeds each, but not the same
  13 — the extract **adds** ZFIN:ZDB-GENE-110223-1 and **drops**
  ZFIN:ZDB-GENE-130530-852, which the row still carries.
- GO:0030198 (extract 20260828, GOA row 20260529): the extract has 16 seeds, the
  row 14; it **adds** MGI:MGI:1916320 and ZFIN:ZDB-GENE-130530-760.

**No PAINT loss blocks any of these terms on this gene's lineage.** The extract
holds one human IRD, PTN002492519 for GO:0031012, and the node report identifies
that node as a single-leaf ADAMTSL1 node, not ADAMTS20:
[source: file:interpro/panther/PTHR13723/PTHR13723-tree-nodes.yaml "PTN002492519 NOT GO:0031012 IRD: PAINT node PTN002492519 is an unclassified node, with 1 leaf in 1 species and 1 subfamily. It stops the term asserted at PTN000347317."]
Its `top_subfamilies` entry is `PTHR13723:SF157`, ADAMTS-LIKE PROTEIN 1, whereas
ADAMTS20 is SF165. Parsing `PTHR13723-tree-nodes.yaml` with a YAML parser gives 59
negated assertions across the whole family tree, of which that one is the only one
on a node whose organism is HUMAN; the other leaf organisms carrying losses are
CIOIN, DAPPU, DROME, STRPU and TRICA, the rest sitting on internal nodes with no
single organism (the papilin and dictyostelid clades among them). No fungal node
appears, and none of these is on ADAMTS20's lineage.

**Family review.** `interpro/panther/PTHR13723/PTHR13723-review.yaml` exists and
is `IN_PROGRESS`; it assesses only two papilin-clade IRD rows (PTN002673087,
PTN002673239) and scopes nothing FAMILY_WIDE, so it cannot conflict with this
review, which removes nothing. `uv run python -m
ai_gene_review.validation.family_gene_crosscheck
interpro/panther/PTHR13723/PTHR13723-review.yaml` reports
`0 conflict(s), 0 to adjudicate`.

## The ISS rows and their donor

All four ISS rows (GO_REF:0000024, assigned by UniProt) name
`UniProtKB:P59511`, mouse Adamts20, in WITH/FROM. Checked in QuickGO on
2027-01-01 (`annotation/search?geneProductId=UniProtKB:P59511&limit=100`, 32
annotations), the donor **does** carry every one of the four terms by IDA, so the
settled repo convention cuts the other way here and each reason says so:

| term | donor row |
|---|---|
| GO:0004222 metalloendopeptidase activity | IDA PMID:12562771 (MGI); IDA PMID:18454205 (UniProt); IDA PMID:37169079 (UniProt) |
| GO:0030167 proteoglycan catabolic process | IDA PMID:18454205 (UniProt) |
| GO:0060271 cilium assembly | IDA PMID:30814516 (UniProt) |
| GO:0070285 pigment cell development | IDA PMID:18454205 (UniProt) |

Assigners were read off the `assignedBy` field of each donor row, not inferred.
ISO (ECO:0000266) would also fit these four rows on the letter of the codes; they
are left as ISS because nothing is wrong with a curator inference drawn from the
donor's experimental data, and changing the code would not change the claim.

The five GO_REF:0000107 rows (Ensembl Compara) name
`UniProtKB:P59511|ensembl:ENSMUSP00000036330` and are the automated counterpart
of the same transfer. Note that GO:0004175 endopeptidase activity reaches the
human entry only by that route, and the mouse donor carries GO:0004175 by IDA
from PMID:18454205.

## Comparator: human ADAMTS9 (Q9P2N4)

Queried in QuickGO on 2027-01-01 (35 annotations). Relevant for two decisions:

- ADAMTS9 carries `involved_in GO:0060271` by **IDA** from PMID:30814516 and
  `located_in GO:0098832` peri-centrosomal recycling endosome by IDA from the same
  paper, while its cilium row (GO:0005929) is only IEA from GO_REF:0000044 — the
  same shape as ADAMTS20's. So GO's own curation of this paper resolved the
  compartment for ADAMTS9 and left it at the keyword level for ADAMTS20, which is
  consistent with the paper: the vesicle characterisation was done on ADAMTS9 only.
- Neither human ADAMTS9 nor human ADAMTS20 carries `GO:0006509` membrane protein
  ectodomain proteolysis, although PMID:37169079 maps an ADAMTS9 cleavage site in
  the MT1-MMP ectodomain. UniProt curated that paper onto ADAMTS9 and mouse
  Adamts20 as `GO:0004222` IDA and added no process row. That is a curator reading
  the paper and declining the process term, which is why no NEW row is proposed
  for MT1-MMP shedding here.

## Open questions recorded in the review

- What is the ADAMTS20 (or ADAMTS9) substrate whose cleavage ciliary vesicle
  growth needs? MT1-MMP is excluded by the knockdown experiment above.
- Has human ADAMTS20 protein ever been shown to be catalytically active? Every
  activity measurement in the literature read here used either the mouse protein
  or a construct whose species the source does not state.
- Should the `located_in GO:0005929` row be refined to a periciliary compartment?
  `GO:0020016` ciliary pocket exists, but it is a `part_of` descendant of
  `GO:0005929` and the repository's flat redundancy rule bars adding a descendant
  of a term the gene already carries, so the question is recorded rather than acted on.
- GO has no term for single-site proteoglycan *processing* as distinct from
  catabolism; versican cleavage at one bond is annotated to
  `GO:0030167 proteoglycan catabolic process` for want of anything better.

## The one contestable verdict: GO:0005576 TOO_GENERAL

`GO:0005576` is in the is_a/part_of ancestor closure of `GO:0031012`, which this
review accepts on two rows, and `is_active_in` (the IBA matrix row's qualifier)
entails `located_in`, so the broad term is entailed and the 2026-11-14 ruling's
imprecise-on-its-own test is met. The same verdict with the same argument is in
`genes/human/KERA`, which was read before writing this.

The corpus does not agree with itself about this pair, and the counts are given in
the row's reason so the verdict is not presented as settled practice. Counted with
a YAML parser (not grep) over all 16782 `*-ai-review.yaml` files under `genes/` on
2027-01-01, reviews that carry both `GO:0031012` and `GO:0005576` give their
`GO:0005576` rows: 1649 ACCEPT, 109 KEEP_AS_NON_CORE, 97 MODIFY, 57 TOO_GENERAL,
14 UNDECIDED, 1 MARK_AS_OVER_ANNOTATED (1927 rows in total). So ACCEPT is the
majority practice by a wide margin. The merge dates of those rows were not
checked, so nothing is asserted here about how many predate the ruling. A reviewer
who prefers ACCEPT on corpus-consistency grounds would not be contradicting any
evidence in this file; the claim itself is not in dispute either way.

## Curation gaps (not knowledge gaps)

- No GO-CAM model contains ADAMTS20: `grep -i "P59510\|ADAMTS20" gocams/index.tsv`
  returns nothing.
- MT1-MMP (MMP14, UniProtKB:P50281) is an established substrate of this protease
  pair and is recorded nowhere in GO as such; GO's mechanism for a substrate lives
  on the enzyme as `has input`, which needs a GO-CAM activity rather than a GAF row.
- The mouse donor P59511 has no experimental cellular-component row for the cilium
  either, although the same paper stained mouse NIH-3T3 cells; its GO:0005929 row
  is IEA from GO_REF:0000044, like the human one.

## Affinage record: assessment

The record is broadly accurate and its citations resolve to the right papers
(each PMID was checked by title, not just by resolving). Two defects are filed
against it, and both are in the review as structured `source_defects`:

1. `dated_findings`, the 2023 row: it states that ADAMTS20 cleaves MT1-MMP "at
   the Tyr314-Gly315 bond … and at a second site in the hemopexin domain". The
   cited paper says the ADAMTS20 site is unknown and attributes the hemopexin-domain
   site to ADAMTS9 (both quoted above). The Tyr314-Gly315 bond is ADAMTS9's mapped
   site, inferred for ADAMTS20 from fragment size only.
2. `localization`: the mechanism profile grounds ADAMTS20 at
   `GO:0005886 plasma membrane`. The protein has a cleaved signal peptide and no
   transmembrane segment anywhere in its UniProt feature table, UniProt places it
   in extracellular space/matrix and at the cilium, and the "retained near the cell
   surface" result in the subfamily is ADAMTS9's and is about matrix/cell-surface
   retention rather than residence in the membrane.

Two other items were checked and are *not* defects: the 7-fold melanoblast
apoptosis figure (8.4% vs 1.2%, confirmed above), and the attribution of the
versican V1 Glu441-Ala442 and aggrecan Glu1771-Ala1772 cleavages to ADAMTS9
rather than ADAMTS20, which the record states correctly. Its Reactome grounding
could not be checked (see above) and is not asserted to be wrong.

## Environment limits

`rest.uniprot.org`, `current.geneontology.org`, `data.pantherdb.org`,
`reactome.org` and `semanticsql.berkeleybop.io` are unreachable here. Ancestry was
taken from QuickGO (`ontology/go/terms/GO%3Annnnnnn/ancestors?relations=is_a,part_of`)
on 2027-01-01 and not from OLS or from `cache/go/terms.csv`, which is stale in
this checkout. The two ancestry facts the verdicts turn on:
`GO:0005576` is in the is_a/part_of ancestor closure of `GO:0031012` (which
QuickGO returns as GO:0005575, GO:0005576, GO:0030312, GO:0031012, GO:0110165),
and `GO:0004222` has `GO:0004175`, `GO:0008233` and `GO:0008237` among its
ancestors (full closure: GO:0003674, GO:0003824, GO:0004175, GO:0004222,
GO:0008233, GO:0008237, GO:0016787, GO:0140096). `GO:0006508` is **not** in the
ancestor closure of `GO:0030167` (GO:0006029, GO:0006516, GO:0008150, GO:0008152,
GO:0009056, GO:0009057, GO:0009100, GO:0009987, GO:0019538, GO:0030163,
GO:0030167, GO:0043170, GO:0044238, GO:1901135, GO:1901136), so the proteoglycan
term does not make the proteolysis rows redundant.
