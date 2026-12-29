# Reaction-level alignment of Drosophila metabolic models

This extends the [four-model analysis](../RESULTS.md) to *Drosophila
melanogaster*. Only the differences in method are described here. The script
is [`fly_gem_alignment.py`](fly_gem_alignment.py). It imports
`../gem_reaction_alignment.py` without modifying it.

**Bottom line.**

- iDrosophila1 agrees with UniProt for 30% of genes (312 of 1,025). That is
  close to Recon3D (28%), the other animal model, and well below the microbial
  models.
- Agreement does not depend on GO evidence type. On the 450 genes that have
  both experimental and electronic GO reactions, the model agrees with the
  experimental reactions for 112 genes and with the electronic ones for 121.
  The disagreement comes from how the model assigns reactions, not from which
  annotations it is compared against.
- The FlyBase GO-CAMs largely support the model where it has the gene.
  - Molecular function: 243 of 395 activities whose GO term maps to Rhea are
    matched.
  - Chemicals: for 296 of 373 activities with stated chemicals, the inputs
    and outputs sit on opposite sides of one of the gene's model reactions.
  - Wiring: 167 of 200 molecule-mediated links between two model genes are
    connected through a shared metabolite.
  - Location: the largest real disagreement. 20 mitochondrial aminoacyl-tRNA
    synthetases have only cytosolic tRNA-charging reactions, and the model has
    no mitochondrial tRNA charging at all.
- The hand check found orthology-projection errors that also occur in
  Fruitfly3, the Fruitfly1 derivative used for the tissue models:
  - GCS2α, the ER glucosidase II, is given the maltase reactions of human
    GANC, which has no fly ortholog of its own.
  - CaMKI and other fly orthologs of human genes that neighbour ABCD1 at Xq28
    are given ABCD1's peroxisomal acyl-CoA import.
  - Prx3, a thioredoxin peroxidase, is given glutathione peroxidase.
  - Tbh is given dopamine β-hydroxylase instead of tyramine β-hydroxylase.
- The 2025 tissue models are downloadable (32 tINIT models, MATLAB). In a
  small test they include neuron-specific biosynthetic enzymes (ChAT, Tbh)
  where expected. However, the trehalose-6-phosphate synthase reaction is
  absent from all 32 models, including fat body, where *Tps1* has 21.5 CPM.
  The reason is a dead end in the base model, not expression.

## Models and sources

| Model | Source used | Version | Reactions with a gene rule | Genes |
|---|---|---|---|---|
| iDrosophila1 (main) | `SysBioGTU/iDrosophila` repository, `Model/iDrosophila1.json` + `Annotation/iDrosophila1_annotation.xlsx` | 1.1.0, commit `72bcc45` (2025-06-26) | 5,787 of 8,230 | 2,388 |
| Fruitfly3 | `sunjjmoon/FlyTissueGEMs` repository, `1_Gene_EC_annotataion_update/models/fruitfly3.mat`, annotated with `SysBioChalmers/Fruitfly-GEM` v1.7.0 `model/metabolites.tsv`, `reactions.tsv` | commit `dfcd280` | 6,952 of 12,038 | 1,844 |
| 32 tissue models | same repository, `2_making_tissue_specific_GEMs/2_tissue_specific_gems_models/*.mat` | commit `dfcd280` | 2,533–5,447 reactions | 565–858 |

All three are downloadable, so no tissue model was built here. Fruitfly1
(Fruitfly-GEM v1.7.0) was not aligned directly. Fruitfly3 is the 2025 study's
Fruitfly1 with 36 genes and EC numbers added, and it is the parent of the
tissue models, so it was used in its place. FlySilico was not used. Downloads
are cached under `~/.cache/gem-reaction-alignment/fly/` (about 45 MB) and are
not committed.

