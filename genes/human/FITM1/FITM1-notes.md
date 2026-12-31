# FITM1 (human, A5D6W6) review notes

## Summary

FITM1/FIT1 is the muscle-restricted vertebrate paralogue of FITM2 in the fat storage-inducing
transmembrane (FIT) family: a 292-residue, six-pass ER membrane protein with both termini in
the cytosol. Every functional experiment on FIT1 used the mouse protein, overexpressed in
HEK293 cells or purified in detergent. Nothing has been done on the human protein beyond
expression (Northern blot of human tissues; immunoblot of cultured human skeletal muscle cells).

What mouse FIT1 does:

- Localisation: ER. Endogenous FIT1 co-fractionates with Sec61-beta in mouse heart membranes,
  and mFIT1-V5 in HEK293 cells colocalises with an ER-RFP-KDEL marker and not with a Golgi marker
  [source: PMID:18160536 "Fractionation of mouse heart membranes by sucrose density ultracentrifugation indicated that both FIT1 and FIT2 colocalized with the ER membrane resident protein Sec61-β"].
  Topology mapped by glycosylation-site insertion and selective permeabilisation: six TM
  segments, N and C termini cytosolic [source: PMID:20520733 "the six-transmembrane domain topological models of both FIT1 and FIT2 were correct, in which both proteins have their N- and C-termini facing the cytosol"]. The human UniProt TM/topology features match this model.
- Lipid droplets: overexpression of FIT1 in HEK293 cells causes LD accumulation, a modest
  (about 2-fold) rise in TG, no change in TG synthesis rate or lipolysis, and a 4-6 fold rise in
  newly made TG found in isolated LDs, i.e. partitioning of TG into LDs [source: PMID:18160536 "Expression of FIT1 and FIT2 significantly increased (between 4- and 6-fold) the amount of labeled, newly synthesized TG in lipid droplets, compared with control cells"]. The imaging Methods name the
  construct as mFIT1-V5 (mouse).
- Lipid binding: detergent-purified FIT proteins bind triolein saturably; FIT1 binds less
  triolein than FIT2 and makes smaller LDs [source: PMID:22106267 "whereas FIT1 and a FIT2 partial loss-of-function mutant, N80A, had significantly lower triolein binding and produced smaller LDs"] (abstract). The cached copy is abstract-only and the abstract does not state the species;
  GO/UniProt curate the IDA rows on mouse Fitm1 (Q91V79), so the protein is presumably mouse.
  DAG binding is not in the abstract; the 2022 review states FIT1 binds TG and DAG more weakly
  than FIT2 [source: PMID:36348306 "Additionally, the ability of FITM1 to bind TGs and DAGs was weaker than FITM2, resulting in smaller LDs"].
- No loss-of-function study of Fitm1/FITM1 in any organism was found.

What is not known:

- Enzyme activity. FIT2 is a fatty acyl-CoA diphosphatase (human FIT2, purified, H155A/H214A
  dead; PMID:32915949); yeast Scs3 carries GO:0016818 by IDA from the same paper (QuickGO,
  P53012). FIT1 was not tested in that paper (it appears only in the Introduction) and the 2027
  CoA-degradation review lists FIT2, not FIT1, among the known CoA-degrading enzymes
  [source: PMID:43112807 "The identification of NUDT7, NUDT8, NUDT19, and FIT2 has established CoA degradation as a compartmentalized pathway operating in peroxisomes, mitochondria, and the ER."]. Human FITM1 does keep both catalytic histidines: my pairwise alignment (BLOSUM62,
  global) of A5D6W6 against FITM2 Q8N6M3 maps FITM2 His155 (FDISG-H-SFLLT) to FITM1 His186
  (YTVSS-H-TFLLT) and FITM2 His214 (TAVYF-H-NLSQK) to FITM1 His244 (TVIYF-H-QYTHK); 90 identities.
  UniProt marks His186 and His244 as ACT_SITE by HAMAP MF_03229, both in luminal loops in the
  UniProt topology. FITM1 has SSH instead of the SGH of the C2 motif [source: PMID:29417057 "Within this motif, the glycine (G in SGH) is not universal in FITMs, being replaced by S in FITM1, and D in all SARs and algae."], which Hayes et al. judge not necessarily inactivating. So the
  activity is plausible, not shown.
