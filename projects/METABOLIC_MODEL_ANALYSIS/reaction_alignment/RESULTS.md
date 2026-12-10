# Reaction-level alignment of four metabolic models with gene annotations

**Bottom line.** Earlier audits compared EC numbers: the EC cross-references
on model reactions against the EC numbers on UniProt records. This analysis
compares reactions. For each gene in a model's gene rules, the reactions the
model gives it are matched against the Rhea reactions named by three
annotation sources: UniProt catalytic activities, GO molecular-function
annotations (through rhea2go), and the AI Gene Review assessment of the gene
where one exists. Matching goes through Rhea cross-references, MetaNetX
reactions and, failing those, compound-by-compound chemistry with ChEBI.

- Reaction matching resolves most of what EC comparison called disagreement.
  In iML1515, 74 of 205 genes whose model reactions carry no EC number match
  UniProt at the reaction level. The genes EC comparison flagged as class
  changes mostly stay unmatched (34 of 46 in iML1515, 10 of 14 in iMM904, 11 of
  14 in Recon3D, 17 of 24 in iRP911), so that category was a good filter.
- The three annotation sources agree with the models at similar rates (table
  below). Dropping the GO annotations that are derived from UniProt's own EC
  and Rhea annotations (GO_REF:0000003, GO_REF:0000116) changes almost nothing.
- On reviewed genes, replacing GO with the review changes the outcome for a few
  per cent of genes, in both directions. Some changes expose model errors (the
  review removed BNA3's formamidase annotation, so the model's formamidase
  reaction on BNA3 is no longer supported); others are reviews whose terms have
  no Rhea mapping.
- A hand check of 30 genes classed as DISJOINT (no reaction in common) found
  about a quarter to be real discrepancies; the rest were representation
  differences (lumped reactions, protein carriers, electron donors) or
  compounds that could not be matched. DISJOINT is a review queue, not a list
  of errors.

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

**Gene categories.** AGREE: every model reaction supported, and no annotated
reaction sits on other genes in the model. MODEL_EXTRA: some model reactions
unsupported. ANNOTATION_ON_OTHER_GENES: an annotated reaction is in the model
under other genes (a candidate gene-rule error). PARTIAL_OVERLAP: both.
EC_ONLY: no reaction in common but an EC number agrees. DISJOINT: nothing in
common. Annotated reactions absent from the model are counted but do not set
the category, because they are outside the model's scope rather than
contradicting it.

## Results

Genes agreeing, as a share of genes whose source names at least one reaction:

| Model | Genes | UniProt | GO | GO independent | Review |
|---|---|---|---|---|---|
| iML1515 | 1,516 | 650/1,059 (61%) | 541/1,073 (50%) | 537/1,067 (50%) | 190/324 (59%) |
| iMM904 | 905 | 348/668 (52%) | 354/715 (50%) | 351/713 (49%) | 295/510 (58%) |
| Recon3D | 1,884 | 435/1,575 (28%) | 397/1,516 (26%) | 396/1,513 (26%) | 278/778 (36%) |
| iRP911 | 912 | 260/470 (55%) | 359/694 (52%) | 314/620 (51%) | 13/21 |

The review column covers only reviewed genes, so it is not comparable with the
others; the like-for-like comparison is below. Recon3D agrees least because it
gives many genes long lists of chain-length and compartment variants of a
reaction, most of which UniProt does not enumerate (339 MODEL_EXTRA genes).

**EC comparison against reaction comparison** (UniProt; genes per EC category
that agree at the reaction level):

| EC category | iML1515 | iMM904 | Recon3D | iRP911 |
|---|---|---|---|---|
| EXACT | 480/652 | 312/471 | 327/696 | 224/511 |
| SAME_CLASS_EC_DIFF | 9/52 | 9/36 | 5/82 | 11/53 |
| CLASS_CHANGE | 7/46 | 0/14 | 0/14 | 4/24 |
| GEM_MISSING_EC | 74/205 | 13/127 | 35/511 | 11/50 |

**Reviewed genes, same gene set for each source:**

| Model | Reviewed genes | GO agrees, review disagrees | GO disagrees, review agrees |
|---|---|---|---|
| iML1515 | 391 | 11 | 18 |
| iMM904 | 539 | 9 | 11 |
| Recon3D | 980 | 9 | 16 |
| iRP911 | 27 | 2 | 1 |

The genes are listed in `out/summary.yaml` (`reviewed_genes`). BNA3 is the
clearest model error exposed this way. Several of the other "review disagrees"
cases are reviews whose accepted terms have no rhea2go mapping (accA–D, NIT1)
or name a more specific substrate than the model (metE: the triglutamate
folate), and need reading before any conclusion.

