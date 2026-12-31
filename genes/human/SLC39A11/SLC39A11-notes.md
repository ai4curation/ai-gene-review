# SLC39A11 (ZIP11, Q8N1S5) — research notes

Human gene with **no positive experimental GO annotation**: all 26 GOA rows are
non-experimental. Breakdown by reference, counted in `SLC39A11-goa.tsv`:

| reference | code | rows |
|---|---|---|
| GO_REF:0000033 (PAINT node PTN008510931) | IBA | 4 |
| GO_REF:0000024 (UniProt ISS from mouse) | ISS | 10 |
| GO_REF:0000120 (UniProt combined IEA) | IEA | 5 |
| GO_REF:0000002 (InterPro2GO, IPR003689) | IEA | 4 |
| GO_REF:0000107 (Ensembl Compara projection) | IEA | 2 |
| GO_REF:0000108 (GOC MF-to-BP inference) | IEA | 1 |
| **total** | | **26** |

Rows per term: GO:0005385 ×3, GO:0005375 ×2, GO:0046873 ×1, GO:0030001 ×1,
GO:0055085 ×1, GO:0035434 ×1, GO:0071578 ×2, GO:0016020 ×1, GO:0005634 ×3,
GO:0005737 ×3, GO:0005794 ×4, GO:0005886 ×4 (3+2+1+1+1+1+2+1+3+3+4+4 = 26).

## Protein

Read off the entry's own `SLC39A11-uniprot.txt`: **342 aa, 35,396 Da** (SQ line),
seven predicted helical transmembrane segments (12-32, 44-64, 72-92, 194-214,
263-285, 290-307, 322-342), all `ECO:0000255` predictions. ZIP transporter
(TC 2.A.5) family, Pfam PF02535 Zip, InterPro IPR003689, PANTHER PTHR11040 /
PTHR11040:SF211 "ZINC TRANSPORTER ZIP11"; the sole member of the **GufA
subfamily** of ZIPs [source: PMID:23643525 "Bioinformatics analysis of the distribution and evolutionary relationships of different ZIP members in eukaryotes and prokaryotes indicated that Zip11, the sole member of gufA subfamily, is an ancient ZIP family member"].

Two UniProt isoforms. `VSP_028976` removes residues **144..150** in isoform 2;
compared against the feature table's own TM coordinates, that stretch lies in the
long cytosolic loop between TM3 (72-92) and TM4 (194-214), so isoform 2 removes
no transmembrane segment. Worth noting that **MANE-Select is ENST00000255559.8 /
NP_631916.2, i.e. Q8N1S5-2**, the isoform UniProt does *not* display; no GOA row
carries an `isoform:` qualifier, so every row is on the gene product as a whole.
`VARIANT 111` T->A (rs2466517) is a common polymorphism.

Everything in UniProt's FUNCTION, CATALYTIC ACTIVITY and SUBCELLULAR LOCATION
blocks carries `{ECO:0000250|UniProtKB:Q8BWY7}` — by similarity to the mouse
orthologue. There is no `ECO:0000269` statement anywhere in the entry, and
`PE 1: Evidence at protein level` rests on proteomics, not on function.

## Orthologue and donor check (QuickGO, 2026-12-25)

`UniProtKB:Q8BWY7` = **mouse Slc39a11**, `S39AB_MOUSE`, MGI:MGI:1917056, 342 aa —
the same length as the human protein, verified through the EBI proteins API
(`https://www.ebi.ac.uk/proteins/api/proteins/Q8BWY7`), not assumed. It is the
WITH/FROM donor of all 10 ISS rows, both Ensembl projections, the four CC rows
under GO_REF:0000120, and (as MGI:MGI:1917056) the sole MOD seed of the PAINT
node.

Q8BWY7 carries **21 annotations in total** (QuickGO, exact rows, not
descendant-inclusive), and **does carry every term transferred to human**, each
by an experimental code:

