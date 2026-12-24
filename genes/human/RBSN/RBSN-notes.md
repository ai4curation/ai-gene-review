# Rabenosyn-5 and endosomal sorting

The full-length human protein joins two kinds of signal on early endosomes. It recognizes PI3P through its FYVE domain and binds Rab GTPases. Removing Rabenosyn-5 from cytosol inhibited fusion, and the biochemical isolation of a complex with VPS45 explained how VPS45 could be recruited by Rab5. A second Rab-binding site accommodates Rab4. Perturbation of this interaction altered transferrin recycling. [Fusion and recruitment](https://pubmed.ncbi.nlm.nih.gov/11062261/) · [Rab4-dependent recycling](https://pubmed.ncbi.nlm.nih.gov/11788822/) · [Rab recognition](https://pubmed.ncbi.nlm.nih.gov/16034420/)

Disease-associated FYVE variants separated PI3P recognition and delivery to early endosomes from some recycling phenotypes. The shorter splice product changes residues 200–208 and lacks residues 209–784, interrupting the FYVE domain and eliminating the C-terminal Rab- and EHD1-binding regions. Its trafficking activity has not been demonstrated. [Patient-cell study](https://pubmed.ncbi.nlm.nih.gov/35652444/) · [UniProt isoforms](https://www.uniprot.org/uniprotkb/Q9H1K0/entry)

The EHD study mapped the first two NPF motifs to the EH domain of EHD1. Figure 2A tested full-length EHD3, whereas the isolated domain in this comparison belonged to EHD1. Larger interaction maps corroborate physical associations but cannot establish the binding site from co-purification. Rabenosyn-5 depletion also perturbed the retrograde return of the mannose 6-phosphate receptor. Golgi fragmentation and retention of cathepsin D occurred downstream of the transport defect. [EHD study, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC404033/#F2) · [Retrograde traffic](https://pubmed.ncbi.nlm.nih.gov/19139087/)

The imaging study distinguished early endosomes close to the cell surface from the plasma membrane itself. The primary exosome paper's abstract describes fractionation and mass spectrometry. It does not identify the RBSN peptide or the fraction where it was detected. [Imaging](https://pubmed.ncbi.nlm.nih.gov/22308388/) · [Exosome proteomics](https://pubmed.ncbi.nlm.nih.gov/18570454/)

## Source records

Reactome inputs and outputs from the human events carry the compartment of the RBSN participant. [EHD interaction](https://reactome.org/ContentService/data/query/R-HSA-1011576) · [VPS45 interaction](https://reactome.org/ContentService/data/query/R-HSA-1011600)

- R-HSA-1011576 | ZFYVE20 [endosome membrane] | C-terminal EH domain containing proteins:Rabenosyn-5 [endosome membrane]
- R-HSA-1011600 | ZFYVE20 [endosome membrane] | Rabenosyn-5:VPS-45 [endosome membrane]

Human interaction records below give the paired molecules, publication and interaction identifier from the IntAct PSI-MI export. [IntAct query](https://www.ebi.ac.uk/intact/search?query=Q9H1K0)

- uniprotkb:P20338 | uniprotkb:Q9H1K0 | pubmed:29997244|imex:IM-26441|doi:10.15252/msb.20178071 | intact:EBI-20734193|imex:IM-26441-575
- uniprotkb:P20338 | uniprotkb:Q9H1K0 | pubmed:32296183|imex:IM-25472 | intact:EBI-24959798|imex:IM-25472-17803
- uniprotkb:Q9H1K0 | uniprotkb:Q9H4M9 | pubmed:28514442|doi:10.1038/nature22366|imex:IM-25778 | intact:EBI-21777075|imex:IM-25778-7027
- uniprotkb:Q9H1K0 | uniprotkb:Q9H4M9 | pubmed:33961781|imex:IM-29278|doi:10.1016/j.cell.2021.04.011 | intact:EBI-54698109|imex:IM-29278-7091
- uniprotkb:Q9H1K0 | uniprotkb:Q9NRW7 | pubmed:28514442|doi:10.1038/nature22366|imex:IM-25778 | intact:EBI-21777075|imex:IM-25778-7027
- uniprotkb:Q9H1K0 | uniprotkb:Q9NRW7 | pubmed:33961781|imex:IM-29278|doi:10.1016/j.cell.2021.04.011 | intact:EBI-54698109|imex:IM-29278-7091
- uniprotkb:Q9H1K0 | uniprotkb:Q9NZN3 | pubmed:28514442|doi:10.1038/nature22366|imex:IM-25778 | intact:EBI-21777075|imex:IM-25778-7027
- uniprotkb:Q9H1K0 | uniprotkb:Q9NZN3 | pubmed:33961781|imex:IM-29278|doi:10.1016/j.cell.2021.04.011 | intact:EBI-54698109|imex:IM-29278-7091
- uniprotkb:Q9NRW7 | uniprotkb:Q9H1K0 | imex:IM-23318|pubmed:25416956 | intact:EBI-10617386|imex:IM-23318-41859

Mouse Rbsn Q80Y56 | GO:0031267 | IPI | PMID:20534488 | Rab5c P35278 and Rab5a Q9CQD1

[Mouse experimental annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q80Y56&goId=GO:0031267)

## Endocytic recycling comparator check

An exact human QuickGO query for GO:0032456 on 2026-12-24 returned four EHD1 rows, including IMP from PMID:15020713. RAB11FIP3, another Rab effector in the recycling pathway, also carries the term, including IMP from PMID:20026645. RAB11A supplied an independent positive control. The same query returned zero RBSN rows. The RBSN proposal rests on the cargo-return assay and mapped EHD1 interaction in PMID:15020713 and the Rab4-dependent sorting result in PMID:11788822. Endosomal fusion remains independently supported by PMID:11062261. [EHD1 exact-term annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q9H4M9&goId=GO%3A0032456&goUsage=exact&taxonId=9606)
