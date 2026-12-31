# fem-3 (worm, UniProtKB:P34691) — Research & Curation Notes

## Identity and mechanism (compare fem-1/tra-1)
- *Caenorhabditis elegans* `fem-3` (`WB:WBGene00001413`, `UniProtKB:P34691`, 388 aa) is required for male differentiation in soma and germ line and for hermaphrodite sperm production [PMID:3384333 "XO males need fem-3 for male differentiation in both soma and germ line"; PMID:3384333 "soma and germ line; XX hermaphrodites need it for the production of sperm"].
- Mechanism: cofactor (with FEM-2) of CBC(FEM-1) CUL-2-RING E3 ligase; FEM-1 is substrate-recognition subunit, complex degrades TRA-1 [PMID:17609115 "FEM-3 as cofactors"]. Hence core function uses `contributes_to_molecular_function` GO:0061630 ubiquitin protein ligase activity (re-termed 2026-12-25 from GO:1990756: the substrate-recognition adaptor activity is FEM-1's, per fem-1's review on main; FEM-3 enhances the complex's ubiquitination output as a cofactor [PMID:17609115]), and no catalytic activity is claimed for FEM-3.
- Inhibited in XX soma by TRA-2A binding [PMID:10364161 "carboxy-terminal region of TRA-2A interacts specifically with FEM-3"]; species-specific coevolution with TRA-2 [PMID:12477393 "male-promoting function of fem-3 and its epistatic relationship"].
- Abundance control: translational repression by NOS-3/FBF in distal germline, relieved downstream of MPK-1 in proximal germline/oogenesis [PMID:21571224 "sperm-dependent physiological MPK-1 activation results in phosphorylation-based inactivation of NOS-3, FEM-CUL-2-mediated degradation of TRA-1"]; SEL-10 targeting [PMID:15306688 "coimmunoprecipitates with FEM-1, FEM-2, and FEM-3"].
- No PANTHER family found in UniProt data at fetch; no IBA rows in GOA, so no phylo step applies. (`.cache/panther_release/` also absent in this checkout.)

## Localisation
- Cytoplasm IDA [PMID:21571224 "high cytoplasmic FEM-3"] marked TOO_GENERAL with NEW IC cytosol GO:0005829, mirroring fem-1 review: soluble 388-aa protein, no TM/signal, soluble CBC(FEM-1) complex. Cytoplasm never core/ACCEPT in eukaryote.

## Complex classification
- GO:0008287 protein serine/threonine phosphatase complex IDA (ComplexPortal, PMID:23760267) KEEP_AS_NON_CORE (changed from MODIFY in the PR #8406 yellow-item pass: the term is not wrong, FEM-2 is a genuine PP2C phosphatase, so replacing it contradicted the reason; GO:0031462 Cul2-RING ubiquitin ligase complex is already ACCEPTed on its own IDA row). PROBABLE/CHECK source defect retained, asking Complex Portal to add GO:0031462 alongside GO:0008287 (FEM-2 NTD scaffolds FEM-1/FEM-3 without regulating phosphatase activity [PMID:23760267 "instead functioned as a scaffold domain in the assembly of the FEM-1/2/3 complex"]).

## Background / unresolved rows
- PMID:15342467 ATX-2 rows (positive regulation of gene expression, regulation of germ cell proliferation): MARK_AS_OVER_ANNOTATED, mirroring fem-1 review — ATX-2/GLD-1/MEX-3 translational control [PMID:15342467 "ATX-2 functions in translational regulation"], fem mutants as germline sex background. Abstract-only in cache, hence not REMOVE.
- PMID:11702779 OMA-1/OMA-2 oocyte-maturation rows: full text read 2026-12-23 (cache remains abstract-only [PMID:11702779 "maintenance of activated MAP kinase, do not occur in Oma oocytes"]). fem-3 was assayed only as the spermless-female control (fem-3(e1950) Fig. 6); absent MAPK-YT/AIR-2 chromatin signal is attributed to absence of sperm/MSP, female arrest distinct from Oma arrest, and both events require oma-1/oma-2. Positive regulation of MAP kinase activity and protein localization to chromatin therefore MARK_AS_OVER_ANNOTATED (Chris's choice over REMOVE, 2026-12-23; real but indirect phenotype, WRONG_TERM source defects filed as CHECK/PROBABLE). Positive regulation of oocyte development and meiotic maturation kept KEEP_AS_NON_CORE, re-sourced to Arur et al. alone [PMID:21571224], with WRONG_REFERENCE defects for the Detwiler citation.

## WormBase description
- One sentence, "novel protein" outdated, omits CBC(FEM-1) mechanism/TRA-2 inhibition/oogenesis module: recorded DISPUTED with OUTDATED_STATEMENT source defect (WB:WBGene00001413).

## Verdict summary
25 seeded rows + 2 NEW (cytosol, male germ-line sex determination GO:0019100) = 27: 5 ACCEPT, 9 REMOVE (bare GO:0005515), 3 TOO_GENERAL (cytoplasm, sex determination, protein-containing complex), 4 KEEP_AS_NON_CORE (phosphatase binding, phosphatase complex, oocyte development, meiotic maturation), 4 MARK_AS_OVER_ANNOTATED (2 ATX-2; MAPK and chromatin localisation from spermless-female control), 0 UNDECIDED, 0 MODIFY, 2 NEW. Core: contributes_to GO:0061630 ubiquitin protein ligase activity in CBC(FEM-1) (GO:0031462), cytosol, male germ-line / male somatic sex determination / masculinization of hermaphroditic germ-line.