| term | donor code | donor reference | assigned by |
|---|---|---|---|
| GO:0005385 zinc ion transmembrane transporter activity | IDA | PMID:23643525 | UniProt |
| GO:0005375 copper ion transmembrane transporter activity | IDA | PMID:23643525 | UniProt |
| GO:0071578 zinc ion import across plasma membrane | IMP | PMID:23643525 | UniProt |
| GO:0005634 nucleus | IDA | PMID:24089422 | UniProt |
| GO:0005737 cytoplasm | IDA | PMID:24089422 | UniProt |
| GO:0005886 plasma membrane | IDA | PMID:24089422 | UniProt |
| GO:0005794 Golgi apparatus | IDA | **PMID:21702047** | UniProt |

The **assigner was read from QuickGO's `assignedBy` field, not assumed**: every
donor row is UniProt, not MGI. The Golgi donor row rests on a *different* paper
from the other three locations — Kelleher et al. 2012, mouse mammary epithelial
cells — which is why PMID:21702047 is cached and cited here even though neither
GOA nor the Affinage file names it.

Because the donor carries each term, **ISO would also fit these rows**; they are
left as ISS because that is what UniProt's GO_REF:0000024 pipeline emits from the
curated `CC SUBCELLULAR LOCATION` / `CC FUNCTION` statements, and recoding
someone else's pipeline output is not this review's business.

Q8BWY7 carries **no manganese term at all** — not GO:0055071, not GO:0030026, not
GO:0006828, not GO:0071421, not GO:0005384. That is a statement about the whole
21-row list, so it covers descendants as well as the exact terms. This is a
curation gap at MGI/UniProt, given PMID:39114488 (below), and is the reason the
manganese claim enters this review as a NEW ISS row rather than by projection.

The four CC terms (nucleus, cytoplasm, Golgi apparatus, plasma membrane) each
appear **twice** as ISS rows from Q8BWY7, dated 20150907 and 20230811; QuickGO
returns the same 26 rows, so the duplication is real in GOA and not an artefact
of the cached file. The rows are not byte-identical (the DATE column differs) and
one transfer per re-stamp of the donor statement is ordinary UniProt pipeline
behaviour, so the pairs are **collapsed in the reasons rather than filed as a
duplicate-assertion defect**.

## PAINT / IBA

All four IBA rows come from one node, `PANTHER:PTN008510931`, with
`MGI:MGI:1917056` (mouse Slc39a11 itself) as the only MOD seed. `data.pantherdb.org`
is blocked in this environment, so the tree was **not** inspected: no
`SLC39A11-phylo.yaml` exists and none could be generated. No family review exists
under `interpro/panther/PTHR11040/` (the folder holds only
`PTHR11040-entries.csv` and `PTHR11040-metadata.yaml`, and **no `-paint.tsv`**),
so there is no FAMILY_GENE_DISAGREEMENT risk and no PAINT export to compare seed
lists against. `PTHR11040-metadata.yaml` carries `is_llm: true`, `checked: false`
on its description, so it is a lead at best and is not cited as evidence. No IBA
row is overruled in this review, so no tree extract is required.

## Literature

Europe PMC title search `TITLE:(ZIP11 OR SLC39A11)` returns 19 records
(2026-12-25); the primary functional papers are all below. The Affinage file
cites 8 of them and misses PMID:42531133 and PMID:21702047.

### Zinc: the founding mouse work

**PMID:23643525** (Yu et al. 2013, J Nutr Biochem; abstract only, no PMC record).
Murine Zip11. Overexpression of a murine Zip11 plasmid raised cellular zinc and
metallothionein; knockdown lowered them [source: PMID:23643525 "suggest that Zip11 is a zinc importer"] [source: PMID:23643525 "metallothionein levels decreased when Zip11 was knocked down"].
Also the MRE/MTF-1 promoter work: **MTF-1 regulates *Zip11's* transcription**, in
that direction and no other [source: PMID:23643525 "metal-responsive transcription factor-1 (MTF-1) was shown to be involved in this process"]. This paper is the
sole source of every zinc and copper annotation on the mouse entry, and hence of
every zinc and copper annotation on the human entry. Its copper result is not in
the abstract; it is described second-hand by PMID:35898402 as hedged (below).