**Compounds.** iDrosophila1 uses HMR2 identifiers (`m01257[c]`) and carries
no annotations in its JSON. Its annotation workbook gives MetaNetX, ChEBI,
KEGG and BiGG identifiers per metabolite, and Rhea, MetaNetX, BiGG and EC per
reaction. A metabolite is mapped to its own MetaNetX id when that id is a
current MetaNetX 4.5 compound with a structure. Otherwise the shared resolver
is used (ChEBI, KEGG, BiGG, exact ChEBI name, then the model's formula).
Fruitfly3 is mapped the same way through the Fruitfly-GEM tables.

| Model | Metabolites | Mapped with structure (MetaNetX id, cross-reference or ChEBI name) | Formula only | Unmapped | Reactions with every compound comparable |
|---|---|---|---|---|---|
| iDrosophila1 | 6,990 | 6,050 (86.6%) | 608 | 332 | 5,757 / 5,787 |
| Fruitfly3 | 9,782 | 7,575 (77.4%) | 1,719 | 488 | 6,952 / 6,952 |

Of the 1,277 Rhea reactions that UniProt names for iDrosophila1 genes, 114
have no equation in MetaNetX 4.5. They can match only through a model Rhea
cross-reference (example: complex I, RHEA:29091, below).

**Genes.** The script maps iDrosophila1 FBgn ids to current FlyBase ids with
FlyBase `fbgn_annotation_ID` (release fb_2026_04). Of 2,388, 2,376 are current
and 12 are secondary ids with a single current id. It then maps current FBgn
ids to UniProt as the union of UniProt's FlyBase cross-reference (REST,
organism 7227) and FlyBase's `fbgn_NAseq_Uniprot` table. 2,387 genes map, and
152 have a review under `genes/DROME/`. Fruitfly3 names genes by symbol. The
symbols are resolved through Fruitfly-GEM's own ortholog table
(`human2FruitflyOrthologs.tsv`, 1,672), then the current FlyBase symbol (82),
then a unique FlyBase synonym (70). 13 are unknown and 7 ambiguous; those 20
are left unmapped.

**GO by evidence.** QuickGO molecular-function rows for taxon 7227 are
fetched with the GO evidence code. They are split into experimental (EXP, IDA,
IMP, IGI, IPI, IEP, HTP, HDA, HMP, HGI, HEP), phylogenetic (IBA, IBD, IKR,
IRD), sequence (ISS, ISO, ISA, ISM, IGC, RCA), electronic (IEA) and curator
(TAS, NAS, IC) groups. Each group is mapped to Rhea through rhea2go and
aligned as a separate source.

## Baseline alignment

Genes agreeing, as a share of genes whose source names at least one reaction
([`out/summary.yaml`](out/summary.yaml)):

| Source | iDrosophila1 | Fruitfly3 |
|---|---|---|
| UniProt | 312/1,025 (30%) | 172/796 (22%) |
| GO, all | 419/1,501 (28%) | 229/1,105 (21%) |
| GO without EC2GO/Rhea2GO | 420/1,467 (29%) | 229/1,079 (21%) |
| GO experimental | 119/491 (24%) | 77/395 (19%) |
| GO phylogenetic | 275/1,057 (26%) | 182/776 (23%) |
| GO sequence (ISS etc.) | 211/795 (27%) | 119/590 (20%) |
| GO electronic | 375/1,259 (30%) | 203/948 (21%) |
| GO curator | 13/111 (12%) | 6/79 (8%) |
| Review (`genes/DROME`) | 38/102 (37%) | 26/81 (32%) |

The raw rates compare different gene sets. Experimental rows name a reaction
for only 491 of the 1,501 genes GO covers, so the groups are also compared on
the genes both name a reaction for (iDrosophila1):

| Pair | Shared genes | Experimental agrees | Other agrees | Both agree | Experimental only | Other only |
|---|---|---|---|---|---|---|
| experimental vs electronic | 450 | 112 | 121 | 106 | 6 | 15 |
| experimental vs phylogenetic | 362 | 98 | 100 | 91 | 7 | 9 |
| experimental vs sequence | 139 | 35 | 36 | 30 | 5 | 6 |

Orthology-built models agree slightly more often with homology-derived GO than
with experimental GO on the same genes, but the difference is small (15 against
6 genes for electronic). Most genes disagree under both kinds of evidence,
because the model gives them extra or different reactions. The expected
circularity between orthology-projected models and homology-transferred GO
does not show up as a large effect at this level.

**Where the model disagrees with fly-specific evidence**
(`fly_evidence_conflicts` in the summary). For 180 iDrosophila1 genes, the
model reactions share nothing with the gene's experimental GO reactions. For
71 genes, an experimentally supported reaction is in the model only under
other genes. Against the repository reviews the counts are 25 and 15. Many of
the second kind are broad families (glutathione S-transferases, esterases)
where the reaction sits on a paralog; they need reading before any conclusion.

**Reviewed genes.** Replacing GO with the review changes the outcome for 6 of
152 iDrosophila1 genes. GO agrees and the review disagrees for dnc, Egfr,
CG7469, Gpdh3 and btl. GO disagrees and the review agrees for Acat1. These
were not investigated further.

