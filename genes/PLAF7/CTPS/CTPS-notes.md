# CTP synthase in Plasmodium falciparum

PF3D7_1410200 (UniProtKB Q8ILZ3) is the 3D7 CTP synthase. The terminal amination of UTP gives CTP using ATP and glutamine. UTP and CTP each contain ribose and three phosphates. Interconversion of these nucleotides does not synthesize a free pyrimidine base. The activity and pathway are represented in the CTP production step of the de novo pyrimidine module. [Protein record](https://www.uniprot.org/uniprotkb/Q8ILZ3/entry) · [Pathway module](../../../modules/de_novo_pyrimidine_synthesis.yaml)

The primary enzyme paper reports a P. falciparum enzyme active in vitro, together with evidence for expression in parasites. Its abstract supports the species-level reaction. It does not identify the tested material as the 3D7 reference product or measure the oligomeric state of native 3D7 CTPS. [Primary study, PMID:16051382](https://pubmed.ncbi.nlm.nih.gov/16051382/)

## Seven annotations and the PANTHER donor

Four QuickGO IBAs cite the family root PTN000167473. Its CTP synthase and CTP biosynthesis statements agree with the parasite evidence. The identical-protein-binding assertion describes assembly, which is supported in other family members. For example, yeast URA8 forms substrate-dependent oligomers. This property remains a family inference for the parasite. [Family PAINT records](../../../interpro/panther/PTHR11550/PTHR11550-paint.tsv) · [Yeast enzyme, PMID:7559626](https://pubmed.ncbi.nlm.nih.gov/7559626/)

Seven branches separate the root from the 3D7 leaf PTN000900156 in SF0, with no intervening duplication or PAINT loss. The enzyme-activity and CTP-process seeds span both branches below the root. For the assembly row, human CTPS1 and CTPS2 are on the same side of the root as 3D7 and the bacterial seed is on the other side. [PANTHER 19.0 gene tree](CTPS-phylo.yaml)

The remaining root IBA assigns pyrimidine nucleobase biosynthesis. Its source is yeast URA7. The PTHR11550 review already proposes withdrawing that IBD and retaining CTP biosynthesis at the same node. The yeast gene review points to de novo CTP biosynthesis for the same reaction. The proposed change operates at the source of propagation and applies to the parasite without a separate clade loss. [Family assessment](../../../interpro/panther/PTHR11550/PTHR11550-review.yaml) · [Yeast URA7 review](../../yeast/URA7/URA7-ai-review.yaml)

## Specificity of the electronic mappings

IPR004468 identifies the CTP synthase family and IPR017456 its N-terminal domain. Both entries describe “catalysing the synthesis of CTP from UTP by amination of the pyrimidine ring at the 4-position”. This supports refinement of the mapped pyrimidine nucleotide process to CTP biosynthesis. [IPR004468](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR004468/) · [IPR017456](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR017456/)

The Q8ILZ3 record assigns the reaction computationally and includes a PROSITE caution about feature annotation. The parasite activity assay supports the enzyme assignment independently. The review makes no assignment of a particular catalytic residue. [UniProt record](CTPS-uniprot.txt) · [Parasite enzyme study](https://pubmed.ncbi.nlm.nih.gov/16051382/)