**Known cases.** rbsD, pflC, DAL3, CPT1C and BNA3 (against the review) are
DISJOINT; acpH and yqhD are new DISJOINT cases in the hand check (below).
GPD1 and GPD2 agree, because the reaction is right and the error is the
compartment, which this comparison ignores by design.

## Hand check of DISJOINT genes

Thirty DISJOINT genes against UniProt, ten per model, sampled at random from
those with at least one non-transport reaction, were read against their model
reactions and Rhea reactions. The samples were drawn from intermediate runs;
later changes moved some of them. In the final run yihV, rhmA, phnG and mnaT
(compounds now matched by name), accA (now explained by its complex
partners' partial reactions) and CDIPT agree, and PLCH2 and B3GALT4 are
MODEL_EXTRA. The other 22 are still DISJOINT.

| Model | Real discrepancy | Representation | Matching failure |
|---|---|---|---|
| iML1515 | acpH (model: acyl-ACP thioesterase; UniProt: ACP phosphodiesterase), yqhD (model: aldehyde dehydrogenase; UniProt: NADPH aldehyde reductase) | thiF, accA, trxC, dmsA, glcE | yihV, rhmA, phnG, mnaT, nhoA |
| iMM904 | PUS2, PUS4 (tRNA pseudouridine synthases given free pseudouridine 5'-phosphate synthesis), POS5 (NADH kinase modelled as NAD kinase), SAC1 (PI 3- and 4-phosphatase modelled as a 5-phosphatase), RIB2 (ribityl or ribosyl substrate; uncertain) | PPT2, OLE1 | LRO1, INP53, DLD1 |
| Recon3D | BHMT2 (S-methylmethionine, not betaine, methyltransferase) | GALNT9, NSD1, SC5D | SELENOI, PLCH2, ST6GALNAC1, CDIPT, B3GALT4, ABHD5 |

Representation differences: a lumped reaction against a partial one, a protein
carrier (ACP, thioredoxin, cytochrome c) omitted on one side, or a different
electron donor (NADPH against cytochrome b5). The remaining Recon3D failures
are mostly lipid pools ("1,2-Diacylglycerol-Ld-Pe-Pool") and glycan antigens
with no ChEBI counterpart. None of the real-discrepancy candidates has been
reviewed yet.

## Follow-up of the candidates

Two of the real-discrepancy candidates already have reviews, and both side
with UniProt against the model:

- **BHMT2** (Recon3D assigns it the betaine-dependent BHMT reaction). The
  review's core function is S-methylmethionine--homocysteine
  S-methyltransferase activity, citing PMID:18230605: "BHMT-2 cannot use
  betaine." The model's BHMT reaction belongs to BHMT alone.
- **SAC1** (iMM904 assigns it the PI(3,5)P2 5-phosphatase reaction). The
  review marks the PI(3,5)P2 5-phosphatase annotation as over-annotated: Sac1
  dephosphorylates PtdIns4P and PtdIns3P, has low activity on PtdIns(3,5)P2,
  and Fig4 is the physiological 5-phosphatase
  ([SAC1 review](../../../genes/yeast/SAC1/SAC1-ai-review.yaml)).

The other five were reviewed in separate pull requests (#8084, #8086, #8088,
#8092, #8089); each review's notes file has a section on the model assignment
with quotes. All five side with the annotation:

| Gene | Model | Model assignment | Verdict |
|---|---|---|---|
| acpH | iML1515 | seven fatty-acyl-ACP hydrolase reactions (FA*ACPHi) | Not supported. AcpH cleaves the phosphopantetheine phosphodiester of holo-ACP (RHEA:20537), releasing acyl groups still attached to phosphopantetheine (PMID:16107329); the model has no reaction for it. |
| yqhD | iML1515 | ALDD2y, ALDD3y (aldehyde to acid, NADP), 13PPDH2 | ALDD2y and ALDD3y not supported: YqhD is an NADPH aldehyde reductase (PMID:18211903). 13PPDH2 is supported, though 3-hydroxypropanal is not made by wild-type K-12. |
| PUS2 | iMM904 | YUMPS (uracil + ribose 5-phosphate to pseudouridine 5'-phosphate) | Not supported. Pus2 modifies U27/28 in mitochondrial tRNAs (PMID:17684231). Pseudouridine 5'-phosphate is used by no other model reaction. |
| PUS4 | iMM904 | YUMPS | Not supported. Pus4 modifies U55 in tRNAs (PMID:9358157). |
| POS5 | iMM904 | NADK (cytosol), NADKm | NADK not supported (Pos5 is mitochondrial). NADKm partly supported: Pos5 prefers NADH by roughly 2- to 120-fold depending on the study (PMID:12727869, PMID:19158096). The mitochondrial NADH kinase reaction (RHEA:12260) is missing from the model. |

Who, if anyone, should carry the FA*ACPHi and YUMPS reactions was not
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