## GO-CAM comparison

**Cache currency.** `gocams/` holds all 2,036 production models; none is
missing against the production index (`list_production_models`, checked
2026-12-19). 116 have taxon 7227 (115 from FlyBase), with 890 activities. The
newest fly model is dated 2026-06. The cache was current, so nothing was
fetched.

Counts for iDrosophila1 are in
[`out/iDrosophila1_gocam_summary.yaml`](out/iDrosophila1_gocam_summary.yaml),
with per-activity detail in `out/iDrosophila1_gocam_activities.yaml`. Of 890
activities, 480 are enabled by a gene in the model, 40 by a complex, and 342
by a fly gene not in the model. 309 of those 342 have a function with no Rhea
mapping (signalling, transcription). 11 have a Rhea-mapped function whose
reaction is in the model under other genes, and 22 have a Rhea-mapped
function whose reaction is absent from the model.

**(a) Molecular function through rhea2go.** For 395 activities the gene is in
the model and the function maps to Rhea. 243 (62%) match one of the gene's
model reactions and 152 do not. 85 further activities have a function with no
Rhea mapping.

**(b) Chemicals.** The activity's has_input and has_output ChEBI terms are
mapped to MetaNetX, and water and H+ are dropped. Each compound is then looked
for among the model reaction's compounds, using the script's compound
relations (SAME, ISOMER, CLASS).

| Result | Activities |
|---|---|
| inputs and outputs on opposite sides of one model reaction | 296 |
| all present, sides inconsistent | 8 |
| some present | 35 |
| none present | 34 |
| no chemicals stated | 107 |

The two routes are complementary. 69 activities whose function does not match
through rhea2go do match through their chemicals. Mostly these are reactions
on a protein or tRNA, where rhea2go is exact but the model uses its own
generic compounds.

**(c) Wiring.** Two activities are linked by a causal edge, or by one
activity's output molecule node being another's input. For such a pair of
model genes, the question is whether the two genes' model reactions share a
non-currency metabolite. "Matched" uses the reactions matched in (a) or (b).

| Link | Connected (matched reactions) | Connected (other reactions of the genes) | Not connected | Not both in model |
|---|---|---|---|---|
| shared molecule node | 167 | 13 | 20 | 65 |
| provides input for (RO:0002413) | 26 | 27 | 30 | 104 |
| constitutively upstream of (RO:0012009) | 0 | 4 | 33 | 144 |
| directly positively/negatively regulates | 0 | 8 | 8 | 150 |

Molecule-mediated links agree well. "Provides input for" is used mostly for
macromolecular hand-offs (aminoacyl-tRNA to elongation factor, glycan
processing), which the model does not represent as metabolites.

**(d) Location.** The activity's occurs_in term is compared with the GO
cellular component of each model compartment, through is_a and part_of in GO.
WITHIN means the term is the compartment or part of it; BROADER means the
compartment is part of the term; BOUNDARY means plasma membrane on a
cytosol-to-outside reaction.

| Basis | WITHIN | BROADER | BOUNDARY | DIFFERENT |
|---|---|---|---|---|
| matched reactions | 276 | 5 | 1 | 50 |
| all reactions of the gene (no match) | 71 | 6 | 3 | 62 |

38 of the 50 DIFFERENT activities on matched reactions are mitochondrial
matrix in the GO-CAM and cytosol in the model. They involve 20 genes, mostly
aminoacyl-tRNA synthetases (AlaRS-m, AsnRS-m, AspRS-m, ArgRS-m, CysRS-m,
GluRS-m, IleRS-m, LeuRS-m, MetRS-m, PheRS-m, TyrRS-m, ValRS-m, and others).
Two checks confirm the model side. IleRS-m (FBgn0036569) has one model
reaction, HMR_5140, with every compound in `[c]`. No iDrosophila1 reaction
charges a tRNA in `[m]`; the 12 reactions with a mitochondrial tRNA are all
modifications. Some of these genes (GlyRS, LysRS, HisRS, ThrRS) may serve
both compartments, so cytosol is not wrong for them. The rest are real
compartment gaps, of the same kind as GPD2 in the four-model analysis.

## Tissue test

[`out/tissue_test.yaml`](out/tissue_test.yaml). Gene inclusion is read from
each tissue model's gene list; Fruitfly3 symbols are mapped to FBgn as above.

