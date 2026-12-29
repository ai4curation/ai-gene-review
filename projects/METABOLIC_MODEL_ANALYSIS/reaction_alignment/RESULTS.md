---
title: Reaction-level alignment of four metabolic models with gene annotations
species:
- ECOLI
- yeast
- human
- METEA
autolink_exclude:
- Hand
- PTS
- ACP
---

# Reaction-level alignment of four metabolic models with gene annotations

**Bottom line.** Earlier audits compared EC numbers: the EC cross-references
on model reactions against the EC numbers on UniProt records. This analysis
compares reactions. For each gene in a model's gene rules, the reactions the
model gives it are matched against the Rhea reactions named by three
annotation sources: UniProt catalytic activities, GO molecular-function
annotations (through rhea2go), and the AI Gene Review assessment of the gene
where one exists. Matching goes through Rhea cross-references, MetaNetX
reactions and, failing those, compound-by-compound chemistry with ChEBI.

- Reaction matching rescues a sizeable share of what EC comparison called
  disagreement, though not most of it. In iML1515, 100 of the 474 genes with an
  EC disagreement agree at the reaction level, including 74 of the 205 whose
  model reactions carry no EC number (74 of the 158 that can be compared).
- About half of the genes EC comparison flags as class changes are translocases
  (49 of 98; a majority only in iML1515): transporters and pumps that the models number EC 3.6.3.x and UniProt numbers in class 7,
  created in 2018. They are class changes by nomenclature, and their Rhea
  reactions cannot be compared (28 of 46 in iML1515, 4 of 14 in iMM904, 6 of 14
  in Recon3D, 11 of 24 in iRP911). Among class changes that can be compared,
  7 of 14 agree in iML1515, 0 of 10 in iMM904, 0 of 7 in Recon3D and 4 of 10 in
  iRP911, so the category is a useful but not decisive filter.
- The three annotation sources agree with the models at similar rates (table
  below). Dropping the GO annotations that are derived from UniProt's own EC
  and Rhea annotations (GO_REF:0000003, GO_REF:0000116) changes almost nothing.
- On reviewed genes, replacing GO with the review changes the outcome for a few
  per cent of genes, in both directions. Some changes expose model errors (the
  review removed BNA3's formamidase annotation, so the model's formamidase
  reaction on BNA3 is no longer supported); others are reviews whose terms have
  no Rhea mapping.
- A hand check of 42 genes classed as DISJOINT (no reaction in common) found
  about a quarter to be real discrepancies; the rest were representation
  differences (lumped reactions, protein carriers, electron donors, revised
  chemistry) or compounds that could not be matched. DISJOINT is a review
  queue, not a list of errors.
- Genes whose annotated reactions cannot be compared at all (Rhea reactions
  with protein participants or no MetaNetX equation: respiratory complexes, ATP
  synthase, ABC transporters, PTS) are UNCOMPARABLE, not DISJOINT.

## Method

Script: [`gem_reaction_alignment.py`](gem_reaction_alignment.py). Outputs:
[`out/summary.yaml`](out/summary.yaml) and one `out/<model>_genes.yaml` per
model.

```
uv run python projects/METABOLIC_MODEL_ANALYSIS/reaction_alignment/gem_reaction_alignment.py \
    --cache-dir ~/.cache/gem-reaction-alignment
```

**Models.** iML1515, iMM904 and Recon3D from BiGG (JSON). iRP911 is not in
BiGG; its reactions, gene rules and EC numbers come from Additional file 2 of
Peyraud et al. 2011 and its compounds from Additional file 3. Exchange,
demand, sink and biomass reactions and reactions without a gene rule are
excluded. Recon3D's transcript ids (2539_AT1) are collapsed to genes.

**Compounds.** Model compounds are mapped to MetaNetX 4.5 through BiGG ids,
the model's ChEBI and KEGG cross-references, exact ChEBI names and synonyms,
and, failing those, kept with the model's own formula. Rhea participants are
ChEBI ids, mapped to MetaNetX through `chem_xref`.