- In PAINT the specific GO:0010945 IBD sits on PTN002751040, which FITM2 inherits (FITM2 GOA
  row: GO:0010945 IBA, PANTHER:PTN002751040|UniProtKB:Q8N6M3), while FITM1 inherits only the
  general GO:0016818 from the family root PTN000565881 (seeds SGD:S000003094 = Scs3 and
  UniProtKB:Q8N6M3). The PANTHER host is unreachable here, so `just phylo` could not be run and
  the tree was not inspected; this reading is from the GOA rows of the two paralogues.
- Physiological role in muscle/heart. Human evidence is expression only: FITM1 mRNA and protein
  rise when PGC-1alpha is overexpressed in cultured human skeletal muscle cells, together with
  more, smaller LDs [source: PMID:22272266 "The mRNA and protein level of FITM1/FIT1, which enhances the formation of lipid droplets, was raised by PGC-1α"]; this is correlative and FITM1 was not
  perturbed. Porcine FIT1 promoter is activated by MyoD through an E-box in C2C12 cells
  (PMID:26492245, the only paper in the Affinage record).

## Literature search (record for the ND row; the ND verdict is superseded below)

Literature search (2026-12-15): Europe PMC queries for FITM1, Fitm1 and FIT1 combined with lipid
droplet, triglyceride, acyl-CoA diphosphatase, skeletal muscle, knockout and knockdown, plus a
title search for "fat storage-inducing" (11 hits), returned no paper that assays a molecular
function of the human FITM1 protein; all FIT1 biochemistry and cell biology uses the mouse
protein (PMID:18160536, PMID:20520733, PMID:22106267), and the FIT2 acyl-CoA diphosphatase paper
(PMID:32915949) did not test FIT1.

## Annotation-by-annotation

| Term | Rows | Verdict | Why |
|---|---|---|---|
| GO:0003674 MF ND (BHF-UCL 2010) | ND | ~~ACCEPT, INFERABLE~~ superseded: REMOVE, STALE (see Independent review fixes) | No human FITM1 MF literature; the TAS tether row is itself not supported (below). |
| GO:0005789 ER membrane | IBA, IEA, ISS (PMID:18160536), TAS (R-HSA-9942190) | ACCEPT all | Six-pass protein; mouse fractionation and imaging; human TM topology; Reactome pathway text says ER-associated. R-HSA-9942190 itself not cached. |
| GO:0140042 LD formation | IBA, IEA, ISS | ACCEPT | Mouse FIT1 overexpression partitions TG into LDs; family-wide process. |
| GO:0034389 LD organization | IEA, ISS (PMID:18160536), TAS (R-HSA-8964572) | ACCEPT | Parent of LD formation; respectably specific; Reactome cached text names FITM1. |
| GO:0017129 TG binding | IEA, ISS | ACCEPT | Mouse FIT1 binds triolein (weaker than FIT2). |
| GO:0019992 DAG binding | IEA, ISS | KEEP_AS_NON_CORE | Weaker, secondary; only in full text and the review. |
| GO:0019915 lipid storage | IEA (InterPro) | KEEP_AS_NON_CORE | Consequence of LD partitioning; physiological storage role in muscle untested. |
| GO:0055088 lipid homeostasis | IBA | KEEP_AS_NON_CORE | Broad family-level process. |
| GO:0016818 hydrolase on P-anhydrides | IBA | KEEP_AS_NON_CORE | Catalytic His conserved; yeast/FIT2 active; untested in FIT1. |
| GO:0010945 CoA diphosphatase | IEA (InterPro IPR019388) | MARK_AS_OVER_ANNOTATED | Family-wide mapping of a FIT2-proven activity; FIT1 untested; PAINT stopped FIT1 at the general term. |
| GO:0008654 phospholipid biosynthetic process | IEA (InterPro IPR046402, FIT1 family) | REMOVE | No FIT1 data; FIT1 overexpression leaves phospholipids unchanged; the yeast inositol-auxotrophy basis belongs to the FIT2 clade (yeast has no FIT1). |
| GO:0045444 fat cell differentiation | IBA, IEA, ISS | REMOVE | FIT1 is not expressed in adipocytes or adipose; PMID:18160536 tested only FIT2 in 3T3-L1, and concluded the FIT2 effect was on LDs, not differentiation. The mouse Fitm1 IDA (BHF-UCL) on that paper is the sole seed for all three rows. |
| GO:0170007 ER-LD tether activity | TAS (R-HSA-9942190) | MARK_AS_OVER_ANNOTATED | No FIT1 (or FIT2) evidence of LD-ER physical bridging; R-HSA-9942190 not cached, so its text could not be read. |