**Test 1: GO process classes with an expected tissue.** The test takes genes
with an experimental biological-process annotation to the class, or to a
descendant, that are also in Fruitfly3. For each, it counts how many expected
tissue models and how many contrast models include the gene. The
neurotransmitter class uses dopamine, serotonin, histamine, octopamine,
acetylcholine and GABA biosynthesis, because GO:0042136 is obsolete. The
baseline is the inclusion rate of every Fruitfly3 gene in the same tissues.

| Class | Genes | Expected tissues | Inclusion: class genes, expected / contrast | Inclusion: all genes, expected / contrast |
|---|---|---|---|---|
| neurotransmitter biosynthesis | 8 | 7 neuronal | 0.54 / 0.30 | 0.36 / 0.38 |
| cuticle hydrocarbon biosynthesis | 4 | oenocyte | 0.75 / 0.34 | 0.40 / 0.39 |
| trehalose biosynthesis | 2 | fat body | 0.00 / 0.00 | 0.46 / 0.36 |

The direction is right for the first two classes, but these are 8 and 4 genes.
ChAT is in 7 of 7 neuronal models and in none of the 10 contrast models; Tbh
is in 5 of 7 and none. Ddc and ple are in nearly every model, which fits their
known roles outside neurons, such as cuticle pigmentation, so they are not
counted as errors. Hdc is in the fat body, flight muscle, muscle and one glial model; this
was not checked further.

**Test 2: GO-CAM activities placed in a cell type.** Only 14 fly GO-CAM
activities carry a cell-type context. Four FBbt terms occur, with labels from
OLS:

- fat body (FBbt:00005066): Tps1, Tret1-1
- eye photoreceptor cell (FBbt:00006009): histamine metabolism; no tissue
  model covers it
- adult lamina epithelial glial cell (FBbt:00100513): histamine metabolism
- serotonergic neuron (FBbt:00005133): SerT, Vmat

The verified result is Tps1. The GO-CAM *trehalose biosynthesis from
glucose-6-P (Dmel)* (`657ba49f00001358`) places Tps1 in fat body, citing
PMID:25451929 (IDA). The checks were made against the cached `.mat` files and
the study's pseudobulk table:

- Fruitfly3 has the reaction (MAR20052, UDP-glucose + alpha-D-glucose
  6-phosphate → UDP + trehalose 6-phosphate, rule `Tps1`). It is in none of
  the 32 tissue models, and the Tps1 gene is in none either.
- Tps1 is expressed in the fat-body pseudobulk at 21.48 CPM, against a
  threshold of 1 (`FCA_pseudobulk_table_31_clusters_u.xlsx`).
- In Fruitfly3, MAM20045c (alpha-D-glucose 6-phosphate) and MAM20046c
  (trehalose 6-phosphate) occur in MAR20052 and in no other reaction. The
  reaction is therefore blocked, and tINIT cannot keep it.
- Fruitfly-GEM also annotates MAM20046 as CHEBI:17034, which is octadecanal,
  so trehalose 6-phosphate also fails to match chemically.

The fat-body model keeps trehalase (MAR01812, MAR04837) but cannot make
trehalose, the main fly blood sugar. Pepck1 is likewise in no tissue model;
this was not investigated.

**What the test does not show.** Inclusion in a tINIT model reflects
expression, the metabolic tasks and connectivity together, so a gene's absence
is not a statement about expression. GO-CAM cell-type context covers 14
activities, too few for a rate. A larger test would compare each tissue
model's gene set with an independent expression atlas, such as FlyAtlas2
bulk RNA-seq, for a curated list of tissue-restricted enzymes. That was not
done here.

## Hand check

**DISJOINT against UniProt.** iDrosophila1 has 218 DISJOINT genes. Fifteen
were sampled at random (`sample --n 15`, seed 7227). Human rules are from
Human-GEM v2.2.0 (`model/Human-GEM.txt`), a descendant of HMR2, the template
iDrosophila1 was built from. The HMR2 rules themselves were not checked.
Orthologs are from Fruitfly-GEM's Alliance table. UniProt reactions were read
from the REST entries.