**Annotation sources** (each a set of Rhea reactions per gene):

| Source | Rhea reactions from |
|---|---|
| `uniprot` | UniProt catalytic-activity comments (REST, field `rhea`) |
| `go` | QuickGO molecular-function annotations, through rhea2go |
| `go_independent` | as `go`, without GO_REF:0000003 (EC2GO) and GO_REF:0000116 (Rhea2GO) rows |
| `aigr` | the gene's review: accepted and kept terms, MODIFY replacements, NEW terms, core functions; through rhea2go |

**Matching a model reaction**, first level that succeeds:

| Level | Meaning |
|---|---|
| RHEA | the model reaction's Rhea cross-reference is the annotated reaction, or its parent or child in Rhea's is_a hierarchy |
| MNXR | both map to the same MetaNetX reaction |
| CHEMICAL | same compounds on each side up to protonation, tautomers and stereo or anomer variants (MetaNetX `chem_isom`, ChEBI conjugate and tautomer links), ignoring H+, water, compartments, coefficients and direction; transported compounds must agree too |
| CHEMICAL_CLASS | as CHEMICAL, but some compounds pair only through a ChEBI class (PA 16:0 in the model, "a 1,2-diacyl-sn-glycerol 3-phosphate" in Rhea) |
| CHEMICAL_LOOSE | some compounds pair only by neutral formula (ring and open-chain sugars) or as generic proteins on both sides, with an identity anchor or an informative formula pairing |
| CHEMICAL_PARTIAL | half or more of the non-currency compounds shared |
| EC | a full EC number shared, no reaction match |
| NONE | nothing |

The first five count as a match. An unmatched reaction under an `and` rule is
explained by the complex if a partner subunit's annotation matches it, or if
the gene's and partners' annotated reactions together contain every
non-currency compound of the lumped reaction, with partial reactions of the
same kind (transport or not). This is the reaction-level form of the
complex-subunit EC convention, and it is constrained so that rbsD's pyranase
does not explain the ribose ABC transporter.

**Pairing compounds.** The two sides of a reaction must pair compound for
compound: compounds that are forms of each other (or both forms of one
compound on the other side, as alpha- and beta-glucose against glucose) are
grouped, and the groups must pair one to one, so that two different specific
lipids cannot both pair with one generic Rhea lipid.

**Reviews.** A review contributes its accepted and kept terms, MODIFY
replacements, NEW terms and the `molecular_function` and
`contributes_to_molecular_function` of its core functions. A subunit that
contributes to a complex's activity is credited with it, as a model's `and`
rule credits every subunit with the complex's reaction.

**Determinism.** When a compound name matches several ChEBI ids, the lowest
id (in string order) is taken, and a model reaction's Rhea cross-references
are tried in sorted order. Earlier runs iterated Python sets here, so
Recon3D's results varied slightly with `PYTHONHASHSEED` (435 to 437 genes
agreeing with UniProt); the output is now byte-identical across seeds and
across the order in which models are aligned.

**Provenance.** Each download is written under a temporary name and renamed
when complete, with a `.source.yaml` sidecar recording URL, retrieval time,
size, SHA-256 and the server's release headers; `summary.yaml` lists every
file used. Files cached before sidecars were kept are reported with their
modification time and checksum. `--refresh` re-downloads everything.

**Gene categories.** AGREE: every model reaction supported, and no annotated
reaction sits on other genes in the model. MODEL_EXTRA: some model reactions
unsupported. ANNOTATION_ON_OTHER_GENES: an annotated reaction is in the model
under other genes (a candidate gene-rule error). PARTIAL_OVERLAP: both.
EC_ONLY: no reaction in common but an EC number agrees. DISJOINT: nothing in
common. UNCOMPARABLE: nothing in common, and nothing can be compared, either
from the model side (every unmatched model reaction is UNMAPPED: it has a
compound with neither a MetaNetX match nor a formula, and no Rhea or MetaNetX
cross-reference) or from the annotation side (every annotated Rhea reaction
lacks both a MetaNetX reaction and an equation whose compounds all map). Annotated reactions absent from the model are counted but do not set
the category, because they are outside the model's scope rather than
contradicting it.