## Defects found

- Mouse Fitm1 (Q91V79) GO:0045444 IDA PMID:18160536, BHF-UCL: the paper does not study FIT1 in
  adipocyte differentiation (FIT1 undetectable in 3T3-L1 adipocytes). This IDA seeds the human
  ISS row, the Ensembl IEA row and (as the only seed of PTN002751037) the IBA row.
- UniProt A5D6W6 attributes FUNCTION and SUBCELLULAR LOCATION to PubMed:18160536 with
  ECO:0000269 (experimental, human entry), but the cell experiments in that paper used mouse FIT1
  (mFIT1-V5 for imaging; endogenous mouse heart for fractionation). Only the tissue-specificity
  statement is on human material. Query, not confirmed (supplementary data not read).
- InterPro IPR046402 ("This family includes FIT1"; HAMAP MF_03229) maps to GO:0008654
  phospholipid biosynthetic process; InterPro's own family text says yeast has no FITM1, so the
  only experimental basis for a phospholipid link (yeast Scs3 inositol auxotrophy) is outside the
  signature's scope.
- Affinage: says nothing about the FIT1 lipid literature ("the molecular mechanism by which the
  FITM1 protein itself acts has not been characterized in the available corpus"), and presents a
  porcine promoter study as describing FITM1 generally.

## Open questions

- Is human FITM1 an acyl-CoA diphosphatase? Purified protein + oleoyl-CoA, H186A/H244A controls.
- Does Fitm1 loss affect intramyocellular LDs or muscle/heart lipid handling in vivo?
- Isoform 2 (VSP_031493, residues 1-196 missing) lacks TM1-4 and His186; is it translated?

## Independent review fixes

- GO:0003674 MF ND: ACCEPT/INFERABLE -> REMOVE, nd_case STALE. projects/NO_DATA.md (judgement
  calls, agreed 2026-10-24) counts a Reactome TAS row on the gene as literature. FITM1 carries an
  MF Reactome TAS row (GO:0170007, R-HSA-9942190), and the cached R-HSA-8964572 summary states
  that FITM1 and FITM2 "mediate binding and partitioning of TAGs into LDs", which identifies a
  molecular function (triglyceride binding). Quoted verbatim from reactome/R-HSA-8964572.md. This
  supersedes the ACCEPT verdict in the table above; the literature search record still stands.
- Fat cell differentiation source defects (IBA GO_CENTRAL, ISS human row, mouse MGI:1915930 IDA):
  cause OVER_PROPAGATION / CONTEXT_NOT_ASSAYED -> OTHER. Mechanism: FIT2 adipocyte data apparently
  attributed to FIT1 (the seed is unsupported by its own paper, not an over-propagation).
- Description: "detergent-purified FIT1 (mouse, per UniProt curation) binds triolein". The
  PMID:22106267 abstract does not state the species; QuickGO shows UniProt's GO:0017129 and
  GO:0019992 IDA rows from PMID:22106267 on mouse Q91V79.
- The ND row no longer quotes the Affinage file, so validate now warns that no annotation cites
  the deep-research file; the Affinage quote stays in knowledge_gaps.
- **Deep-research warning resolved.** The last bullet above (the Affinage quote living only in
  `knowledge_gaps`, so `validate` warns that no annotation cites the deep-research file) is now
  **superseded**. The Affinage record's one honest claim - that its survey of the corpus found no
  characterisation of how the FITM1 protein itself acts - bears directly on the `GO:0010945`
  coenzyme A diphosphatase row, whose downgrade rests on the activity never having been assayed for
  any FIT1. It is added there as a `supported_by`, with a clause in the `reason` recording the
  qualification already made in its `reference_review`: the record misses the mouse FIT1
  lipid-binding work, so its "not characterized" statement is taken only for the human protein's
  catalytic mechanism, not as evidence that nothing is known about FIT1. The quote is verbatim from
  `FITM1-deep-research-affinage.md`. Its MyoD/E-box narrative was **not** used anywhere: that
  finding is porcine promoter work in C2C12 cells (PMID:26492245, already a reference here), the
  narrative generalises it to FITM1 at large, and the muscle/heart expression argument on the
  `GO:0045444` rows is better served by the primary statement already quoted there from
  PMID:32915949. The deep-research warning is gone; the pre-existing PANTHER warning on the
  `GO:0045444` IBA row remains and cannot be cleared while the PANTHER host is unreachable.
