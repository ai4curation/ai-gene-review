# SSAT in Cryptosporidium parvum Iowa II

CpSSAT is the product of cgd4_4000 (Q5CPU3). Two primary studies address different questions. Yarlett and colleagues measured polyamine back-conversion in C. parvum in 1997. Their 2007 study identified the reaction catalyzed by the purified enzyme and localized endogenous activity by fractionation. [1997 pathway study](https://pubmed.ncbi.nlm.nih.gov/9274865/) · [2007 enzyme study](https://doi.org/10.1016/j.molbiopara.2007.01.004) · [UniProt record](SSAT-uniprot.txt)

## Reaction and pathway direction

Figure 4 of the 2007 paper identifies N1-acetylspermine as the product by comparison with an authentic standard. Table 1 reports catalytic efficiencies for spermine and spermidine of 820,000 and 24,000 M⁻¹ s⁻¹, respectively. Both are substrates. Acetylation prepares each for the subsequent oxidase step. The 1997 study places putrescine downstream of spermine and spermidine. The UniPathway assignment on Q5CPU3 specifies a different reaction that consumes putrescine to produce N-acetylputrescine. Neither study supplies evidence for that assignment. [Enzyme study, Fig. 4 and Table 1](https://doi.org/10.1016/j.molbiopara.2007.01.004) · [Pathway study](https://pubmed.ncbi.nlm.nih.gov/9274865/) · [UniProt pathway statement](SSAT-uniprot.txt)

## Localization

In section 3.3 of the enzyme study, the non-sedimentable fraction contained 85% of the recovered sporozoite SSAT activity. The authors interpret this distribution as cytosolic. This result refines the experimental cytoplasm annotation. The electronic row derives from the broader Swiss-Prot cytoplasm label SL-0086. [Enzyme study, section 3.3](https://doi.org/10.1016/j.molbiopara.2007.01.004)

## Candidate PAINT request

The Iowa II coverage diagnostic found zero leaf GAF and QuickGO IBA rows for taxon 353152. Q5CPU3 appears in the PTHR43420 member table without a subfamily assignment. In the PANTHER 19.0 snapshot dated 2026-08-28, TreeGrafter identifies AN0 as PTN002459413. The root carries an IBD assertion for N-acetyltransferase activity (GO:0008080), with P9WQG9, O53504, P39909 and P37664 as seeds. The two other IBD rows in this family sit at internal nodes and concern different reactions. A future Iowa II tree placement would let a curator check inheritance of the broad root activity. The substrate-specific assignment already has direct experimental support in C. parvum. [Iowa II diagnostic](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md) · [Family members](../../../interpro/panther/PTHR43420/PTHR43420-entries.csv) · [TreeGrafter](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) · [IBD file](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf)
