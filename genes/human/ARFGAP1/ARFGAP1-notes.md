# Human ARFGAP1 evidence notes

## Enzyme and coat cycle

The rat-liver cDNA study identified the GAP that accelerates hydrolysis of ARF1-bound GTP and showed reversible targeting to the Golgi (PMID:8533093). Membrane-curvature sensing by two ALPS motifs links this activity to Golgi coat cycling (PMID:17253781). A reconstitution with purified components identified a role during cargo sorting and vesicle formation, before the final loss of coat (PMID:12379802). In primate cells, depletion and mutant rescue separated transferrin uptake from the COPI role. The authors used rat rescue constructs; the AP-2-binding mutants specifically failed to restore uptake (PMID:21499258). These results support two transport roles without implying interchangeability of ARFGAP1, ARFGAP2 and ARFGAP3.

The description for [InterPro IPR001164](https://www.ebi.ac.uk/interpro/entry/interpro/IPR001164/) includes “Proteins containing this domain include ARF1-directed GTPase-activating protein”. Its assignment is supported independently by the rat ARF1 and human LRRK2 GAP assays. Seven IntAct partners from PMID:25416956 have individual CC INTERACTION records. They are retained as interaction evidence, without inferring an additional molecular activity for each pair.

## SynGO evidence and species

Figure 1F localized ArfGAP1 in LP1 (synaptosomal membranes) and LP2 (synaptic vesicle-enriched material) from whole mouse brain. It did not measure GAP activity in a human synapse. The cellular interaction experiment used transfected HEK cells. The GAP assay and brain fractionation were separate experiments. The mouse record Q9EPJ9 has a same-paper MGI IDA synapse annotation. SynGO documents mapping experiments to the consensus human ortholog (PMID:31171447). Mouse is therefore the expected experimental species; species mapping by itself does not imply a curation error. The three human SynGO rows carry a brain extension and distinct ECO codes (0000279, 0006042, 0007719). The two IDA rows therefore share the same shorthand checklist key. [Primary study, Fig. 1F and subcellular fractionation methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC3319331/#F1). The tracked PMID:22423108 cache provides the abstract; the figure interpretation here follows inspection of the full paper.

## Family, comparators and pathway models

The PANTHER 19.0 tree places Q8N6T3 in PTHR46395:SF1. This is the only reviewed human member. The PAINT seeds all lie on the animal side of the opisthokont root. The [release-19 organism classification files](https://data.pantherdb.org/ftp/sequence_classifications/19.0/PANTHER_Sequence_Classification_files/) and pinned family tree were compared by UniProt accession. The current Swiss-Prot/InterPro membership table also lists budding yeast Gcs1 (P35197) and fission yeast O94601. In the pinned PANTHER 19.0 proteome tables, both map to PTHR45686:SF18 instead. The budding yeast PTHR46395 leaf is Sps18 (P32572, PTN000572458). Gcs1 biochemistry and localization (PMID:8816753, PMID:16452633) therefore cannot validate a root assertion in the PTHR46395 tree.

Exact-term QuickGO searches for GO:0035964 returned zero rows on human Q8N6T3, rat Q62848, mouse Q9EPJ9 and fly Q9VTX5, and 151 rows globally on 2026-12-20. COPI-coated vesicle budding is a descendant of vesicle budding (GO:0006900). The existing endocytosis and ARF signaling annotations do not convey cargo sorting into a nascent COPI vesicle. PMID:12379802 provides experimental evidence in a reconstituted mammalian system; human Reactome events include the protein as one member of a three-GAP set. The human production model [69d8496c00002213](https://amigo.geneontology.org/amigo/model/69d8496c00002213) specifies ARFGAP2 (Q8N6H7) acting on ARF1. It is a process comparator and supplies no experimental assignment to ARFGAP1. No production annoton in the local index has Q8N6T3 as its enabling product.

The existing golgi_copi_vesicle_coat module describes assembly across eukaryotes. The accompanying human module distinguishes ARF1-dependent coat recruitment from ARFGAP1-dependent cargo sorting and GTP hydrolysis. Reactome releases ARF:GDP and the cytosolic GAP set while coatomer remains on a transport-vesicle product, so the model does not require synchronous loss of the entire coat.

Manual research used the primary studies, GOA, Swiss-Prot, Reactome participant records and PANTHER above. The Falcon provider was unavailable.

## SynGO assay, COPI comparators and release checks

All three synapse rows cite Figure 1F. Qualitative immunoblotting ECO:0000279 projects to IEP in GAF, and the two IDAs encode the same fractionation separately. The tissue and species follow the SynGO convention. The blot localizes ArfGAP1 to synaptic fractions without assaying activity there.

Production model 69d8496c00002213 assigns the ARF1 G protein activity to COPI-coated vesicle budding, and places the ARFGAP2 activity in retrograde Golgi-to-ER transport. Human TMED10 carries a GO:0035964 IDA from PMID:10052452. ARFGAP1 has independent cargo-sorting and vesicle-formation evidence with purified components (PMID:12379802), so its assignment here does not depend on transferring the process annotation of ARFGAP2. PMID:21499258 supports a positive effect on transferrin uptake. The paper directly places ARFGAP1 in the AP-2 endocytic machinery. The unsigned IBA and the AP-2 core-function description are retained without creating a separate upstream regulatory claim.

The PANTHER 19.0 budding-yeast classification row for P35197 (SGD:S000002385) and fission-yeast row for O94601 (PomBase:SPCC622.14) each give PTHR45686:SF18. The InterPro inventory includes P35197 in PTHR46395:SF1. The release and inventory disagree. Root placement was assessed using the pinned release classification.
