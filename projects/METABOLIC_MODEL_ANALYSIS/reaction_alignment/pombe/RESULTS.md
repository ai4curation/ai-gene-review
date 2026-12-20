# Reaction-level alignment of pomGEM with annotations and PomBase GO-CAMs

**Bottom line.** pomGEM, the fission yeast reconstruction of Grigaitis et al.
2022 (PMID:35950759), agrees with UniProt, GO and the repo's reviews about as
often as iMM904 does with its budding-yeast annotations. PomBase GO-CAM models
cover 504 of the model's 724 genes. Used as an annotation source, they agree
with the model more often than any other source, because their `has input` and
`has output` chemicals support 130 activities whose molecular-function term
has no Rhea mapping. GO-CAM's locations and causal links also find a kind of
error the parent analysis cannot see: budding-yeast assignments that are right
in chemistry but wrong in compartment, cofactor or gene.

- Real discrepancies found through GO-CAM: ura3 is modelled as the
  fumarate-dependent cytosolic dihydroorotate dehydrogenase of *S. cerevisiae*;
  arginine-specific carbamoyl-phosphate synthase and ornithine
  carbamoyltransferase (arg4, arg5, arg3) are cytosolic in the model but
  mitochondrial in fission yeast; and pyruvate decarboxylase is on pdc201,
  not on pdc101, the main enzyme during growth.
- The ubiquinone pathway is modelled with hexaprenyl (Q6) intermediates, as
  in budding yeast; *S. pombe* makes decaprenyl (Q10) quinone. dps1 (O43091) is
  given hexaprenyl diphosphate synthesis (PPTTm) where UniProt has
  decaprenyl diphosphate synthase (RHEA:27802), and coq4, coq6 and coq7 are
  DISJOINT against UniProt.
- Further budding-yeast assignments that do not hold in fission yeast:
  glutathione peroxidase on gpx1, which PomBase annotates NOT glutathione
  peroxidase activity; ureidoglycolate hydrolase on the DAL3 ortholog
  SPAC19G12.04, which is a lyase; and 4-nitrophenyl phosphatase on pho2.
- As in the parent analysis, most DISJOINT genes are representation
  differences or matching failures, not errors.

## Method deltas

Shared method: [parent RESULTS](../RESULTS.md). Script:
[`pombe_gem_alignment.py`](pombe_gem_alignment.py), which imports the parent
script and leaves it unchanged. Outputs: [`out/summary.yaml`](out/summary.yaml),
[`out/pomGEM_genes.yaml`](out/pomGEM_genes.yaml) and
[`out/gocam_disagreements.yaml`](out/gocam_disagreements.yaml).

```
uv run python projects/METABOLIC_MODEL_ANALYSIS/reaction_alignment/pombe/pombe_gem_alignment.py \
    --cache-dir ~/.cache/gem-reaction-alignment
```

**Model.** pomGEM is not on GitHub or BiGG. The paper's data availability
statement points to Zenodo record 6513463 (concept DOI
10.5281/zenodo.6513462, published 2022-05-03, one version), which contains
`models/pomGEM.xml` (SBML L3V1 with FBC v2, written by CBMPy 0.8.0 on
2021-09-30) inside `pombeModellingSupplements.zip` (md5
112f78af8fd916890fbf3291255c3371). The zip is cached under
`~/.cache/gem-reaction-alignment/pomgem_zenodo_6513463/` and not committed.
The model has 3,219 reactions, 2,344 species and 724 genes; 2,107 reactions
have a gene rule and are not exchange, demand or biomass reactions. It is read
with a small SBML reader (ElementTree), not cobra.

**Identifiers.** Gene labels (`SPAC10F6_03c`) become PomBase systematic ids
(`SPAC10F6.03c`); one label, `SPCC1281_`, has no valid form and is left
unmapped. Genes join UniProt on the ORF-name field, because UniProt holds
pombe systematic ids as ORF names, not ordered-locus names as for *E. coli*.
For this one step the parent's `gene_annotations` is reimplemented. Compounds
are resolved with the parent's `resolve_compound`, trying the model's ChEBI
and KEGG cross-references, then MetaNetX ids still present in MetaNetX 4.5,
then the BiGG-style id (pomGEM mixes BiGG ids such as `12dgr161` with Yeast8
ids such as `s_3022`), then the name with its `[compartment]` suffix removed.
Reactions take a MetaNetX reaction from the model's own `metanetx.reaction`
id when MetaNetX 4.5 still has it, else from KEGG reaction, else from the
BiGG id. pomGEM has no Rhea cross-references.

