# PfDHODH (PYRD, PF3D7_0603300)

## Reaction and compartment

The native blood-stage enzyme oxidizes dihydroorotate to orotate. Long-chain coenzyme Q supported electron transfer. The authors localized the enzyme inside isolated parasite mitochondria by immunogold labeling and selective solubilization. The abstract supports organellar localization. GeneDB assigns the inner membrane, consistent with the class 2 enzyme, its membrane anchor and use of quinone. UniProt predicts a mitochondrial transit peptide at residues 1–23 and a transmembrane helix at 143–163. Hurt and colleagues deposited one FMN instance with parasite DHODH chain A, providing structural evidence for the cofactor. [Crystal structure, PMID:16510978](https://pubmed.ncbi.nlm.nih.gov/16510978/) · [PDB 1TV5, ligands](https://www.rcsb.org/structure/1TV5#ligands) [Native enzyme study, PMID:7727509](https://pubmed.ncbi.nlm.nih.gov/7727509/) · [UniProtKB Q08210](https://www.uniprot.org/uniprotkb/Q08210/entry)

The existing de novo pyrimidine synthesis module models this reaction as `dihydroorotate_dehydrogenase_activity` in `quinone_dhodh_variant`. Orotate feeds OMP and then UMP. PfDHODH is a clinical-stage drug target. DSM265 underwent a phase 2a study in people with malaria. Inhibitor sensitivity identifies the enzyme as a drug target, but provides no evidence that xenobiotic response is its physiological function. [Pathway study, PMID:20702404](https://pubmed.ncbi.nlm.nih.gov/20702404/) · [Clinical study, PMID:29909069](https://pubmed.ncbi.nlm.nih.gov/29909069/)

## PAINT

PANTHER 19 places Q08210 in PTHR48109:SF4. Three IBA rows descend from PTN000234184. Its two major branches include bacterial and eukaryotic enzymes. Q08210 contributes experimental evidence for the general DHODH activity and de novo nucleobase synthesis. The ribonucleotide synthesis assignment follows the same pathway through eukaryotic donors. The fourth IBA, for the mitochondrial inner membrane, originates at the narrower eukaryotic node PTN000234186 and lists Q08210 itself as a donor.

The existing PTHR48109 family review identifies the class 2 lineage as a candidate for GO:0106430. The two SF2 leaves and 134 SF4 leaves at PTN000234184 all carry class 2 quinone-DHODH subfamily names. The native quinone assay on Q08210 supports the same refinement. The electronic row independently names IPR005719, the class 2 signature. [InterPro IPR005719](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR005719/) The separate class 1 branch uses other electron acceptors. The end-product and localization assignments require no PAINT change on the evidence reviewed here. [Family assessment](../../../interpro/panther/PTHR48109/PTHR48109-review.yaml)

## Source limits

PubMed indexes the original parasite gene paper without an abstract. Its precise experimental support for the two GeneDB IDA rows remains open. Independent native-enzyme data support both biological assertions. The rodent-parasite enzyme was also purified separately. Its results provide ortholog context only. [Original gene paper, PMID:8232427](https://pubmed.ncbi.nlm.nih.gov/8232427/) · [P. berghei enzyme, PMID:1847078](https://pubmed.ncbi.nlm.nih.gov/1847078/)