| Gene | Model reactions | UniProt | Verdict |
|---|---|---|---|
| Prx3 | glutathione peroxidase (HMR_4116, 4120, 4121) | thioredoxin peroxidase, RHEA:62620 (PMID:11677042) | Real. The human rule lists PRDX1, 2, 3, 5 and 6 with the GPXs; Prx3 is the fly PRDX3 ortholog. |
| HemK1 | beta-carboline and salsolinol N-methylation (HMR_6710, 6737), on a rule of 53 fly genes | release-factor glutamine methyltransferase, RHEA:42896 | Real (catch-all rule) |
| Art4 | same rule | protein arginine dimethylation, RHEA:48096 | Real (catch-all rule) |
| Trmt10A | same rule | tRNA m1G9, RHEA:43156 | Real (catch-all rule) |
| CG18048 | same rule | tRNA 2'-O-methylation, RHEA:43196 (TRMT13 ortholog) | Real (catch-all rule) |
| Gcs2alpha | maltase, maltotriase and sucrase (HMR_3989, 8587, 8591, 4303) | ER glucosidase II, RHEA:55996 and RHEA:56000 | Real; orthology projection (below) |
| Hs6st | iodothyronine sulfation (HMR_6829) and 6-hydroxymelatonin sulfate (HMR_4549), on a generic sulfotransferase rule | heparan sulfate 6-O-sulfotransferase, RHEA:56604, not in the model | Real |
| PKD | ceramide transport ER to cytosol (HMR_0730) | protein kinase | Real. The human rule (CERT1 or VAPB or CSNK1G2 or PPM1L or PRKD1) lists CERT's regulators as alternative transporters. |
| CaMKI | ABCD1 peroxisomal acyl-CoA import (HMR_1659 etc.) | protein kinase | Real; orthology projection (below) |
| Arf1 | glucitol and ATP transport under an `and` rule of the COPI coatomer and Arf1 | GTPase, RHEA:19669 | Representation: a vesicle-transport lump |
| VGAT | ATP-driven GABA, glycine and beta-alanine transport | proton-antiport transport, RHEA:70979 | Representation: energy coupling |
| Fatp3 | 95 reactions, mostly lumped peroxisomal beta-oxidation steps | very-long-chain acyl-CoA synthetase, RHEA:54536 | Representation: lumped reactions |
| mt:ND1 | complex I (HMR_6921) | RHEA:29091, the same reaction | Matching failure: RHEA:29091 has no MetaNetX 4.5 equation |
| mt:ND3 | complex I | RHEA:29091 | Matching failure, as mt:ND1 |
| sad | 2-deoxyecdysone 2-hydroxylation with "adrenal ferredoxin" (KMR_0889 etc.) | RHEA:82351, the same reaction with adrenodoxin | Matching failure: the model's ferredoxin is a chemical, Rhea's adrenodoxin a protein |

That gives 9 real discrepancies (4 of them from one catch-all rule), 3
representation differences and 3 matching failures. The real share is higher
than in the earlier four-model hand check (about a quarter). The cause is broad human
rules copied gene for gene.

**GO-CAM disagreements.** Ten activities whose function does not match
through rhea2go were sampled at random (seed 7227). So were five shared-node
links that are not connected; one of those (Tdc1 to Tbh) duplicates Tdc2 to
Tbh.

| Gene (GO-CAM function) | Model | Verdict |
|---|---|---|
| Dhps (deoxyhypusine synthase) | free-lysine form, deoxyhypusine + diaminopropane ⇌ lysine + spermidine (HMR_6967) | Representation (protein substrate) |
| Tcs4 (t6A tRNA synthase) | KMR_0882 etc., the same reaction with KEGG tRNA compounds | Matching failure |
| Dld (dihydrolipoyl dehydrogenase) | 12 lumped dehydrogenase complexes | Representation |
| Dlat (lipoyl acetyltransferase) | lumped pyruvate dehydrogenase (HMR_4137) | Representation |
| Coq6 (polyprenylbenzoate oxygenase) | decaprenyl form (HMR_6904); chemicals all present | Matching failure (chain length) |
| Gcs2alpha (Glc2Man9 glucosidase) | maltase and sucrase | Real (as above) |
| fng (O-fucosylpeptide GlcNAc-transferase) | KEGG glycan G13052 (KMR_0559) | Matching failure |
| MetRS-m (Met-tRNA ligase) | HMR_5143, matched by chemicals in another GO-CAM | Matching failure on the rhea2go route; the location is a real gap |
| CG31915 (procollagen galactosyltransferase) | KMR_0220, matched by chemicals | Matching failure |
| Fmo1 (hypotaurine monooxygenase) | trimethylamine and selenomethionine oxidation only; no hypotaurine reaction on any gene | Model gap. The GO-CAM evidence is ISS from human FMO1 (Q01740). |
| link Ado to Fmo1 (hypotaurine) | as Fmo1 | Model gap |
| link Tps1 to Tret1-1 (trehalose) | Tret1-1 has inositol transport (HMR_4861, HMR_9611) | Real. Tret1 (A1Z8N1) is a trehalose transporter, RHEA:17629 (PMID:20035867). Fruitfly3 gets this right. |
| link Hdc to e (histamine) | ebony has bacterial siderophore (ferribactin, KMR_0736) and penicillin-precursor ACV synthesis (KMR_0112) | Real. Ebony (Q9VDC6) makes carcinine, RHEA:73351 (PMID:12900414). The KEGG-derived reactions follow its NRPS-like domain. |
| links Tdc1 and Tdc2 to Tbh (tyramine) | Tbh has dopamine β-hydroxylase (HMR_6741) | Real; orthology projection. Tbh (Q86B61) hydroxylates tyramine to octopamine, RHEA:57132 (PMID:16376104, IDA in the GO-CAM). No model reaction makes octopamine. |