**PMID:24089422** (Martin et al. 2013, J Nutr; abstract only). Mouse
gastrointestinal tract, immunohistochemistry: "There is a robust abundance of
ZIP11 in the nuclei of cells of both stomach and colon" and "a marked ZIP11
abundance within the cytoplasm of the colonic epithelial cells". Dietary zinc
restriction lowered gastric Zip11 mRNA and protein but not colonic. This is the
IDA source for the mouse nucleus, cytoplasm **and plasma membrane** rows; the
plasma-membrane call is not visible in the abstract, so the curator read the full
text and is deferred to.

**PMID:21702047** (Kelleher et al. 2012, J Cell Physiol; full text cached).
Mouse. Confocal in cultured **mouse** HC11 mammary epithelial cells:
"Zip7 and Zip11 were co-localized with the Golgi apparatus marker, p58." This,
not PMID:24089422, is the IDA behind the mouse (and so the human) Golgi row.

### Zinc: the human cell work

**PMID:35898402** (Olea-Flores et al. 2022, Front Cell Dev Biol; **full text
cached**). HeLa cervical carcinoma cells, i.e. human. The strongest human
evidence on this gene:

- Localisation by confocal: "ZIP11 has been proposed to localize in the nuclei and
  Golgi, and confocal microscopy analyses of WT cells shows that ZIP11 is
  primarily located in the perinuclear/nuclear region of the cells and partially
  colocalized with the Golgi marker Golgin-97 vesicles (Figure 2A)." The figure
  legend describes "a perinuclear and cytosolic punctuated pattern".
- Not ER: "we performed confocal microscopy analyses of ZIP11 and the endoplasmic
  reticulum (ER) marker calnexin and detected minimal colocalization between these
  proteins".
- Function by shRNA knockdown + AAS on REAP subcellular fractions: "a significant
  increase in whole cell levels of Zn was observed in the two ZIP11 KD cell lines
  with the metal accumulated primarily in the nuclei", interpreted as impaired
  mobilisation "from the nucleus to the cytosol". Rescue closes the loop:
  "Importantly, the cells expressing ZIP11 also presented a concentration of
  nuclear Zn similar to the levels of control cells."
- Phenotypes: reduced proliferation, Zn-stress sensitivity at 75 µM ZnSO4, impaired
  wound-healing migration and Matrigel invasion, lowered mitochondrial potential,
  raised SA-β-Gal; all rescued by re-expression and exaggerated by overexpression.
  Fraction purity was marker-controlled (tubulin / lamin A/C).
- Note the direction: this is **efflux from the nucleus into the cytosol**, not
  import across the plasma membrane. The paper says so in as many words and also
  concedes it cannot exclude a Golgi contribution.

**PMID:38285610** (Kim et al. 2024, Metallomics; abstract only). Same laboratory,
HeLa. "ZIP11 resides predominately in the nucleus and Golgi apparatus."
Re-introduced SNP-encoding variants into ZIP11-knockdown HeLa cells: some
rescued "Zn levels, proliferation, migration, and invasiveness", while "single
MBS mutations mimicked the traits of KD cells, confirming the transporter's role".
The metal-binding-site residues are **not named in the abstract** and the full
text is not cached, so no residue claim is made anywhere in this review.

**PMID:36388803** (Wang et al. 2022, Ann Transl Med; full text cached). Human
A549 and H1975 lung adenocarcinoma lines: "Knockdown of SLC39A11 inhibited the
proliferation of LUAD cells in A549 and H1975", with apoptosis up and invasion
down. Cancer-cell phenotype only; no metal measured, no localisation. Not used to
support any annotation.

### Manganese, and iron

**PMID:39114488** (Xia et al. 2024, Research; **full text cached**). The decisive
functional paper. `slc39a11` mutant **zebrafish** and global, liver-specific and
intestine-specific `Slc39a11` knockout **mice**, with ICP-MS: "Taken together,
both our zebrafish and mouse data indicate that a loss of SLC39A11 expression
leads to systemic Mn accumulation, suggesting that SLC39A11 plays a key role in
regulating Mn homeostasis under physiological conditions and functions as a
conserved Mn transporter in vertebrates." It is explicit that this is the
*fourth* in-vivo Mn transporter after SLC30A10, SLC39A14 and SLC39A8.

