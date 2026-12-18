# Human DPCD

## Binding and cilium formation

Seven human GOA interaction rows name the same partner, RUVBL2 (Q9Y230). Population-scale two-hybrid and affinity-purification studies identify contacts or co-complex membership. Dos Santos Morais and colleagues tested purified proteins and observed DPCD binding the RUVBL1/2 ring. Mao and colleagues mapped high-affinity binding to RUVBL2 domain II and identified DPCD as an R2TP adaptor that regulates Akt phosphorylation during primary cilium formation. In Figure 2F–G, structured illumination microscopy localizes DPCD to CEP152-positive centrosomes with a knockout antibody control. In Figure 2K–O the knockout delays CP110 removal and ciliation. Ciliation frequency catches up to wild type by 72 hours. Figure 5E shows that replacing four linker lysines with glutamate disrupts RUVBL binding, whereas arginine replacement preserves it. [Biophysical study](https://pubmed.ncbi.nlm.nih.gov/35901867/) · [Primary ciliogenesis study](https://pubmed.ncbi.nlm.nih.gov/38306274/) · [Author-hosted full paper](https://lab.walidhoury.com/paper/2024/Mao_Cell%20Reports_DPCD_2024.pdf)

DPCD also binds a human RUVBL1/2 ring occupied by DNAAF19. Cryo-EM places the DPCD interdomain linker against RUVBL2. The resolution limits interpretation of individual side-chain contacts. Mouse Dpcd loss reduces selected inner dynein arm heavy chains in ependymal cilia. Those organelles show reduced beat amplitude. The measurements support an inner-arm assembly role in mouse and an orthology-based assignment in human. An earlier study showed increasing DPCD expression as human airway cells differentiated. Sequencing 51 patients in that study did not establish human disease causation. [Human complex](https://pubmed.ncbi.nlm.nih.gov/42837447/) · [Mouse dynein study](https://pubmed.ncbi.nlm.nih.gov/40719343/) · [Human airway and patient study](https://pubmed.ncbi.nlm.nih.gov/14630615/)

The human sperm proteome study used isolated nuclei and assessed their purity by light and electron microscopy. UniProt assigns DPCD to the resulting catalogue. The abstract does not enumerate the peptide identifications, and a full-text request records the outstanding accession check. [Sperm nuclear proteomics](https://pubmed.ncbi.nlm.nih.gov/21630459/)

## RUVBL2 two-hybrid records

- IntAct EBI-757783 identifies DPCD and RUVBL2 by two-hybrid pooling. [EBI-757783](https://www.ebi.ac.uk/intact/interaction/EBI-757783)
- IntAct records the DPCD–RUVBL2 two-hybrid array (EBI-10478121) and validation (EBI-10612458). [EBI-10478121](https://www.ebi.ac.uk/intact/interaction/EBI-10478121) · [EBI-10612458](https://www.ebi.ac.uk/intact/interaction/EBI-10612458)
- HuRI reports a DPCD–RUVBL2 two-hybrid array (EBI-22872919) and validation (EBI-24337455). [EBI-22872919](https://www.ebi.ac.uk/intact/interaction/EBI-22872919) · [EBI-24337455](https://www.ebi.ac.uk/intact/interaction/EBI-24337455)

## RUVBL2 affinity-purification records

- BioPlex interaction EBI-21705627 records DPCD and RUVBL2 in an anti-tag coimmunoprecipitation. [IntAct interaction](https://www.ebi.ac.uk/intact/interaction/EBI-21705627)
- BioPlex interactions EBI-54636827 and EBI-54899228 each record the DPCD–RUVBL2 pair by anti-tag coimmunoprecipitation. [IntAct interaction](https://www.ebi.ac.uk/intact/interaction/EBI-54636827)
- OpenCell affinity-capture record 3368755 identifies RUVBL2 as bait and DPCD as prey. [BioGRID OpenCell record](https://thebiogrid.org/interaction/3368755/ruvbl2-dpcd.html)
- Edge 624926 in the U2OS AP-MS network links RUVBL2 (node 555676) to DPCD (node 599800). [Authors’ U2OS network](https://www.ndexbio.org/viewer/networks/95bc75d5-d1d1-11ee-8a40-005056ae23aa)

## PANTHER release 19.0

The 37 reference tree leaves from 35 species are all in SF1. Human residues 133–140 map to alignment columns 132–139 (one-based). The exact NKKYYKKF linker occurs in 20 of 37 sequences, including human, mouse and zebrafish. All 37 retain Lys135 and Tyr136 at the homologous columns. The BATDJ sequence has NKKYFARI at those columns. Pairwise conservation establishes a plausible RUVBL-contact surface, while experiments in individual lineages are needed to determine the client and the cellular location. [Structure and comparative analysis](https://pubmed.ncbi.nlm.nih.gov/42837447/)

PAINT places three gains at PTN001276686 and two losses on the BATDJ leaf. The human GOA export contains eight rows and no IBA. The family assertions and their human seed are recorded separately in the family review. Manual research used primary articles, the PANTHER release alignment and the original microscopy and rescue experiments. Falcon and the Perplexity fallback were unavailable.

## Human annotation and family seed check, 18 December 2026

QuickGO returned eight annotations for Q9BVM2, seven IntAct protein-binding rows and the sperm-nucleus row. An exact query for GO:0005813, GO:0030674, GO:1902017 and GO:1902857 returned zero rows. Searching descendants of GO:1902017 also returned zero. The GO Consortium gene endpoint independently returned the same eight annotations. [QuickGO gene query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=UniProtKB%3AQ9BVM2&limit=100) · [QuickGO exact terms](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=UniProtKB%3AQ9BVM2&goId=GO%3A0005813%2CGO%3A0030674%2CGO%3A1902017%2CGO%3A1902857&goUsage=exact) · [GO gene associations](https://api.geneontology.org/api/bioentity/gene/UniProtKB:Q9BVM2/function?rows=100)

The PANTHER 19.0 IBD file, generated on 28 August 2026, contains three 3 August assertions on ancestral node PTN001276686. Each names Q9BVM2 in WITH/FROM. Their subject is the ancestral node and their reference is GO_REF:0000033. They give no human experimental reference or annotation identifier. The two public gene datasets therefore establish an export discrepancy but do not distinguish a retired seed annotation from an unpublished or unsynchronized one. NEW refers here to the human GOA rows reviewed. The primary-cilium proposal is also narrower than the ancestral regulatory term. [PAINT family records](../../../interpro/panther/PTHR31921/PTHR31921-paint.tsv)

The mouse localization figure legend describes co-staining of Dpcd and acetylated tubulin in ventricular ependyma. Whether the ciliary Dpcd staining clears in matched knockout sections remains an open figure check. The evidence supports an orthology inference distinct from the human RPE-1 centrosome experiment. [Yamamoto et al., localization figure](https://www.researchgate.net/publication/394066109_Dpcd_Induces_Hydrocephalus_Because_of_Partial_Defects_in_the_Inner_Dynein_Arms_With_Abnormal_Ciliary_Motility)

The linker report maps all eight human residues through the full-length release sequence and gives every leaf. The Perplexity retry on 18 December also returned provider unavailable. [Per-leaf linker alignment](DPCD-bioinformatics/RESULTS.md)
