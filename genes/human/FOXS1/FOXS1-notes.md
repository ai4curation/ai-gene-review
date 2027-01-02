# FOXS1 (O43638) — research notes

Human forkhead box protein S1, 330 aa, 35,434 Da (read off the SQ line of
`FOXS1-uniprot.txt`: `SEQUENCE   330 AA;  35434 MW;`). Single Fork-head DNA-binding
domain at 17–108 (ProRule PRU00089), two MobiDB-lite disordered regions (111–157,
179–200), no transmembrane segment, no signal peptide, no catalytic residues of any
kind. Gene symbol history: FKHL18 / FREAC-10 / FREAC10; UniProt alternative names
`Forkhead-like 18 protein` and `Forkhead-related transcription factor 10`. PANTHER
places it in family PTHR11829 (Forkhead box domain-containing protein), subfamily
PTHR11829:SF370 FORKHEAD BOX PROTEIN S1. `FKHL18` is intronless
[source: PMID:38280429 "The FKHL18 gene (FOXS1 protein) only has one exon and no introns"].

## The shape of the annotation problem

`FOXS1-goa.tsv` holds **23 rows over 14 distinct terms, and not one experimental row**
(counts from `python csv.DictReader` over the gene's own `FOXS1-goa.tsv`, 2026-12-31):
IBA 6, IEA 10, ISS 4, ISA 2, TAS 1; by aspect, MF 10, BP 9, CC 4. No ND row, no
Reactome row, no GO-CAM, no `GO:0005515` protein-binding row, and no byte-identical
duplicate pair. Broken down by reference: GO_REF:0000033 (PAINT) 6, GO_REF:0000107
(Ensembl Compara) 6, GO_REF:0000024 (UniProt ISS) 4, GO_REF:0000002 (InterPro2GO) 3,
GO_REF:0000113 (TFClass) 2, GO_REF:0000120 (combined UniProt IEA) 1, PMID:9325056 1.

Two sources carry almost all of it:

1. **The mouse orthologue.** Ten of the 23 rows — the six Ensembl GO_REF:0000107 rows
   and the four UniProt GO_REF:0000024 ISS rows — have `UniProtKB:Q61574` in WITH/FROM
   (the Ensembl rows add `ensembl:ENSMUSP00000096806`). Q61574 is mouse Foxs1, 329 aa
   (EBI Proteins API, 2026-12-31), and ENSMUSP00000096806 is that same entry's own
   Ensembl protein (`protein sequence ID: ENSMUSP00000096806.3` under
   `ENSMUST00000099200.3` in Q61574's cross-references) — one donor under two
   identifiers, not two donors. Those ten rows cover seven distinct terms
   (GO:0000122, GO:0000978, GO:0001227, GO:0001568, GO:0003677, GO:0005634,
   GO:0006357), and **every one of the mouse orthologue's experimental annotations for
   those seven terms comes from one 2008 paper, PMID:18288644** (QuickGO for
   `geneProductId=UniProtKB:Q61574`, 2026-12-31, 19 annotation rows: GO:0000978 IDA and
   GO:0001227 IDA and GO:0000122 IDA all assignedBy NTNU_SB dated 20161005; GO:0003677
   IDA and GO:0005634 IDA assignedBy UniProt dated 20091016; GO:0001568 IMP assignedBy
   UniProt dated 20091127; GO:0006357 IDA assignedBy UniProt dated 20251119). So the
   human entry's apparent breadth across repression, DNA binding, nucleus and blood
   vessel development rests on a single mouse publication. That is the single most
   important fact about this gene's annotation state.
2. **The forkhead family node.** All six IBA rows come from one PAINT node,
   `PANTHER:PTN000930906`, placed at `taxon:33154` (Opisthokonta — NCBI taxonomy, rank
   clade), i.e. at the root of the whole forkhead family. Deep placement is normal for
   PAINT and is not by itself an objection; it does mean these six rows are family-wide
   claims and say nothing FOXS1-specific.

The remaining rows: three InterPro2GO rows off the Fork-head signatures
(IPR001766, IPR018122, IPR030456), two TFClass ISA rows from NTNU_SB on
`tfclass:3.3.1`, and one TAS row from the 1997 cloning paper. None of the three
InterPro signatures is FoxS-specific. The entry does match one that is, IPR047364
(InterPro API name "Forkhead box protein S1, Forkhead domain", short name FH_FOXS1), but
the InterPro API returns `go_terms: None` for it, so no InterPro2GO mapping exists for it
and it produced no row. Every electronic claim on this entry is therefore either
family-level or mouse-derived; nothing automated distinguishes FOXS1 from its paralogues.

## PAINT extract cross-check (no network needed)

`interpro/panther/PTHR11829/PTHR11829-paint.tsv` exists, so it is the real seed export
(not the small `PTHR11829-entries.csv` representative subset). Comparing each IBA row's
WITH/FROM against the extract's `seeds` column item by item:

| term | node | GOA date | PAINT date | difference |
|---|---|---|---|---|
| GO:0000978 | PTN000930906 | 20250411 | 20250411 | none (GOA adds the node id itself) |
| GO:0005634 | PTN000930906 | 20260528 | 20260528 | none (GOA adds the node id itself) |
| GO:0009653 | PTN000930906 | 20251218 | 20251218 | none (GOA adds the node id itself) |
| GO:0030154 | PTN000930906 | 20251218 | 20251218 | none (GOA adds the node id itself) |
| GO:0000981 | PTN000930906 | 20251218 | 20260828 | extract **post-dates** the row and **drops RGD:621723** |
| GO:0006357 | PTN000930906 | 20260528 | 20260828 | extract **post-dates** the row and **drops RGD:621723** |

RGD:621723 is rat *Foxe1* (resolved from the EBI Proteins API: rat `Foxe1` entries
A0ACM8Q1Y2 and A6IJB5 both carry RGD cross-reference `621723`; `rest.rgd.mcw.edu` is
blocked here and NCBI eutils returns nothing for a bare RGD id). Nothing is added by the
extract on any node. **No seed list "matches exactly"** on the two rows above: the newer
extract has one fewer seed than each.

PAINT losses: the extract records two IRD (negated) rows, both at `PTN000930897` with
`taxon:4751` (Fungi, rank kingdom), for GO:0009653 and GO:0030154. Those are losses on a
fungal branch. The extract records **no loss on any mammalian branch** for any of the six
terms, so PAINT has not pruned the human lineage here. I could not read where
PTN000930897 sits relative to PTN000930906: `data.pantherdb.org` is blocked, so
`just phylo` could not be run and there is no `FOXS1-phylo.yaml`.

There is **no `PTHR11829-review.yaml`** in the repository, so the FAMILY_GENE_DISAGREEMENT
cross-check has nothing to run against; no verdict here can conflict with a family review.

Seeds resolved for the record (EBI Proteins API MGI/RGD cross-references, 2026-12-31):
MGI:95546 = mouse **Foxs1 itself** (Q61574's own MGI id), MGI:1096329 Foxi1,
MGI:1298228 Foxq1, MGI:1347463 Foxd1, MGI:1347466 Foxc1, MGI:1347467 Foxd4,
MGI:1347469 Foxl1, MGI:1347473 Foxd3, MGI:1347476 Foxa2, MGI:1347477 Foxa3,
MGI:1347481 Foxc2, MGI:1349428 Foxl2, MGI:1353500 Foxe1, MGI:1353569 Foxe3,
MGI:1927549 Foxb1, RGD:2807 Foxa1, RGD:2808 Foxa2, RGD:2809 Foxa3, RGD:621723 Foxe1.
MGI:1347472 and MGI:3511278 did not resolve by the routes reachable here (eutils returns
loose multi-gene hits for them and `www.alliancegenome.org` is refused), so I have left
them unidentified rather than guess.

**The sharpest thing in that seed table**: `MGI:MGI:95546` — the mouse orthologue — is
among the seeds of four IBA rows (GO:0005634, GO:0006357, GO:0000981, GO:0000978) and is
**absent** from the seeds of the two broad developmental rows (GO:0009653, GO:0030154).
Per CLAUDE.md a target's own (here its orthologue's) experimental annotation appearing in
WITH/FROM is expected and is a marker of experimental grounding, never circularity. The
asymmetry is the useful part: those four claims — three transcription-related and one
cellular-component (`GO:0005634` nucleus) — are grounded in part on Foxs1's own mouse data,
and the two developmental claims are not grounded on Foxs1 at all.

## What the literature actually shows

### The only GOA-cited publication (human, 1997)

PMID:9325056 is the cloning paper and is abstract-only in the cache. It reports the map
position, the sequence and an expression survey, and is the sole basis of the TAS row for
GO:0003700. Two things matter.

- Its transcription-factor statement is **at family level, not about FREAC-10**:
  the abstract's opening is about the forkhead gene family as a class of winged-helix
  DNA-binding proteins, and the paper describes freac-10 as a new member
  [source: PMID:9325056 "Here we describe a new human forkhead gene called freac-10 (HGMW-approved symbol FKHL 18)"].
  No DNA-binding assay, no reporter assay and no transcription experiment on
  FREAC-10 itself appears in the abstract. A TAS needs only an author statement, so the
  row is not defective — but it is exactly the paralogue-transfer trap this gene invites,
  and it should not be read as gene-specific evidence.
- Its expression datum is still the best old clue to the biology
  [source: PMID:9325056 "Hybridization to a panel consisting of RNA derived from 50 different tissues shows that freac-10 is transcribed predominantly in the aorta, thus having a unique expression pattern compared with other forkhead genes"].
  Note that HPA, via the UniProt cross-reference line, calls the gene tissue-enriched in
  blood instead; the two surveys do not agree and neither was repeated here.

### Mouse: the one paper the propagated rows rest on (PMID:18288644)

Abstract-only in the cache (`full_text_available: false`, checked by grep). Mouse, in vivo
plus a transcription assay whose cell system the abstract does not name.

- Expression: [source: PMID:18288644 "We found Fkhl18 expression in periendothelial cells of the developing mouse fetal testis"].
- Knockout: [source: PMID:18288644 "Although KO mice developed normally and were fertile in both sexes, we frequently noticed unusual blood accumulation in the fetal testis"]
  and [source: PMID:18288644 "Electron microscopic analysis demonstrated frequent gaps, measuring 100-400 nm, in endothelial cells of blood vessels"],
  attributed to [source: PMID:18288644 "These gaps probably represented ectopic apoptosis of testicular periendothelial cells, identified by caspase-3 expression, in KO fetuses"].
  Note what the phenotype is **not**: [source: PMID:18288644 "No apoptosis of endothelial cells was noted"].
- Transcription: [source: PMID:18288644 "Fkhl18 suppressed the transcriptional activity of FoxO3a and FoxO4"].

That last sentence is the whole experimental basis of GO:0001227, GO:0000978,
GO:0000122, GO:0006357 and GO:0003677 on the mouse entry, and hence of the human
projections. Read it carefully: the assay measured **the transcriptional activity of two
other forkhead proteins**, not transcription from their genes' promoters. UniProt's
FUNCTION line reads it the other way —
[source: file:human/FOXS1/FOXS1-uniprot.txt "Transcriptional repressor that suppresses transcription from the FASLG, FOXO3 and FOXO4 promoters"]
— which turns FoxO3a and FoxO4 into promoters. The FASLG half is consistent with the
abstract's closing reasoning about Fas ligand; the FOXO3/FOXO4 half is not something the
abstract supports. Because only the abstract was available I filed this as a SUSPECTED
defect with `requested_change: CHECK`, not a correction: the full text may well contain
*FOXO3* and *FOXO4* promoter reporters. Also note that UniProt tags the entire human
FUNCTION line `{ECO:0000250}` — By similarity — so UniProt itself asserts no experimental
human function.

### Human: direct evidence, at last (PMID:40990096, 2025)

Full text cached. Primary human valvular interstitial cells (VICs) from calcific aortic
valve disease patients, plus `Apoe−/−Foxs1−/−` mice. This is the first gene-specific,
human, direct evidence of FOXS1 on chromatin:

- ChIP-seq on FOXS1 in human VICs
  [source: PMID:40990096 "we conducted ChIP-seq targeting FOXS1 in VICs. Overall, FOXS1-bound sites included promoters (27.76%), distal intergenic (28.43%), intron (35.53%), and exons (5.99%"].
- A mapped, mutated binding site at a target promoter
  [source: PMID:40990096 "Then we performed DNA sequence alignment to identify the BSCL2 promoter sites that FOXS1 might bind (see Supplementary material online, Figure S16A) and carried out site-directed mutagenesis on the binding region, which is near the transcription start site (TSS)"]
  and [source: PMID:40990096 "A dual-luciferase reporter assay confirmed the binding of FOXS1 to the BSCL2 promoter"].
- Repression, in both perturbation directions plus the mouse knockout
  [source: PMID:40990096 "silencing BSCL2 significantly reversed the increase in PPARγ, LXRα, ABCA1, and ABCG1 and the decrease in NLRP3, ALP, and RUNX2 caused by FOXS1 silencing"].
  In `Foxs1−/−` mouse valves Bscl2 and Pparγ rise.
- Differentiation, both directions in human cells
  [source: PMID:40990096 "The results showed that FOXS1 silencing counteracted the increased ALP and RUNX2 (Figure 2A), calcium deposition, and ALP level (Figure 2B) derived by oxLDL induction. Conversely, the overexpression of FOXS1 yielded contrasting effects (Figure 2C and D)"].

**One sentence in this paper is easy to misread and I did not use it as evidence**:
"The FOXS1 peak-related genes significantly enriched in the DNA-binding transcription
repressor activity (Figure 7B)". That is a GO enrichment over the **genes near FOXS1
peaks**, i.e. a statement about FOXS1's targets, not about FOXS1's own molecular function.
It must not be cited for GO:0001227.

### Human: nuclear localisation by immunohistochemistry (PMID:39864590, 2025)

Full text cached. 130 colorectal carcinoma and 8 normal colonic mucosa samples stained for
FOXS1 protein: [source: PMID:39864590 "FOXS1 protein exhibited predominant localization in the nuclei and cytoplasm of these tissues"].
This is the only direct human localisation datum I found, and it reports a cytoplasmic
pool as well as a nuclear one. No human cytoplasm row exists in GOA and
`projects/CYTOPLASM.md` forbids proposing one, so this stays in the notes.

The same paper is the source of the non-transcriptional claim: FOXS1 co-immunoprecipitates
with TGFBI and [source: PMID:39864590 "Here, our findings demonstrate that FOXS1 interacts with TGFBI and facilitates its interaction with LAMP2A"],
routing TGFBI into chaperone-mediated-autophagy-like lysosomal degradation. If true this is
a molecular adaptor activity (GO:0060090) for a forkhead transcription factor, which would
be remarkable. I did **not** propose it, for a reason that is about the evidence rather
than about the surprise: every Co-IP and colocalisation result behind it was obtained in
FOXS1-**overexpressing** CRC cells (pCMV6-Entry FOXS1), from one laboratory, with no
endogenous-protein experiment and no mapped interaction surface. It is a strong lead and a
good experiment to ask for, not an annotation.

### Human and mouse: the TGF-β1/myofibroblast axis

- PMID:38280429 (full text; **human** LX2 hepatic stellate cells, CRISPR knockout):
  [source: PMID:38280429 "we performed RNA-seq of the FOXS1 KO and scrambled control LX2 HSCs treated with 5 ng/uL TGFβ or vehicle for 24 h"]
  and
  [source: PMID:38280429 "The RNA-seq data suggests a perturbed transcriptional profile associated with TGFβ-FOXS1 signaling and suggests that over 400 genes may be regulated by this signaling axis"].
  A knockout transcriptome is a downstream readout, not evidence of direct occupancy, but
  it does show FOXS1 shaping gene expression in human cells.
- PMID:40774386 (full text; **species split, and worth stating precisely**): FOXS1 was
  identified as a TGF-β1 target in primary **human** white-adipose-tissue adipocyte stem
  cells, but every gain- and loss-of-function experiment was done in **mouse** 10T1/2
  fibroblasts, and the overexpressed construct's species is not stated — the cDNA "was
  cloned from a gBlock (IDT)". Its most informative result for GO purposes is a reporter
  assay: [source: PMID:40774386 "Cotransfection with FOXS1 alone did not markedly change Acta2 or Tagln promoter activity relative to an empty vector control"]
  while [source: PMID:40774386 "Cotransfection of FOXS1 with SRF increased Acta2 and Tagln promoter activity relative to SRF alone"],
  and cotransfection with SMAD3/4 partially blunted *Tagln*. FOXS1 by itself activated
  neither promoter.

Taken with the mouse FoxO result, a pattern emerges that I think is the real story of this
protein's molecular function: **most of FOXS1's documented transcriptional output is
modulation of what other transcription factors do** (suppressing FoxO3a/FoxO4 activity,
potentiating SRF, blunting SMAD3/4 on *Tagln*), and the single clean case of FOXS1 acting
on a promoter in its own right — BSCL2 — is repression. That is why the direction-neutral
`GO:0000981` and `GO:0006357` rows should stay, rather than being collapsed into the
repressor terms: the gene has a documented non-repressive arm, even if each leg of it is
cooperative rather than autonomous.

### The cancer literature contradicts itself, in the same tumour type

Not "context-dependent" hand-waving — two directly opposed reports:

- Gastric cancer, FOXS1 is **down** and anti-tumour: PMID:30500980 reports expression
  decreased in gastric cancer tissue and overexpression suppressing proliferation,
  metastasis and EMT with reduced β-catenin.
- Gastric cancer, FOXS1 is **up** and pro-tumour: PMID:30918291 reports upregulation
  frequently detected in gastric cancer tissue, correlating with aggressive phenotype and
  poor prognosis, with knockdown suppressing proliferation and forced expression
  accelerating tumour growth and EMT.

Colorectal cancer splits the same way: tumour suppressor, downregulated by promoter
methylation (PMID:39864590) against tumour promoter via CXCL8 (PMID:35898871). Prostate
cancer (PMID:37890593, FOXS1 binds GLI1 and blocks its ubiquitination), glioma
(PMID:34256854), renal fibrosis (PMID:39709913) and liver fibrosis (PMID:42246553) are
single-report findings. Note also the loop between PMID:30918291 (GLI1 binds the FOXS1
promoter and **represses** FOXS1) and PMID:37890593 (FOXS1 binds and **stabilises** GLI1),
and the opposite signs on FoxO: mouse Fkhl18 suppresses FoxO3a transcriptional activity
(PMID:18288644) while human FOXS1 overexpression promotes FOXO3a nuclear translocation and
downstream autophagy-gene transcription (PMID:39864590).

Mouse knockout phenotypes outside the vasculature are mild and behavioural/metabolic
(PMID:15964817: better rotarod performance, lower weight gain on a high-fat diet, raised
*Ucp1* mRNA; MGI annotates GO:0040018 and GO:0050885 by IMP from it on Q61574, and neither
is projected to human). PMID:17309606 is an **expression-marker** study — Foxs1 marks early
sensory-neuron precursors in mouse and is mutually exclusive with Sox10 — with no
perturbation, so it supports no process annotation.

## Verdicts and why (summary; the file carries the argument)

The MF/BP/CC ladders resolve cleanly and the shape matches the repo's other forkhead
review, `genes/human/FOXG1`, which marks GO:0003677, GO:0003700, GO:0043565 and GO:0006355
TOO_GENERAL and accepts the two TFClass ISA rows, the nucleus rows and the GO:0006357 IBA.

- **ACCEPT, core**: GO:0001227 (1 row), GO:0000978 (2 rows), GO:0000122 (1 row) — now
  carried by direct human evidence from PMID:40990096, not just the mouse projection.
- **ACCEPT**: GO:0000981 (2 rows), GO:0006357 (3 rows) — direction-neutral and not
  redundant, because of the non-repressive arm above; GO:0005634 (3 rows) and GO:0000785
  (1 row) — human IHC and human ChIP-seq respectively. Checked in QuickGO that chromatin
  is **not** an is_a/part_of descendant of nucleus (its closure runs through GO:0005694
  chromosome and GO:0043232, and does not contain GO:0005634), so the pair is not a
  forbidden ancestor/descendant pair and both may sit in `core_functions.locations`.
- **TOO_GENERAL**: GO:0003700 (2 rows), GO:0003677 (2 rows), GO:0043565 (1 row),
  GO:0006355 (1 row). Each is an is_a ancestor, per QuickGO, of a term asserted on the
  gene: GO:0003700 of both GO:0000981 and GO:0001227; GO:0003677 and GO:0043565 of
  GO:0000978; GO:0006355 of GO:0006357 and GO:0000122.
- **KEEP_AS_NON_CORE**: GO:0001568 (2 rows), GO:0009653 (1 row), GO:0030154 (1 row).
  All true, all peripheral, none with an asserted descendant on the gene — and
  specifically **GO:0001568 blood vessel development is not an is_a/part_of descendant of
  GO:0009653 anatomical structure morphogenesis**: QuickGO gives GO:0001568 ten ancestors
  (GO:0001944, GO:0007275, GO:0008150, GO:0032501, GO:0032502, GO:0048731, GO:0048856,
  GO:0072359, GO:0160108 and itself) and GO:0009653 is not among them. So TOO_GENERAL is
  unavailable for GO:0009653 and KEEP_AS_NON_CORE is the right action, per the batch-3
  rule.
- **No NEW rows, and no REMOVE.** Nothing in GOA is false. The two candidate NEW
  annotations both failed their own test: molecular adaptor activity (GO:0060090) rests on
  overexpression Co-IPs from one laboratory, and an osteoblast-differentiation term would
  sit four steps downstream of what FOXS1 actually does (FOXS1 ⊣ BSCL2 → PPARγ/LXRα →
  ABCA1/ABCG1 → cholesterol → NLRP3 → osteogenic programme), in cells that are valvular
  interstitial cells rather than osteoblasts. Both are in `suggested_questions` and
  `suggested_experiments` instead.

## Curation gaps (not knowledge gaps)

- The mouse orthologue Q61574 has no `GO:0000785` chromatin annotation and no
  `GO:0009653`/`GO:0030154` row of its own, so the human chromatin claim comes only from
  TFClass and the two developmental claims only from the family node.
- Nothing from the 2022–2026 human FOXS1 literature has reached GOA: the human entry still
  cites exactly one publication (PMID:9325056, 1997), and PMID:40990096's human ChIP-seq,
  reporter assay and knockdown/overexpression series are uncurated. Per the batch policy
  this review cites them on the existing rows rather than adding duplicate NEW rows.
- `data.pantherdb.org` is blocked, so no `FOXS1-phylo.yaml` exists and the
  `missing_tree_evidence` machinery could not be exercised; it is not needed here because
  no IBA row is overruled.

## Provider record (Affinage)

`FOXS1-deep-research-affinage.md` is accurate about the gene's identity — the accession
O43638 is FOXS1's — and all 16 of its PMIDs resolve to genuine FOXS1 papers whose titles
match what it says about them (checked one by one against the cached `publications/`
headers). Its narrative is a fair, dense summary. Three things are wrong or misleading and
only the first is a GO-grounding error worth filing:

1. Its `molecular_activity` list includes `GO:0140096 catalytic activity, acting on a
   protein`. Nothing in the cited literature shows FOXS1 catalysing anything. The two
   papers that could have motivated it show the opposite kind of thing: PMID:37890593 has
   FOXS1 **blocking** Gli1 ubiquitination, and PMID:39864590 has it **facilitating** a
   TGFBI–LAMP2A interaction. Filed as a WRONG_STATEMENT / DELETE_VALUE defect against
   AFFINAGE, slot `molecular_activity`. Its `GO:0060090 molecular adaptor activity` entry,
   by contrast, is a defensible reading of PMID:39864590 and I left it alone even though I
   declined to annotate it.
2. Its `pathway (Reactome)` field lists four Reactome **top-level superpathways**
   (Signal Transduction, Developmental Biology, Autophagy, Disease). FOXS1 has no Reactome
   row in GOA at all, and none of the three of those four that are cached in `reactome/`
   mentions FOXS1 (R-HSA-1643685 is not cached). These are not false so much as empty, and
   top-level summaries name few genes, so I did not file a defect.
3. Its narrative says FOXS1's "activity is constrained by upstream repressors including
   GLI1, miR-125a-5p, and NFKB1 [PMID:30918291]". That paper constrains FOXS1
   **expression** (promoter binding, and translational repression via the 3′UTR), not its
   activity. A wording slip, recorded in `reference_review` rather than filed.

It also presents the PMID:40774386 result without saying that the functional work was in
mouse 10T1/2 cells while only the TGF-β1-target finding was in human cells, and it reports
both the gastric-cancer tumour-suppressor and the gastric-cancer tumour-promoter papers
without noting that they contradict each other in the same tissue. Those are granularity
limits of a summary, not errors, and I have not filed them as defects.