Crucially for the copper and zinc rows: "In contrast, we found no difference
between Slc39a11−/− and control mice with respect to serum or tissue levels of Zn
(Fig. 6J to L), Fe (Fig. 6M to O), Mg (Fig. S6A), Ca (Fig. S6B), or Cu (Fig. S6C)."
So the mouse knockout perturbs **no** copper pool and **no** systemic zinc pool.
That is consistent with the HeLa result (a subcellular redistribution of zinc with
no change in the net quota) and inconsistent with copper being a physiological
substrate.

The only human experiment in the paper is indirect: "compared to control cells,
shSLC39A11-expressing cells had significantly higher levels of senescence" in BJ
human fibroblasts, phenocopied by extracellular Mn and not by Zn. No Mn was
measured in human cells.

**PMID:42531133** (Cui et al. 2026, Cell Rep; **abstract only**, published online
2026-07-30 — after the Affinage run of 2026-06-10, which is why that file does not
have it). "We therefore establish ZIP11 as an ER/Golgi Mn2+ transporter with Fe2+
transport plasticity and as an ER/Golgi-to-cytosol iron transporter"; "its loss
reduces ER/Golgi Mn2+, increases cytosolic Mn2+, and enhances manganese toxicity";
synergy with TMEM165. The abstract names mice for the AAV8 liver-fibrosis
experiment and **does not state the species or cell system of the partitioning
assays**, so no species is asserted for them here. This paper puts the metal
movement at the ER/Golgi membrane, which is where the Golgi rows and the seven TM
segments would predict it.

**PMID:41966325** (Li et al. 2026, J Genet Genomics; abstract only). Mouse liver
and intestine, tissue-specific knock-in and knockout, MCD diet: female-specific
worsening of cholestasis by hepatic overexpression, attenuation by hepatic
knockout, reversed by ovariectomy, "partially involving estrogen signaling and
manganese metabolism". Entirely mouse; no GO claim rests on it.

### Rat

**PMID:41294810** (Aratake et al. 2025, Cells; **full text cached**). **Rat only**
— primary oligodendroglial cultures "prepared from mixed glial cultures obtained
from newborn Wister rats" and the rat CG4 line; nothing human. IL-4 -> phospho-STAT6
-> `Slc39a11` upregulation -> extracellular zinc uptake -> PPARγ -> differentiation;
siRNA against ZIP11 abolished the IL-4 effect. Two things matter for this review:

- It is the only paper that puts ZIP11 at the plasma membrane by imaging: "ZIP11
  was not only found in the cytoplasm and nucleus, but also in the plasma membrane,
  where it colocalized with the OL-specific epitope recognized by the O4 antibody."
- It concedes the prior state of the evidence: "Although ZIP11 has been considered
  as an extracellular zinc importer, there is no staining evidence that ZIP11 is
  localized in the plasma membrane".

Again, STAT6 regulates *ZIP11's transcription*; ZIP11 is the target, not a
transcription regulator.

### Association-only literature (not cited in the review)

PMID:33631610 (ZIP4/ZIP11/ZnT1/ZnT6 expression and prognosis in pancreatic
cancer), PMID:30122198 (SLC39A11 polymorphisms and chronic gastritis in a Korean
cohort), PMID:25900876 (ZIP11 and bladder cancer risk from GWAS/TCGA),
PMID:25921144 (ZIP expression profile in gliomas). Expression correlations and
risk alleles; none establishes a molecular function or a location.

## Comparator check for the proposed terms (QuickGO, 2026-12-25, human)

Run by term id, and both queries return positives, so neither negative-by-malformed-query
trap applies.

- `GO:0006882` intracellular zinc ion homeostasis: **79 annotations** on human gene
  products (exact term; also 79 descendant-inclusive, since the term has no
  descendants). The cohort is exactly the right comparator class — the ZIP and ZnT
  transporters and the metallothioneins: SLC39A14 (IDA), SLC39A6 (IDA), SLC39A4
  (ISS, IEA), SLC30A9 (IMP, IBA), SLC30A10 (IDA, IMP, IBA), SLC30A5/7/8, TMC6 and
  TMC8 (IDA), MT1A-MT4 (IBA). A zinc transporter that sets the zinc level of a
  compartment is conventionally given this term, and SLC39A11 is absent from it.
