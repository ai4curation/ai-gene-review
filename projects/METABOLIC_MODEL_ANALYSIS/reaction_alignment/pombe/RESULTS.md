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
production list) is stale for PomBase. The GO list, last modified 2026-05-28,
has 132 PomBase models. The PomBase release of 2026-12-01 has 152. Of these,
21 are missing from the repo cache and 77 have a later `date_modified`. The
script therefore reads the release's own gocam-py YAML
(`pombase-2026-12-01/web-json/go-cam/*.yaml`, the same format as the repo
cache) into `~/.cache/gem-reaction-alignment/pombase_gocam_2026-12-01/`; it
does not refresh `gocams/`. An activity belongs to its enabling gene, or to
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

| Source | AGREE | DISJOINT | EC_ONLY | MODEL_EXTRA |
|---|---|---|---|---|
| UniProt | 277/535 (52%) | 61 | 118 | 75 |
| GO | 290/607 (48%) | 89 | 105 | 77 |
| GO independent | 290/606 (48%) | 89 | 105 | 77 |
| Review | 207/343 (60%) | 24 | 44 | 58 |
| GO-CAM MF (`gocam_mf`) | 222/443 (50%) | 64 | 73 | 75 |
| GO-CAM combined (`gocam`) | 296/478 (62%) | 100 | n/a | 79 |

iMM904 scored 52% (UniProt) and 50% (GO) in the parent analysis. The
combined GO-CAM count has no EC level, so its DISJOINT absorbs what other
sources call EC_ONLY. Of the 529 activities that support a model reaction,
382 do so through the MF term alone, 130 through chemicals alone, and 17
through both. On the 366 reviewed genes, 8 move from agreeing under GO to
disagreeing under the review, and 10 move the other way (listed in
`summary.yaml`).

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

Twelve UniProt-DISJOINT genes, drawn at random (seed 20261219) from the 61,
and six genes chosen from GO-CAM disagreements. Rhea equations are from
rhea-db.org, and UniProt text from the current entries.

| Gene | Model reaction | Annotation | Class | Note |
|---|---|---|---|---|
| rip1 | r_0439 (ubiquinol-6:cytochrome c) | RHEA:11484 | matching failure | cytochrome c carrier unresolved; ubiquinol-6 is the Q6 carry-over |
| grs1 | GLYTRSm | RHEA:16013 | matching failure | model tRNA species have no ChEBI |
| tum1 | CYANSTm (thiosulfate:cyanide sulfurtransferase) | RHEA:21740 (3-mercaptopyruvate sulfurtransferase) | real, uncertain | UniProt function is by similarity (ECO:0000250) |
| bcp1 | THIORDXni | RHEA:62620 | representation | thioredoxin as protein carrier |
| SPBC646.03 (GatA) | AMID, GLNTRSm | RHEA:15889 | AMID real; GLNTRSm representation | AMID (4-guanidinobutanamide amidase) is iMM904's AMID on HER2/YDR242W carried over; UniProt: Glu-tRNA(Gln) amidotransferase subunit A |
| pho2 | r_4220 (4-nitrophenyl phosphate phosphatase) | RHEA:14369 (phosphoglycolate) | real, budding-yeast carry-over | p-nitrophenyl phosphate is an assay substrate; UniProt describes a metabolite-repair phosphatase. Ortholog PHO13 (YDL236W) |
| coq6 | r_0532, 2HPMBQMTm, 3DH5HPBMTm, 2HP6MPMOm, r_0963 | RHEA:81259, RHEA:81295 | real, budding-yeast carry-over | all hexaprenyl (Q6); UniProt: "4-hydroxy-3-(all-trans-decaprenyl)benzoic acid". All five reactions sit on one 7-gene `and` rule (coq3–coq9) |
| vma1 | r_1085, r_1086 (V-ATPase) | RHEA:57720 | matching failure | proton transport; H+ is ignored |
| frp1 | r_4275 (Fe3+ to Fe2+, NADPH) | RHEA:28795 (Fe-siderophore) | representation | free iron against siderophore |
| hst4 | r_0767 (NAD nucleosidase) | RHEA:43636 (protein deacetylation) | representation | sirtuin modelled as NAD hydrolysis |
| gpx1 | GTHPi (glutathione peroxidase) | RHEA:62620 (thioredoxin) | real, budding-yeast carry-over | iMM904's GTHPi includes YKL026C (GPX1); PomBase has NOT glutathione peroxidase activity (PMID:18162174): "preferred thioredoxin to glutathione as an electron donor" |
| thi2 | r_4252 | RHEA:55708 | representation | suicide enzyme's own cysteine as sulfur donor |
| ura3 | DHORDfum (dihydroorotate + fumarate) | GO-CAM gomodel:69a0c46f00003691, ubiquinone in, ubiquinol out | real, budding-yeast carry-over | the model's only DHODH reaction, iMM904's DHORDfum on URA1 (YKL216W); UniProt P32747: "Does not use fumarate and NAD as electron acceptors" |
| arg3, arg4, arg5 | OCBT, CBPS (cytosol) | GO-CAM gomodel:665912ed00002626, mitochondrial matrix | real (location), budding-yeast carry-over | iMM904's OCBT (ARG3, YJL088W) and CBPS (CPA1/CPA2) are cytosolic; UniProt P31317 "Ornithine carbamoyltransferase, mitochondrial", O94313 mitochondrion (PMID:200419) |
| pdc101 | RXN00215 (4-methyl-2-oxopentanoate decarboxylation) only | GO-CAM gomodel:678073a900000393, pyruvate decarboxylase | real (gene rule) | the model's PYRDC is on pdc201 (SPAC3G9.11c) alone; PMID:25102102: "Pdc101 is most likely the primary pyruvate decarboxylase that supports exponential growth" |
| urg2 | RXN01592, RXN01593 (thymidine phosphorylase) | GO-CAM gomodel:69a0c46f00003691 and UniProt Q9US43, uracil phosphoribosyltransferase | real, uncertain | uracil phosphoribosyltransferase is on SPAC1B3.01c only; UniProt function is ECO:0000305 |

Totals over the 16 rows (18 genes): 9 real (2 uncertain; 6 budding-yeast
carry-overs), 4 representation, 3 matching failures. The last four rows were
chosen from GO-CAM disagreements, not sampled. Outside the table, dps1's
PPTTm (hexaprenyl diphosphate) against RHEA:27802 (decaprenyl diphosphate)
belongs with coq6.

**iMM904 orthologs of the 61 UniProt-DISJOINT genes:** 24 have an ortholog
that is also DISJOINT or EC_ONLY in iMM904, 8 an ortholog that agrees there,
27 orthologs absent from iMM904, and 2 no ortholog. Disagreements shared with
iMM904 are consistent with reactions carried over from budding-yeast models,
but they are not proof of it.

## Limitations

- The ubiquinone chain length is not handled as a class: hexaprenyl and
  decaprenyl compounds do not relate in ChEBI, so Q6 against Q10 counts as
  NONE. Here that is the right answer.
- Location buckets are coarse. A matrix enzyme modelled in the mitochondrion
  but GO-CAM-annotated to the inner membrane counts as SAME.
- Wiring tests only adjacency through a shared compound, not flux.
- GO-CAM chemicals are often generic ("a 2-oxocarboxylate"), and CLASS
  pairing then accepts any member.
- `gocams/` in the repo was not refreshed; that belongs in a cache-refresh PR.
