# Sal-1 ribosomal protein uS2 (PVX_111380, A5KE24)

Wong et al. identify the source of the ribosome they modeled. “Cytoplasmic ribosomes were isolated from the 3D7 strain of P. falciparum parasites maintained in human erythrocytes (Figure 1A,B).” Table 2 identifies PF3D7_1026800 (RSSA_PLAF7) as uS2, chain C of the 40S subunit. OMA identifies RSSA_PLAF7 as the one-to-one ortholog of Sal-1 A5KE24. This provides structural support for the Sal-1 assignment by homology. The experiment used native ribosomes. [PMID:24913268, Results and Table 2](../../../publications/PMID_24913268.md) · [OMA record](PVX_111380-mappings.txt)

The assembly evidence comes from yeast. Demianova et al. conclude, “We conclude that the Yst proteins are required for translation and contribute to the assembly and/or stability of the 40 S ribosomal subunit.” Ford et al. report, “Here, we show that the Rps0 proteins are required for the processing of the 20S rRNA-precursor to mature 18S rRNA, a late step in the maturation of 40S ribosomal subunits.” These experiments and the Sal-1 HAMAP assignment support the conserved assembly role. The cited Plasmodium structure captures the mature subunit and cannot establish a particular precursor-processing step for Sal-1. [PMID:8626693, abstract](../../../publications/PMID_8626693.md) · [PMID:9973221, abstract](../../../publications/PMID_9973221.md) · [Sal-1 UniProt record](PVX_111380-uniprot.txt)

Ford et al. discuss the human laminin receptor precursor as background. The study tests ribosome maturation in yeast. No evidence cited here supports transferring laminin receptor activity to Sal-1. [PMID:9973221, abstract, “Yeast homologues of p40/37-LRP are encoded by a duplicated pair of genes, RPS0A and RPS0B.”](../../../publications/PMID_9973221.md)

## Specificity of the seven electronic rows

The universal uS2 signatures on the generic ribosome row resolve the small subunit (GO:0015935). The small-subunit row adds IPR027498, whose entry specifies a eukaryotic cytosolic protein. It supports the further refinement to GO:0022627. The combined translation row also includes this signature and MF_03015, supporting cytoplasmic translation. An accepted part_of GO:0022627 already entails located_in cytoplasm. [InterPro2GO](../../../rules/arba/_interpro2go.txt) · [IPR027498 and SubCell extracts](PVX_111380-mappings.txt) · [UniRule UR000107160](../../../rules/unirule/UR000107160/UR000107160.json)

## PAINT candidate

The Sal-1 export diagnosis records no PAINT reference proteome for this organism. Release 19.0 has no accession-matched leaf for A5KE24. Its 3D7 ortholog Q8IJD4 is node AN181 (PTN000896660) in PTHR11489:SF9. The path to that leaf includes PTN000160708 and PTN000160709. The 3D7 QuickGO IBA rows trace structural constituent of ribosome, small-subunit assembly and cytosolic small-subunit membership to PTN000160708, and cytoplasmic translation to PTN000160709. If Sal-1 enters the reference set, check where its uS2 leaf sits relative to those gains before propagating the four terms. The seven current Sal-1 rows are IEA. [Site diagnosis](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md) · [3D7 IBA query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=Q8IJD4&goEvidence=ECO%3A0000318&limit=100)

To reproduce the placement with a PANTHER 19.0 release database, pass its path to the repository Python environment:

```python
from pathlib import Path
import sys
from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease(Path(sys.argv[1]))
for accession in ("A5KE24", "Q8IJD4"):
    print(accession, release.locate_accession(accession))
tree = release.tree("PTHR11489")
leaf = tree.find_leaf("UniProtKB:Q8IJD4")
print(tree.subfamily_of[leaf], [tree.ptn_of[node] for node in tree.lineage(leaf)])
```

The configured Perplexity deep-research command reported that its provider was unavailable. The primary papers, mappings and release placement were checked directly.
