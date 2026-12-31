# Human kaptin (KPTN)

## Actin organization

The original material was human platelets. [source: PMID:10099934 "Here we report the characterization of a novel actin-binding protein, 2E4, originally isolated from human blood platelets and likely to be involved in the actin rearrangements occurring during activation."]

Affinity chromatography resolved filamentous actin as the ligand. [source: PMID:10099934 "2E4 binds to filamentous (F)-actin by F-actin affinity chromatography and is eluted from F-actin affinity columns and extracted from cells with ATP."]

Reconstitution identified a barbed-end interaction and reduced filament elongation. [source: PMID:41274547 "Using biochemical reconstitution and single-molecule TIRF microscopy, we demonstrate that KPTN binds to actin filament barbed ends and suppresses filament elongation."]

The reconstituted protein also promotes bundling. [source: PMID:41274547 "This activity leads to filament stabilization and bundling, suggesting a dual role in filament architecture maintenance."]

The published Plasmid construction section identifies Addgene 100511 as the human template and describes the 1–420 construct. The plasmid record identifies human KPTN transcript NM_007059. [source: url:https://www.addgene.org/100511/ "Gene/Insert name KPTN Species H. sapiens (human) GenBank ID NM_007059"] The UniProt variant record VSP_053990 removes canonical residues 1–240 from Q9Y664-2. The experiments do not establish actin binding for that isoform.

## Cellular localization

Wild-type tagged kaptin accumulates at COS-7 lamellipodia. [source: PMID:24239382 "Consistent with this, wild-type Flag-kaptin accumulated at COS-7 cell lamellipodia (Figure S3B), the subcellular regions marked by dense arrays of dynamic actin filaments in mobile fibroblasts."]

The variant comparison supports a localization difference in COS-7 cells. Filament binding and bundling were measured separately in vitro. [source: PMID:24239382 "Whereas wild-type GFP-tagged kaptin (GFP-kaptin) was found to localize at F-actin-rich lamellipodia of COS-7 cells, both altered forms of kaptin displayed no F-actin association but instead accumulated at irregular perinuclear sites (Figures 3D–3F)."]

The endogenous postsynaptic localization experiment used rat neurons. [source: PMID:24239382 "Coimmunostaining of primary rat hippocampal neurons at DIV24 with anti-kaptin and anti-Shank2 (Neuromab) demonstrated that the dendritic accumulations of Flag-kaptin at F-actin-rich puncta are indeed of physiological relevance and reflect the localization of endogenous kaptin at postsynapses."]

The inner-ear study reported tip localization. Its human cDNA experiment addressed chromosomal mapping. [source: PMID:11409409 "Using double label immunofluorescence, we now show that KPTN extends beyond the barbed ends of actin filaments at the tips of stereocilia, and using cloned human cDNA, we mapped KPTN to chromosome 19q13.4."]

UniProt assigns the human stereociliary location by similarity to chicken A0A1D5PJB7. The human GOA ISS and IEA rows retain that distinction.

## KICSTOR and mTOR

Nutrient deprivation exposed the role of human KICSTOR in inhibition of mTORC1. [source: PMID:28199306 "Here we identify a protein complex (KICSTOR) that is composed of four proteins, KPTN, ITFG2, C12orf66 and SZT2, and that is required for amino acid or glucose deprivation to inhibit mTORC1 in cultured human cells."]

The complex recruits GATOR1 to lysosomes. [source: PMID:28199306 "KICSTOR localizes to lysosomes; binds and recruits GATOR1, but not GATOR2, to the lysosomal surface; and is necessary for the interaction of GATOR1 with its substrates, the Rag GTPases, and with GATOR2."]

Human structural work places kaptin with ITFG2 on the SZT2 scaffold. [source: PMID:41198956 "We show that SZT2 forms a crescent-shaped scaffold with repetitive tandem units, binding the ITFG2-KPTN heterodimer and C12orf66 at its C terminus."]

SZT2 and C12orf66 supply the observed lipid interactions. [source: PMID:41198956 "We further demonstrate the membrane-binding ability of KICSTOR, with SZT2 and C12orf66 preferentially interacting with negatively charged lipids-a requirement for lysosomal localization."]

In the human structure, NPRL3 contacts the N-terminal domain of SZT2. OTUD3-dependent recruitment of GATOR1 to lysosomes requires KPTN. The structural and lipid-binding experiments assign the measured tethering contacts to other subunits. KPTN therefore has support for participation in recruitment (GO:0061462) and membership in KICSTOR (GO:0140007). The experiments do not resolve a protein–membrane adaptor activity for KPTN. [source: PMID:38288086 "OTUD3 also promotes GATOR1's lysosomal localization, a process requiring KPTN's involvement."]

On 2026-12-31, QuickGO returned zero annotations for SZT2 (Q5T011), ITFG2 (Q969R8) and C12orf66/KICS2 (Q96MD2) to either GO:0043495 or GO:0060090, including descendants. The six annotation/search queries used each UniProtKB accession as geneProductId, taxonId=9606, goUsage=descendants and goUsageRelationships=is_a,part_of. This establishes that none of these human partners provides an annotation precedent. The tethering interfaces identified in the primary study determine the KPTN decision.

Loss of mouse Kptn increases rapamycin-sensitive signaling in cortex. [source: PMID:41696790 "Kptn-/- mice exhibited increased cortical mTOR signaling that was reduced by rapamycin."]

The earlier mouse study also identified feedback from mTOR regulators. [source: PMID:37437211 "A notable observation is the enrichment in upregulation of negative mTOR regulators (Fig. 6D), likely reflecting a strong negative feedback response in an attempt to attenuate the hyperactivated mTOR signalling resulting from loss of KPTN protein."]

The OTUD3 interaction identifies kaptin as a substrate. [source: PMID:38288086 "OTUD3 serves as a deubiquitinase for KPTN."]

## Annotation provenance

The two human IMP records for GO:1904262 are UniProt Q9Y664!89107215 (2017-03-07) and ComplexPortal Q9Y664!89107216 (2024-09-02). Both cite PMID:28199306 and were retained separately. The PANTHER gain tables preserve all five term placements and their seeds.

The InterPro2GO lines identify what IPR029982 transfers to KPTN. The platelet affinity assay distinguishes filament binding in human KPTN. The human annotation can be refined without changing the family-wide mapping because ligand specificity in the amoebal and choanoflagellate members is unresolved. [source: file:human/KPTN/KPTN-bioinformatics/mappings.txt "InterPro:IPR029982 Kaptin > GO:actin binding ; GO:0003779"] [source: file:human/KPTN/KPTN-bioinformatics/mappings.txt "InterPro:IPR029982 Kaptin > GO:actin filament organization ; GO:0007015"] [source: file:human/KPTN/KPTN-bioinformatics/mappings.txt "InterPro:IPR029982 Kaptin > GO:actin cytoskeleton ; GO:0015629"] [source: PMID:10099934 "2E4 binds to filamentous (F)-actin by F-actin affinity chromatography and is eluted from F-actin affinity columns and extracted from cells with ATP."]

The location mappings cover the lamellipodium, lysosome membrane and stereocilium. [source: file:human/KPTN/KPTN-bioinformatics/mappings.txt "UniProtKB-SubCell:SL-0291 Lamellipodium > GO:lamellipodium ; GO:0030027"] [source: file:human/KPTN/KPTN-bioinformatics/mappings.txt "UniProtKB-SubCell:SL-0157 Lysosome membrane > GO:lysosomal membrane ; GO:0005765"] [source: file:human/KPTN/KPTN-bioinformatics/mappings.txt "UniProtKB-SubCell:SL-0302 Stereocilium > GO:stereocilium ; GO:0032420"]
