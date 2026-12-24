# Human TRNT1 source checks

TRNT1 has Mitochondria as its main subcellular location in the Human Protein Atlas. [Atlas record](https://www.proteinatlas.org/ENSG00000072756-TRNT1/subcellular)

Supplemental Table S1B lists TRNT1 (Q96Q11) in the high-confidence human mitochondrial proteome (MitoCoP). The gene appears in the MitoCoP worksheet, row 1094. The independent immunofluorescence study reports nuclear and cytosolic pools as well. [MitoCoP Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S1550413121005295-mmc2.xlsx) · [Fibroblast observations](https://pubmed.ncbi.nlm.nih.gov/27317422/)

Reactome R-HSA-5696807 assigns the TRNT1 CCA-addition event to the nucleoplasm. [Event compartment](https://reactome.org/ContentService/data/query/R-HSA-5696807)

Reactome R-HSA-6786881 assigns the TRNT1 CCA-addition event to the mitochondrial matrix. [Event compartment](https://reactome.org/ContentService/data/query/R-HSA-6786881)

IPR002646 describes a shared catalytic head. Its entry says “This group includes nucleic acid independent RNA polymerases, such as polynucleotide adenylyltransferase” and includes both poly(A) polymerases and CCA-adding enzymes. This signature alone cannot distinguish their RNA substrates. ARBA00027606 assigns GO:0001680. In its first condition set a eukaryotic protein must match IPR002646 and IPR043519. [InterPro entry](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR002646/) · [ARBA rule](https://rest.uniprot.org/arba/ARBA00027606.json)

GO:0034062 requires a nucleic acid template. The two Reactome event descriptions explicitly specify template-independent polymerization. GO:0072344 ends at release of the stalled ribosome. The RQC papers place CCA repair on the released tRNA, after cleavage. The production GO-CAM models TRNT1 as the enzyme that restores CCA. [GO polymerase definition](https://www.ebi.ac.uk/QuickGO/term/GO:0034062) · [Ribosome rescue definition](https://www.ebi.ac.uk/QuickGO/term/GO:0072344) · [GO-CAM](https://amigo.geneontology.org/amigo/model/63f809ec00000701)