- `GO:0055071` manganese ion homeostasis: **3 annotations** (exact term), 11
  descendant-inclusive, on just two genes — SLC30A10 (IEA) and SLC39A14 (IEA, ISS).
  SLC39A8 instead carries the child `GO:0030026` intracellular manganese ion
  homeostasis (ISS, IEA) together with `GO:0071421` manganese ion transmembrane
  transport (IMP ×3, PMID:28481222, PMID:29453449, PMID:31699897). So the human Mn
  transporters do carry manganese terms, usually by propagation, and SLC39A11 —
  named in PMID:39114488 as the fourth of them — carries none.

The participation test is satisfied for both: ZIP11 is the transporter that moves
the ion, not a substrate of someone else's process.

## Ancestry checks (QuickGO, `relations=is_a,part_of`, 2026-12-25)

Fetched, not assumed; OLS was deliberately not used.

- `GO:0046873` metal ion transmembrane transporter activity **is** an is_a/part_of
  ancestor of `GO:0005385` zinc ion transmembrane transporter activity (and of
  `GO:0005375`).
- `GO:0030001` metal ion transport and `GO:0055085` transmembrane transport **are
  both** ancestors of `GO:0071578` zinc ion import across plasma membrane.
- `GO:0016020` membrane **is** an ancestor of `GO:0005886` plasma membrane (and of
  `GO:0000139` Golgi membrane).
- `GO:0005737` cytoplasm **is** an ancestor of `GO:0005794` Golgi apparatus; it is
  **not** an ancestor of `GO:0005634` nucleus.
- `GO:0006882` has **no descendants** and is neither an ancestor nor a descendant of
  `GO:0071578`, `GO:0030001`, `GO:0055085` or `GO:0035434`. `GO:0055071` and
  `GO:0006882` are siblings: neither closure contains the other.

## Sub-compartment question (Golgi)

`GO:0005794` is one of the five root organelles under `projects/ORGANELLES.md`, so
it is never TOO_GENERAL and is never MODIFYed to a sub-compartment. Rule 4 of that
policy would license adding `GO:0000139` Golgi membrane as a NEW IC row: two
independent lines agree (seven predicted TM segments plus UniProt's "Multi-pass
membrane protein"; and a transmembrane metal-carrier function that can only happen
in a membrane, now placed at the ER/Golgi by PMID:42531133). It is **not** added
here, for two reasons recorded for the next reviewer: CLAUDE.md states the
ancestor/descendant bar on a NEW term flatly, and `GO:0000139` is a descendant of
`GO:0005794`, which the gene already carries; and all four Golgi batches in
`projects/ORGANELLES.md` (2026-11-13, 11-15, 11-18, 11-19) record that **no gene
gained a sub-compartment row**. The question is raised in `suggested_questions`
instead.

## Open questions

1. Direction. The human and mouse data point opposite ways: HeLa knockdown
   accumulates zinc *in the nucleus* (so ZIP11 normally moves it out), while the
   mouse IMP row is `zinc ion import across plasma membrane` from an
   overexpression/knockdown experiment on whole-cell zinc. PMID:42531133 adds a
   third direction for Mn (loss *reduces* ER/Golgi Mn and *raises* cytosolic Mn).
   No flux assay on purified or reconstituted ZIP11 exists in any species.
2. Which metal is the physiological substrate? Zinc in cultured human cells,
   manganese in whole animals, iron under ER/Golgi iron load. The mouse knockout
   changes neither systemic Zn nor Cu.
3. Is the nuclear signal nucleoplasmic or on the nuclear envelope? A seven-TM
   protein cannot be soluble in either compartment, and PMID:41294810's
   introduction reports it "localized in the nuclear membrane"; no GO row and no
   cached figure resolves it.
4. The metal-binding-site residues of PMID:38285610 are unnamed in the abstract.
5. Curation gaps (not knowledge gaps): mouse Slc39a11 carries no manganese term
   despite PMID:39114488; UniProt Q8N1S5 (entry version 147, 2026-11-04) still
   describes only zinc and possible copper; and the copper annotations rest on a
   single hedged experiment.