## Orthology-projection errors

These were confirmed by reading the rules. Fruitfly3 shares the first four,
which suggests they come from the human template rather than from either
fly-specific build.

1. **GCS2α (FBgn0027588) carries human GANC's reactions.** The Human1 rule for
   MAR03989 is `GAA or GANC or MGAM`. In Fruitfly-GEM's Alliance table, GANC's
   best fly match is GCS2α, but the reverse best match is not (GCS2α's best
   human match is GANAB). The fly has no GANC ortholog of its own, so the
   reactions of a human paralog land on the fly glucosidase II. The
   iDrosophila1 rule also lists CalpA and CalpB, the fly orthologs of CAPN3.
   HGNC places CAPN3 next to GANC at 15q15.1, but why calpains are in the
   rule was not established.
2. **CaMKI (FBgn0016126) carries ABCD1's peroxisomal acyl-CoA import.**
   iDrosophila1's rule for HMR_1659 is `Idh3g or Slip1 or Abcd1 or CaMKI or
   Mkp3 or Tapdelta or SRPK or CG13887 or PlexB or Nrg`. The Human1 v2.2.0
   rule is `IDH3G or PDZD4 or ABCD1 or SRPK3 or BCAP31`. HGNC places all of
   ABCD1, IDH3G, PDZD4, SRPK3, BCAP31, DUSP9, L1CAM, SSR4, PLXNB3 and PNCK at
   Xq28, and the fly genes are their orthologs. A human rule that lists ABCD1's
   chromosomal neighbours was projected gene by gene.
3. **Prx3 (FBgn0038519) carries glutathione peroxidase**, because the human
   rule lists PRDX3. Prx3 is thioredoxin-dependent.
4. **Tbh (FBgn0010329) carries dopamine β-hydroxylase.** Flies use tyramine,
   not dopamine, as the substrate, and the model has no octopamine synthesis.
5. **Tret1-1 is given human inositol transport** in iDrosophila1 but not in
   Fruitfly3.

The catch-all methyltransferase rule (53 genes) and the sulfotransferase rule
are the same pattern on a larger scale: a broad human rule becomes a broad fly
rule.

## Limitations

- Fruitfly3 was aligned instead of Fruitfly1 v1.7.0 itself.
- HMR2, iDrosophila1's template, was not obtained. Human rules come from
  Human-GEM v2.2.0, so a rule difference could predate or postdate HMR2.
- Model annotation errors propagate: the MetaNetX id the model gives a
  metabolite is trusted, as with Fruitfly-GEM's trehalose 6-phosphate.
- The GO-CAM wiring test asks only whether a metabolite is shared. It does not
  check direction or compartment.
- The tissue test is small (14 class genes, 14 placed activities). It shows
  that the models can be checked this way, not a rate.

## Reproduce

```
export UV_NO_SYNC=1
S=projects/METABOLIC_MODEL_ANALYSIS/reaction_alignment/fly/fly_gem_alignment.py
uv run python $S align    # out/summary.yaml, out/<model>_genes.yaml
uv run python $S gocam    # out/iDrosophila1_gocam_*.yaml
uv run python $S tissue   # out/tissue_test.yaml
uv run python $S sample --n 15 --seed 7227
```

Per-gene files keep full detail for `uniprot`, `go_experimental` and `aigr`,
and only the category for the other GO groups.