**GO-CAM.** The repo's GO-CAM cache (`gocams/`, filled from the GO
production list) is stale for PomBase. The script measures this and writes it
to `gocam_cache_comparison` in `summary.yaml`. The GO list has 132 PomBase
models and the PomBase release of 2026-12-01 has 152. Of the release models,
21 are missing from the repo cache and 77 have a later `date_modified` there;
one model in the GO list (67369e7600004023) is not in the release. PR #9038
adds the 21 missing models to `gocams/`; until it merges and is refreshed,
the script reads the release's own gocam-py YAML
(`pombase-2026-12-01/web-json/go-cam/*.yaml`, the same format as the repo
cache) into `~/.cache/gem-reaction-alignment/pombase_gocam_2026-12-01/`. It
does not write to `gocams/`, and it stops with an error if the cached
directory listing names no models. An activity belongs to its enabling gene, or to
each PomBase member of an enabling complex (149 of 2,058 activities). Four
comparisons follow:

| Comparison | Method |
|---|---|
| `gocam_mf` | activity MF terms through rhea2go, scored by the parent's `classify_gene`, as for `go` |
| `gocam` (combined) | a model reaction is supported if an activity's MF matches it as in `gocam_mf`, or the activity's ChEBI `has input`/`has output` chemicals do: CHEMICAL_FULL (inputs and outputs form a pseudo-reaction that the parent's `chem_match` matches) or CHEMICAL_CONTAINED (every non-currency stated chemical pairs SAME, ISOMER or CLASS with a compound on the right side; for transporters, with a transported compound). Gene categories follow the parent's rules, without an EC level. |
| wiring | edges `directly provides input for`, `constitutively upstream of`, or one activity's output instance being another's input. For each edge between two model genes, the model reactions matched to each activity (or all of the gene's reactions if none matched) are checked for a model compound related to a stated chemical on both sides, else any shared non-currency compound. |
| location | `occurs in` against the compartments of the model reactions the activity supports, each mapped to a bucket: mitochondrion, nucleus, ER, Golgi, vacuole, peroxisome, lipid droplet, cytosol, cell periphery, extracellular, cytoplasm (most specific first, through GO is_a/part_of in the oaklib GO sqlite). Membranes go with their organelle; pomGEM's `c` ("cytoplasm") is the cytosol, and an e-to-c transport is at the cell periphery. GO `cytoplasm` is COMPATIBLE with any non-nuclear model compartment. |

**iMM904 orthologs.** For DISJOINT genes, the iMM904 categories of their
budding-yeast orthologs (PomBase ortholog file of the same release) are
looked up in `../out/iMM904_genes.yaml`.

## Mapping coverage

| | Count |
|---|---|
| species (compartment-specific) | 2,344 |
| by cross-reference | 1,986 (ChEBI 1,899, BiGG id 81, KEGG 4, MetaNetX 2) |
| by ChEBI name | 21 |
| cross-reference without structure | 24 (14 with the model formula) |
| model only | 313 (295 with the model formula, 18 with nothing) |
| reactions with every compound comparable | 2,090 / 2,107 |
| reactions with a MetaNetX reaction | 825 / 2,107 (model id 313, KEGG 390, BiGG id 122) |
| genes joined to UniProt | 723 / 724 |
| genes with a review under `genes/SCHPO/` | 366 |

## Results

Genes agreeing, as a share of genes whose source names at least one reaction
(the parent's convention):

| Source | AGREE | DISJOINT | UNCOMPARABLE | EC_ONLY | MODEL_EXTRA |
|---|---|---|---|---|---|
| UniProt | 277/535 (52%) | 49 | 14 | 116 | 75 |
| GO | 290/607 (48%) | 80 | 10 | 104 | 77 |
| GO independent | 290/606 (48%) | 80 | 10 | 104 | 77 |
| Review | 209/345 (61%) | 24 | 0 | 44 | 58 |
| GO-CAM MF (`gocam_mf`) | 222/443 (50%) | 44 | 21 | 72 | 75 |
| GO-CAM combined (`gocam`) | 296/478 (62%) | 100 | n/a | n/a | 79 |

As in the parent, the denominators include UNCOMPARABLE genes. iMM904 scored
52% (UniProt) and 49% (GO) there. The combined GO-CAM count has neither an EC
level nor an UNCOMPARABLE category, so its DISJOINT absorbs both. Of the 529
activities that support a model reaction, 382 do so through the MF term
alone, 130 through chemicals alone, and 17 through both. On the 366 reviewed
genes, 8 move from agreeing under GO to disagreeing under the review, and 12
move the other way (listed in `summary.yaml`).

**GO-CAM coverage.** 504 of 724 model genes (70%) enable at least one
activity in the 152 PomBase models; 750 activity-gene pairs. Of these, 529
support a model reaction on the gene, 15 match a model reaction only on
other genes, 161 match nothing in the model, and 45 have neither a
Rhea-mapped MF nor a non-currency chemical.

**Location** (activities that support a model reaction; genes in brackets):
SAME 465 (341), COMPATIBLE 5 (5), DIFFERENT 54 (39), no `occurs in` 5 (4).
The DIFFERENT cases cluster:

| GO-CAM | Model | Genes |
|---|---|---|
| mitochondrion | cytosol | arg3, arg4, arg5, alt1, cut6, fas1, dfr1, fol3, met9, gdh2, glt1, ipp1, ssd1, sua5, uga1, and the aminoacyl-tRNA synthetases dia4, mrs1, SPAC29E6.06c |
| ER | cytosol | erg2, erg5, erg6, erg7, erg9, erg11, erg24, erg25, erg27, sec59 |
| other | other | 11 genes (fol1, psd2, pld1, hmg1, arg82 and others) |

The ER group is a model convention: the sterol enzymes carry iMM904
cytosolic reaction ids (C22STDS, C8STI, LNSTLS). The mitochondrial group
mixes real cases (arginine, below) with dual-localised enzymes whose
mitochondrial reaction the model lacks. fol1 has both cytosolic and
mitochondrial `occurs in` across PomBase models, so it is inconclusive.

**Wiring.** 1,800 activity-to-activity edges; 1,220 involve a gene not in the
model. Of the other 580: 45 link two activities on the same model reaction,
380 are connected through a stated chemical (330 in the same compartment, 50
across compartments, so the model needs a transport step), 85 through another
shared metabolite (78 in the same compartment), and 70 are not connected. In
the not-connected edges GO-CAM usually links over a step the model treats
differently: an omitted methyltransferase between SAM synthesis and
S-adenosylhomocysteine hydrolysis (sam1 to SPBC8D2.18c), the spontaneous
cyclisation between ornithine transaminase and P5C reductase (car2 to pro3),
the protein-bound lipoyl and Fe-S carriers (aim22, isu1, grx5), and
glutamine-dependent GMP synthase where GO-CAM names ammonia (ada1 to gua2).
The real cases are below.

## Hand check

The sample is `hand_check_sample` in `summary.yaml`: twelve genes drawn from
the 49 UniProt-DISJOINT genes by `hand_check_sample()` (Python
`random.Random(20261219).sample` over the sorted gene ids). Below them are
four rows chosen from GO-CAM disagreements and three genes kept from a
pre-merge run of the sample. Rhea equations are from rhea-db.org, and UniProt
text from the current entries.

| Gene | Model reaction | Annotation | Class | Note |
|---|---|---|---|---|
| *Seeded sample* | | | | |
| SPBC646.03 (GatA) | AMID, GLNTRSm | RHEA:15889 | AMID real; GLNTRSm representation | AMID (4-guanidinobutanamide amidase) is iMM904's AMID on HER2/YDR242W carried over; UniProt: Glu-tRNA(Gln) amidotransferase subunit A |
| erg25 | r_0238, r_0240, r_0241, HMR_1503 (NADPH) | RHEA:47056, RHEA:55244 (cytochrome b5) | representation | electron donor |
| erg1 | SQLEr, SQLErx (NAD(P)H) | RHEA:25282 (NADPH-hemoprotein reductase) | representation | electron carrier |
| set1 | r_4193 (histone lysine monomethylation) | RHEA:60260 and others (H3K4 trimethylation) | representation | protein substrate and degree of methylation |
| thi2 | r_4252 | RHEA:55708 | representation | suicide enzyme's own cysteine as sulfur donor |
| bcp1 | THIORDXni | RHEA:62620 | representation | thioredoxin as protein carrier |
| SPAC4D7.02c | r_3098–r_3103 (PG phospholipase C, species) | RHEA:32927 | matching failure | same chemistry; lipid species did not pair with the generic Rhea compounds |
| cyt1 | r_0439 (ubiquinol-6:cytochrome c) | RHEA:11484 | matching failure | cytochrome c carrier unresolved; ubiquinol-6 is the Q6 carry-over |
| stm1 | HISt6, LYSt6, ARGt6 (vacuolar H+ antiport) | RHEA:71063 (His/Arg exchange) | representation | transport mechanism |
| dps1 | PPTTm (hexaprenyl diphosphate) | RHEA:27802 (decaprenyl diphosphate) | real, budding-yeast carry-over | Q6 against Q10 |
| SPAC18B11.02c | DRTPPD (riboflavin-pathway deaminase) | RHEA:48348 (RNA pseudouridine synthase) | real, uncertain | ortholog is PUS9 (YDL036C); UniProt function by similarity (ECO:0000250) |
| SPAC19G12.04 | UGLYCH (ureidoglycolate to CO2 + NH4+ + glyoxylate) | RHEA:11304 (ureidoglycolate lyase, to urea) | real, budding-yeast carry-over | DAL3 ortholog (YIR032C); the parent lists DAL3 as DISJOINT in iMM904; GO-CAM's link to urease (ure1) through urea is NOT_CONNECTED |
| *From GO-CAM disagreements* | | | | |
| ura3 | DHORDfum (dihydroorotate + fumarate) | GO-CAM gomodel:69a0c46f00003691, ubiquinone in, ubiquinol out | real, budding-yeast carry-over | the model's only DHODH reaction, iMM904's DHORDfum on URA1 (YKL216W); UniProt P32747: "Does not use fumarate and NAD as electron acceptors" |
| arg3, arg4, arg5 | OCBT, CBPS (cytosol) | GO-CAM gomodel:665912ed00002626, mitochondrial matrix | real (location), budding-yeast carry-over | iMM904's OCBT (ARG3, YJL088W) and CBPS (CPA1/CPA2) are cytosolic; UniProt P31317 "Ornithine carbamoyltransferase, mitochondrial", O94313 mitochondrion (PMID:200419) |
| pdc101 | RXN00215 (4-methyl-2-oxopentanoate decarboxylation) only | GO-CAM gomodel:678073a900000393, pyruvate decarboxylase | real (gene rule) | the model's PYRDC is on pdc201 (SPAC3G9.11c) alone; PMID:25102102: "Pdc101 is most likely the primary pyruvate decarboxylase that supports exponential growth" |
| urg2 | RXN01592, RXN01593 (thymidine phosphorylase) | GO-CAM gomodel:69a0c46f00003691 and UniProt Q9US43, uracil phosphoribosyltransferase | real, uncertain | uracil phosphoribosyltransferase is on SPAC1B3.01c only; UniProt function is ECO:0000305 |
| *From a pre-merge sample (still DISJOINT)* | | | | |
| coq6 | r_0532, 2HPMBQMTm, 3DH5HPBMTm, 2HP6MPMOm, r_0963 | RHEA:81259, RHEA:81295 | real, budding-yeast carry-over | all hexaprenyl (Q6); UniProt: "4-hydroxy-3-(all-trans-decaprenyl)benzoic acid". All five reactions sit on one 7-gene `and` rule (coq3–coq9) |
| gpx1 | GTHPi (glutathione peroxidase) | RHEA:62620 (thioredoxin) | real, budding-yeast carry-over | iMM904's GTHPi includes YKL026C (GPX1); PomBase has NOT glutathione peroxidase activity (PMID:18162174): "preferred thioredoxin to glutathione as an electron donor" |
| pho2 | r_4220 (4-nitrophenyl phosphate phosphatase) | RHEA:14369 (phosphoglycolate) | real, budding-yeast carry-over | p-nitrophenyl phosphate is an assay substrate; UniProt describes a metabolite-repair phosphatase. Ortholog PHO13 (YDL236W) |

The seeded sample of 12 gives 4 real discrepancies (1 uncertain, 3
budding-yeast carry-overs), 6 representation differences and 2 matching
failures. The other seven rows are not random. Before the merge with the
current parent script, the same seed drew from 61 DISJOINT genes. The parent's
new UNCOMPARABLE category has since taken some of them (vma1's proton pump,
for example), so the population, and with it the sample, changed. That earlier sample also found
rip1 and grs1 (matching failures), frp1 and hst4 (representation), and tum1
(CYANSTm against RHEA:21740, real but uncertain).

**iMM904 orthologs of the 49 UniProt-DISJOINT genes**
(`imm904_orthologs_of_uniprot_disjoint` in `summary.yaml`): 18 have an ortholog that is also DISJOINT or EC_ONLY in iMM904, 8 an ortholog that fares otherwise there, 21 orthologs absent from iMM904, and 2 no ortholog.
Disagreements shared with iMM904 are consistent with reactions carried over
from budding-yeast models, but they are not proof of it.

## Limitations

- The ubiquinone chain length is not handled as a class: hexaprenyl and
  decaprenyl compounds do not relate in ChEBI, so Q6 against Q10 counts as
  NONE. Here that is the right answer.
- Location buckets are coarse. A matrix enzyme modelled in the mitochondrion
  but GO-CAM-annotated to the inner membrane counts as SAME.
- Wiring tests only adjacency through a shared compound, not flux.
- GO-CAM chemicals are often generic ("a 2-oxocarboxylate"), and CLASS
  pairing then accepts any member.
- `gocams/` in the repo was not refreshed; PR #9038 adds the missing PomBase
  models.
