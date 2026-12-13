# fem-3 (worm, UniProtKB:P34691) — Research & Curation Notes

## Identity and mechanism (compare fem-1/tra-1)
- *Caenorhabditis elegans* `fem-3` (`WB:WBGene00001413`, `UniProtKB:P34691`, 388 aa) is required for male differentiation in soma and germ line and for hermaphrodite sperm production [PMID:3384333 "XO males need fem-3 for male differentiation in both"; PMID:3384333 "soma and germ line; XX hermaphrodites need it for the production of sperm"].
- Mechanism: cofactor (with FEM-2) of CBC(FEM-1) CUL-2-RING E3 ligase; FEM-1 is substrate-recognition subunit, complex degrades TRA-1 [PMID:17609115 "FEM-3 as cofactors"]. Hence core function uses `contributes_to_molecular_function` GO:1990756, not an independent adaptor activity, and no catalytic activity is claimed for FEM-3.
- Inhibited in XX soma by TRA-2A binding [PMID:10364161 "carboxy-terminal region of TRA-2A interacts specifically with FEM-3"]; species-specific coevolution with TRA-2 [PMID:12477393 "male-promoting function of fem-3 and its epistatic relationship"].
- Abundance control: translational repression by NOS-3/FBF in distal germline, relieved downstream of MPK-1 in proximal germline/oogenesis [PMID:21571224 "sperm-dependent physiological MPK-1 activation results in phosphorylation-based inactivation of NOS-3, FEM-CUL-2-mediated degradation of TRA-1"]; SEL-10 targeting [PMID:15306688 "coimmunoprecipitates with FEM-1, FEM-2, and FEM-3"].
- No PANTHER family found in UniProt data at fetch; no IBA rows in GOA, so no phylo step applies. (`.cache/panther_release/` also absent in this checkout.)

## Localisation
- Cytoplasm IDA [PMID:21571224 "high cytoplasmic FEM-3"] marked TOO_GENERAL with NEW IC cytosol GO:0005829, mirroring fem-1 review: soluble 388-aa protein, no TM/signal, soluble CBC(FEM-1) complex. Cytoplasm never core/ACCEPT in eukaryote.

## Complex classification
- GO:0008287 protein serine/threonine phosphatase complex IDA (ComplexPortal, PMID:23760267) MODIFY → GO:0031462 Cul2-RING ubiquitin ligase complex, mirroring fem-1 review, with PROBABLE/CHECK source defect asking Complex Portal to add GO:0031462 alongside GO:0008287 (FEM-2 is a genuine PP2C phosphatase; its NTD scaffolds FEM-1/FEM-3 without regulating phosphatase activity [PMID:23760267 "in the assembly of the FEM-1/2/3 complex"]).

## Background / unresolved rows
- PMID:15342467 ATX-2 rows (positive regulation of gene expression, regulation of germ cell proliferation): MARK_AS_OVER_ANNOTATED, mirroring fem-1 review — ATX-2/GLD-1/MEX-3 translational control [PMID:15342467 "ATX-2 functions in translational regulation"], fem mutants as germline sex background. Abstract-only in cache, hence not REMOVE.
- PMID:11702779 OMA-1/OMA-2 oocyte-maturation rows: cached abstract credits OMA proteins [PMID:11702779 "maintenance of activated MAP kinase, do not occur in Oma oocytes"] and never mentions fem-3; full text not in cache. Positive regulation of oocyte development and meiotic maturation kept KEEP_AS_NON_CORE because Arur et al. independently support a FEM-CUL-2 oogenesis role downstream of MPK-1 [PMID:21571224]. Positive regulation of MAP kinase activity (direction opposite to MPK-1→FEM-3 in Arur module) and protein localization to chromatin left UNDECIDED pending full-text check — do not overrule IMP curator from abstract alone.

## WormBase description
- One sentence, "novel protein" outdated, omits CBC(FEM-1) mechanism/TRA-2 inhibition/oogenesis module: recorded DISPUTED with OUTDATED_STATEMENT source defect (WB:WBGene00001413).

## Verdict summary
25 seeded rows + 1 NEW cytosol = 26: 5 ACCEPT, 9 REMOVE (bare GO:0005515), 3 TOO_GENERAL (cytoplasm, sex determination, protein-containing complex), 3 KEEP_AS_NON_CORE (phosphatase binding, oocyte development, meiotic maturation), 2 MARK_AS_OVER_ANNOTATED (ATX-2), 2 UNDECIDED (MAPK, chromatin localisation), 1 MODIFY (phosphatase complex → Cul2-RING), 1 NEW (cytosol). Core: contributes to ubiquitin-like ligase-substrate adaptor activity in CBC(FEM-1), cytosol, male sex determination / male somatic / masculinization of hermaphroditic germ-line.
