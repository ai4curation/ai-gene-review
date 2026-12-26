# PvENT1 (NT1, PVX_083260)

## Transport and ligand recognition

Deniskin et al. identified the assayed reference sequence as Sal-1. “The substrate and inhibitor profiles described above are for the PvENT1 amino acid sequence encoded by the gene from the El Salvador I isolate (Carlton et al., 2008).” [PMID:26862473, Results §3.5](https://pubmed.ncbi.nlm.nih.gov/26862473/)

The experiment measured uptake of a purine nucleoside and a pyrimidine nucleoside. “We expressed a yeast codon-optimized PvENT1 gene in Saccharomyces cerevisiae. PvENT1-expressing yeast imported both purines ([(3)H]adenosine) and pyrimidines ([(3)H]uridine), whereas wild type (fui1Δ) yeast did not.” The results and empty-vector controls are in Figure 1B–C. [PMID:26862473, Abstract and Results §3.1](https://pubmed.ncbi.nlm.nih.gov/26862473/)

The other compounds were tested as competitors. The authors identify the limit of that measurement. “Unfortunately, due to financial constraints we did not have radiolabeled versions of all of the test substances to demonstrate that they were all transported into the yeast via PvENT1.” A later comparison independently measured ligand binding. “Notably, compared with PfENT1, PvENT1 exhibited a greater binding affinity for guanosine (approximately 49.3 μM) but a lower binding affinity for inosine (approximately 146 μM) (Fig. 1, C and D).” Whether PvENT1 translocates these two ligands remains a separate question. [PMID:26862473, Results §3.2](https://pubmed.ncbi.nlm.nih.gov/26862473/) · [PMID:39725030, Figure 1](https://pubmed.ncbi.nlm.nih.gov/39725030/)

## Membrane assignment

The microscopy identifies the membrane in the ortholog donor, P. falciparum. “Deconvolution and immunoelectron microscopy using these monospecific antibodies revealed that PfNT1 localizes predominantly, if not exclusively, to the plasma membrane of the parasite and not to the parasitophorous vacuolar or erythrocyte membranes.” The PvENT1 assay establishes transport in yeast. Its authors wrote, “We assume that the PvENT1 protein trafficked to the yeast plasma membrane but we did not explicitly demonstrate this.” The native Sal-1 compartment remains an inference. [PMID:11682491, Abstract](https://pubmed.ncbi.nlm.nih.gov/11682491/) · [PMID:26862473, Results §3.1](https://pubmed.ncbi.nlm.nih.gov/26862473/)

## PAINT and QuickGO

QuickGO returned four IEA rows for A5K8B0 (taxon 126793) on 2026-12-26. The combined-method activity and plasma-membrane rows both name TreeGrafter node PTN000817718. The other two rows come from InterPro2GO. The gene's GOA table preserves the qualifiers, source IDs and release dates. The exact mappings are in NT1-mappings.txt.

Both PvENT1 (A5K8B0) and PfNT1 (Q8IDM6) are classified in PTHR10332:SF10 in the repository family member table. In the PANTHER 19.0 reference tree, PTN000817718 is the PfNT1 leaf (AN358). A5K8B0 is absent from that tree. In the PAINT 19.0 IBD release of 2026-08-28, ancestor PTN000035696 carries GO:0005337 and GO:0005886, with Q8IDM6 among the seeds for each. The TreeGrafter export lists both terms on AN358. These facts explain how Sal-1 receives family-based electronic annotations without a corresponding IBA row.

**Candidate curation request.** Record the direct Sal-1 uptake evidence for GO:0005337 and GO:1901642. If Sal-1 joins the PAINT reference set, check inheritance of GO:0005337 and GO:0005886 from PTN000035696 in the updated tree. The first term has independent Sal-1 activity evidence; support for plasma membrane is comparative. GO:1901642 comes from the InterPro mapping and is absent from the TreeGrafter row.