## Results

Genes agreeing, as a share of genes whose source names at least one reaction:

| Model | Genes | UniProt | GO | GO independent | Review |
|---|---|---|---|---|---|
| iML1515 | 1,516 | 650/1,059 (61%) | 541/1,073 (50%) | 537/1,067 (50%) | 196/333 (59%) |
| iMM904 | 905 | 349/668 (52%) | 351/715 (49%) | 348/713 (49%) | 295/511 (58%) |
| Recon3D | 1,884 | 437/1,575 (28%) | 398/1,516 (26%) | 397/1,513 (26%) | 278/806 (34%) |
| iRP911 | 912 | 260/470 (55%) | 359/694 (52%) | 314/620 (51%) | 13/21 |

The review column covers only reviewed genes, so it is not comparable with the
others; the like-for-like comparison is below. Recon3D agrees least because it
gives many genes long lists of chain-length and compartment variants of a
reaction, most of which UniProt does not enumerate (341 MODEL_EXTRA genes).
The denominators include UNCOMPARABLE genes (75, 11, 72 and 30 against
UniProt); excluding them, agreement is 66%, 53%, 29% and 59%.
NO_ANNOTATED_REACTION genes (the source names no Rhea reaction for the gene)
are outside the denominators. AGREE_WHERE_COMPARABLE does not occur in these
runs. UNMAPPED occurs only in iRP911, whose 25 `model_only` compounds have
no formula: it affects 4 genes, making `thiG` (META1_0428), `mgtA` (META1_2497)
and `iscS` (META1_4360) UNCOMPARABLE from the model side and leaving `glgP`
(META1_2008) EC_ONLY. The other 27 of iRP911's 30 UNCOMPARABLE genes are
UNCOMPARABLE from the annotation side.

**EC comparison against reaction comparison** (UniProt). Each cell is the genes
that agree at the reaction level out of the genes that can be compared; in
brackets, UNCOMPARABLE genes and genes with no annotated Rhea reaction, which
are outside the fraction.

| EC category | iML1515 | iMM904 | Recon3D | iRP911 |
|---|---|---|---|---|
| EXACT | 480/639 (0; 13) | 313/468 (0; 3) | 327/692 (0; 4) | 224/342 (2; 167) |
| SAME_CLASS_EC_DIFF | 9/47 (1; 4) | 9/32 (0; 4) | 5/76 (0; 6) | 11/46 (1; 6) |
| CLASS_CHANGE | 7/14 (28; 4) | 0/10 (4; 0) | 0/7 (6; 1) | 4/10 (11; 3) |
| GEM_MISSING_EC | 74/158 (30; 17) | 13/113 (6; 8) | 38/435 (49; 27) | 11/28 (4; 18) |

`ec_category` compares first EC digits as written, so it keeps the pre-2018
numbering of the models. Every named UNCOMPARABLE class change is a translocase
(iML1515: ABC importer ATPases, P-type pumps, F1-ATPase subunits and the
transhydrogenase; iMM904: VMA1, PMA1, PMA2, ATP2; Recon3D: NNT, ATP1A1-4,
ATP4A; iRP911: `coxA` (META1_0115 and META1_3473), `coxB`, `kdpB`, `atpA`,
`atpD`, `pntAA`, `pntAB`, `pntB`, `hppa` and one unnamed locus, META1_0114).

**Reviewed genes, same gene set for each source:**

