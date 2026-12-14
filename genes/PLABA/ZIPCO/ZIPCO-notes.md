# ZIPCO in Plasmodium berghei ANKA

PbZIPCO is A0A509AFM3 (PBANKA_0506500, called PBANKA_050650 in the 2014 paper). Swiss-Prot entry version 22 assigns it to the ZIP family (IPR003689) and PANTHER PTHR11040:SF198. The 14 December 2026 QuickGO snapshot has seven IEA rows, including two from TreeGrafter, and zero experimental or IBA rows. [UniProt](https://www.uniprot.org/uniprotkb/A0A509AFM3/entry) · [QuickGO](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=A0A509AFM3)

## Evidence in the focal organism

Sahu et al. identify the ZIP family signature in Figure 1. In liver-stage schizonts, the ZIPCO signal overlaps regions of the MSP-1-labelled parasite plasma membrane (Figure 4B). This supports a direct cellular-component annotation. The paper describes the localization as predominant, allowing for intracellular signal. The UniProt location comment traces back to the same experiment. [PMID:25257508](https://pmc.ncbi.nlm.nih.gov/articles/PMC4237467/)

The physiological evidence links ZIPCO to iron and zinc availability. The authors describe the inference from those observations to transport of either ion as indirect. The paper gives no PbZIPCO-specific measurement of transmembrane flux, substrate preference or transport direction. The two zinc-specific assertions can therefore be generalized consistently. The developmental phenotype supplies biological context for the transporter. [Primary study, Results and Discussion](https://doi.org/10.15252/emmm.201403868)

## Phylogenetic evidence and candidate PAINT request

In the PANTHER 19 tree for PTHR11040, PTN000867806 is the terminal node for *P. falciparum* PF3D7_1022300 (Q8IJI1), the WITH/FROM value on both PbZIPCO TreeGrafter rows. PTN000867806 lists metal ion transmembrane transporter activity (GO:0046873) in its molecular function GO slim. Its biological process GO slim lists monoatomic cation transmembrane transport (GO:0098655). Neither zinc-specific term appears in its GO-slim lists. Those lists and the QuickGO annotation export are distinct records. [PANTHER family tree data](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11040)

QuickGO reports two IBA terms on Q8IJI1. The membrane term (GO:0016020) comes through PTN000115815. Manganese ion transmembrane transporter activity (GO:0005384) comes through PTN008510849 with budding yeast ATX2 (SGD:S000005605). ATX2's experimental manganese row is IMP. The project survey found no *P. berghei* leaf in the PAINT reference taxon set. If PbZIPCO were placed alongside Q8IJI1 below both nodes, membrane and manganese activity would be candidates for inheritance, subject to branch review. [Ortholog annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q8IJI1) · [ATX2 annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q12067) · [Taxon survey](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)

**Candidate request for PAINT.** Check the substrate assigned at PTN008510849 against the yeast evidence and the available Plasmodium evidence. Reconcile that assignment with the two zinc-specific electronic transfers through PTN000867806. A branch assertion for the metal ion class fits the evidence available for PbZIPCO. Separately, Figure 4B supports experimental curation of parasite plasma membrane in *P. berghei*. [Primary study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4237467/)
