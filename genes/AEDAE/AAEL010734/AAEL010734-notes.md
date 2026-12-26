# Aedes aegypti DHPAA synthase (AAEL010734, Q16S21)

## Which protein was measured?

The reviewed UniProt entry links its ORF name AAEL010734 to GenBank EAT37247.1. Its current VectorBase cross-reference is AAEL022306. AAEL010735 is the closely related synthase discussed alongside AAEL010734 in the literature. It must be distinguished when tracing an experimental result. [UniProt Q16S21](https://www.uniprot.org/uniprotkb/Q16S21/entry) · [Chen et al., 2025](https://pubmed.ncbi.nlm.nih.gov/40368886/)

Vavricka et al. identified the aldehyde product of **EAT37246**. They explicitly inferred the same activity for **EAT37247** from sequence identity. This distinction is visible in the Results although the abstract describes one mosquito enzyme. The evidence supports GO:0106425 on Q16S21. The EXP evidence code on its literature row merits checking. The synthesis of the aldehyde from L-DOPA also explains why transfer of the conventional amine-forming decarboxylase function is misleading. [Vavricka et al., 2011, Results, Fig. 3–5](https://pubmed.ncbi.nlm.nih.gov/21283636/)

## Cuticle evidence and its limits

Chen et al. name transcript XM_001661007. The archived RefSeq record links that transcript to GeneID 5573809, the GeneID on Q16S21. Electron microscopy documented defects in formation of the larval endocuticle and exocuticle. This supports the cuticle-development annotation. The morphology does not establish the precise intracellular location of the enzyme or distinguish the contributions of the two close homologs. The 2025 study adds mosquito cuticle chemistry, while its PLP-bound crystal structure is from Drosophila. [Chen et al., 2019](https://pubmed.ncbi.nlm.nih.gov/31234914/) · [RefSeq XM_001661007.2](https://www.ncbi.nlm.nih.gov/nuccore/XM_001661007.2) · [Chen et al., 2025](https://pubmed.ncbi.nlm.nih.gov/40368886/)

## Candidate PAINT request

The Q16S21 GOA export contains ten annotations and no IBA. The two TreeGrafter rows on GO:0004058 and GO:0006584 both cite PTN008532241. UniProt assigns Q16S21 to the DHPAA synthase subfamily PTHR11999:SF60. In the family PAINT record, PTN002634081 gains GO:0106425 from the Drosophila amd seed FBgn0000075 and carries explicit IRD losses for both transferred terms. Ask PAINT to check the Aedes placement against that node when the taxon is included. Subfamily membership alone does not establish the placement of a missing Aedes leaf. [PTHR11999 PAINT record](../../../interpro/panther/PTHR11999/PTHR11999-paint.tsv)

## Accession and cuticle evidence on re-review

The 2011 Introduction names EAT37247 as the investigated protein. Figures 3–5 and the accompanying Results assign the aldehyde identification to EAT37246 and infer EAT37247 activity. UniProt's experimental attribution therefore needs confirmation against the expressed construct. The paper reports an Asn/Tyr difference at position 235 in its historical protein sequences. [Vavricka et al.](https://pubmed.ncbi.nlm.nih.gov/21283636/)

The larval paper ties XM_001661007 to its qPCR assay. It gives no accession for the dsRNA fragment, leaving paralog specificity open. Its description of cuticle composition and layer defects supports chitin-based cuticle development. The later adult TEM result also shows a thinner endocuticle after AeDHPAAS knockdown. [Chen et al., 2019](https://pubmed.ncbi.nlm.nih.gov/31234914/) · [Chen et al., 2025](https://pubmed.ncbi.nlm.nih.gov/40368886/) · [Archived RefSeq](https://www.ncbi.nlm.nih.gov/nuccore/XM_001661007.2)

The PANTHER entries place Q16S21 and the Drosophila amd seed P18486 in SF60. That supports the placement query while the Aedes leaf is absent from the PAINT export. [PTHR11999 entries](../../../interpro/panther/PTHR11999/PTHR11999-entries.csv)


## Mapping the reported isolates to Q16S21

In the deposited Q16S21 sequence, residues 82, 83 and 195 are Phe, Tyr and Asn, respectively. Position 235 is Asn. These positions use one-based numbering in the gene-folder UniProt sequence. PMID:40368886 distinguishes the synthase from the conventional decarboxylase at the first three positions. This supports the synthase annotation independently of the 2011 construct label.

In the 2011 Results, both EAT37246 and EAT37247 are mapped to AAEL010735 in the same sentence. The authors describe Asn235 for EAT37246 and Tyr235 for EAT37247, yet Q16S21 carries Asn235 and has an EAT37247.1 cross-reference. Sequence identity at that position alone cannot identify the expressed construct. Checking the original accession versions and construct record would clarify the experimental evidence code. [2011 product study](https://pubmed.ncbi.nlm.nih.gov/21283636/) [2025 comparison](https://pubmed.ncbi.nlm.nih.gov/40368886/)