| Model | Reviewed genes | GO agrees, review disagrees | GO disagrees, review agrees |
|---|---|---|---|
| iML1515 | 391 | 5 | 18 |
| iMM904 | 539 | 9 | 11 |
| Recon3D | 980 | 8 | 14 |
| iRP911 | 27 | 2 | 1 |

The genes are listed in `out/summary.yaml` (`reviewed_genes`). BNA3 is the
clearest model error exposed this way. Several of the other "review disagrees"
cases are reviews whose accepted terms have no rhea2go mapping (NIT1) or name a
more specific substrate than the model (metE: the triglutamate folate), and
need reading before any conclusion. accA–D, earlier in this list, now agree:
their reviews record acetyl-CoA carboxylase activity as
`contributes_to_molecular_function`, which is now read.

**Known cases.** rbsD, pflC, DAL3, CPT1C and BNA3 (against the review) are
DISJOINT; acpH and yqhD are new DISJOINT cases in the hand check (below).
GPD1 and GPD2 agree, because the reaction is right and the error is the
compartment, which this comparison ignores by design.

## Hand check of DISJOINT genes

DISJOINT genes against UniProt were read against their model reactions and
Rhea reactions: 32 drawn at random from intermediate runs of iML1515 (12),
iMM904 (10) and Recon3D (10), from genes with at least one non-transport
reaction, and 10 from the final run of iRP911 (`random.Random(20261219).sample`
over the sorted DISJOINT gene ids; all ten have non-transport reactions). Later changes moved some of the first 32:
in the final run yihV, rhmA, phnG and mnaT (compounds now matched by name),
accA (now explained by its complex partners' partial reactions) and CDIPT
agree, and PLCH2 and B3GALT4 are MODEL_EXTRA. The other 24 are still DISJOINT.

| Model | Real discrepancy | Representation | Matching failure |
|---|---|---|---|
| iML1515 | acpH (model: acyl-ACP thioesterase; UniProt: ACP phosphodiesterase), yqhD (model: aldehyde dehydrogenase; UniProt: NADPH aldehyde reductase) | thiF, accA (now agrees), trxC, dmsA, glcE | yihV, rhmA, phnG, mnaT, nhoA |
| iMM904 | PUS2, PUS4 (tRNA pseudouridine synthases given free pseudouridine 5'-phosphate synthesis), POS5 (NADH kinase modelled as NAD kinase), SAC1 (PI 3- and 4-phosphatase modelled as a 5-phosphatase), RIB2 (ribityl or ribosyl substrate; uncertain) | PPT2, OLE1 | LRO1, INP53, `DLD1` |
| Recon3D | BHMT2 (S-methylmethionine, not betaine, methyltransferase) | GALNT9, NSD1, SC5D | SELENOI, PLCH2, ST6GALNAC1, CDIPT, B3GALT4, ABHD5 |
| iRP911 | `pyrD` META1_2095 (model: O2-dependent dihydroorotate oxidase, `R-0478`, EC 1.3.3.1; UniProt: type 2 quinone-dependent dehydrogenase, RHEA:30187, NCBIfam TIGR01036), META1_1485 (model: arogenate dehydrogenase, `R-0192`; UniProt: prephenate dehydrogenase, RHEA:13869, by ARBA only; uncertain, as the family contains both) | `gatA` META1_3538 (lumped GatCAB amidotransferase against the subunit's glutaminase step), `lpd` META1_2990 (lumped pyruvate dehydrogenase against the lipoyl-protein step), `dapA` META1_3403 and `dapB` META1_2473 (dihydrodipicolinate chemistry against Rhea's revised 4-hydroxy-tetrahydrodipicolinate intermediate) | `nahD` META1_3563 (compounds not mapped), `etfD` META1_4642 (generic ETF and ubiquinone), `lpxC` META1_3155 (3-hydroxymyristoyl against Rhea's generic 3-hydroxyacyl), `sdhA/B` META1_3861 (UQ against Rhea's generic quinone) |

Across the 34 genes still DISJOINT (24 + 10), 10 are real discrepancies (two
of them uncertain), 13 representation differences and 11 matching failures.

Representation differences: a lumped reaction against a partial one, a protein
carrier (ACP, thioredoxin, cytochrome c) omitted on one side, or a different
electron donor (NADPH against cytochrome b5). The remaining Recon3D failures
are mostly lipid pools ("1,2-Diacylglycerol-Ld-Pe-Pool") and glycan antigens
with no ChEBI counterpart.

## Follow-up of the candidates

Two of the real-discrepancy candidates had reviews before this analysis,
and both side with UniProt against the model:

- **BHMT2** (Recon3D assigns it the betaine-dependent BHMT reaction). The
  review's core function is S-methylmethionine--homocysteine
  S-methyltransferase activity, citing PMID:18230605: "BHMT-2 cannot use
  betaine." The model's BHMT reaction belongs to BHMT alone.
- **SAC1** (iMM904 assigns it the PI(3,5)P2 5-phosphatase reaction). The
  review marks the PI(3,5)P2 5-phosphatase annotation as over-annotated: Sac1
  dephosphorylates PtdIns4P and PtdIns3P, has low activity on PtdIns(3,5)P2,
  and Fig4 is the physiological 5-phosphatase (SAC1 review).

The other five were reviewed for this analysis (#8084, #8086, #8088, #8092,
#8089); each review's notes file has a section on the model assignment
with quotes. All five side with the annotation:

| Gene | Model | Model assignment | Verdict |
|---|---|---|---|
| acpH | iML1515 | seven fatty-acyl-ACP hydrolase reactions (`FA*ACPHi`) | Not supported. AcpH cleaves the phosphopantetheine phosphodiester of holo-ACP (RHEA:20537), releasing acyl groups still attached to phosphopantetheine (PMID:16107329); the model has no reaction for it. |
| yqhD | iML1515 | `ALDD2y`, `ALDD3y` (aldehyde to acid, NADP), `13PPDH2` | `ALDD2y` and `ALDD3y` not supported: YqhD is an NADPH aldehyde reductase (PMID:18211903). `13PPDH2` is supported, though 3-hydroxypropanal is not made by wild-type K-12. |
| PUS2 | iMM904 | `YUMPS` (uracil + ribose 5-phosphate to pseudouridine 5'-phosphate) | Not supported. Pus2 modifies U27/28 in mitochondrial tRNAs (PMID:17684231). Pseudouridine 5'-phosphate is used by no other model reaction. |
| PUS4 | iMM904 | `YUMPS` | Not supported. Pus4 modifies U55 in tRNAs (PMID:9358157). |
| POS5 | iMM904 | `NADK` (cytosol), `NADKm` | `NADK` not supported (Pos5 is mitochondrial). `NADKm` partly supported: Pos5's NAD+ kinase activity is real but minor, with a preference for NADH of about twofold (PMID:12912900), about 50-fold (PMID:12727869) and about 120-fold (PMID:19158096) in different studies; PMID:19158096 argues that the mitochondrial NAD+ kinase reaction is nevertheless physiologically functional. The mitochondrial NADH kinase reaction (RHEA:12260) is missing from the model. |

Who, if anyone, should carry the `FA*ACPHi` and `YUMPS` reactions was not
investigated.

## Limitations

- Coefficients are ignored, so reactions differing only in stoichiometry match.
- A generic Rhea compound matches a specific model compound only through ChEBI
  is_a; model-specific lipid pools and glycan antigens often have no ChEBI
  link.
- Protein-bound intermediates and carriers (ACP, thioredoxin, cytochrome c,
  lipoyl domains) are handled only as unresolved generics.
- Compartments are ignored, so compartment errors (GPD2) are invisible here.
- GO terms map to Rhea only where rhea2go has the exact term; broader terms map
  to nothing.
- UniProt's catalytic activities for unreviewed M. extorquens entries are
  sparse (437 of 907 genes have none).
