# cgd6_930 (Q5CXI8)

## Sequence and rule evidence

Q5CXI8 is an Iowa II protein in the KsgA/Dim1 family of small-subunit rRNA adenine dimethylases. Its UniProt entry records the dimethylase family IPR011530, the rRNA adenine methylase N-terminal domain IPR020598 and PROSITE profile PS51689. The broader KsgA/Erm match alone would not identify the ribosomal subunit. [UniProt Q5CXI8](https://www.uniprot.org/uniprotkb/Q5CXI8/entry), [InterPro IPR011530](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR011530/), [InterPro IPR020598](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR020598/)

UniProt flags the source whole-genome shotgun entry EAK89780.1 as preliminary. The binding-site coordinates refer to that deposited sequence. [UniProt Q5CXI8](https://www.uniprot.org/uniprotkb/Q5CXI8/entry)

UniRule UR000413377 uses PS51689 to recognize the ribosomal RNA adenine N6-methyltransferase family and assigns rRNA adenine dimethylase activity as well as RNA binding. The binding consequent is GO:0003723 RNA binding. The methyltransferase consequent specifies the substrate of the chemical reaction. IPR020598 identifies the N-terminal domain of rRNA adenine methylases, and IPR011530 identifies the ribosomal RNA adenine dimethylase family. Both signatures support methylation as the relevant rRNA modification. [UniRule UR000413377](https://www.uniprot.org/unirule/UR000413377), [PROSITE PS51689](https://prosite.expasy.org/PS51689)

## Phylogenetic placement

PANTHER family PTHR11727 has ancestral gains for rRNA adenine dimethylase activity and rRNA methylation at PTN000197843. Both gains have experimental seeds from bacterial KsgA (P06992), human DIMT1 (Q9UNQ2) and human mitochondrial TFB1M (Q8WVM0). These seeds share chemistry across distinct ribosomal substrates. The fungal loss of both terms at PTN001712033 lies outside the Iowa II sequence's graft path. [Family PAINT assertions](../../../interpro/panther/PTHR11727/PTHR11727-paint.tsv)

TreeGrafter assigns Q5CXI8 to PTN000919719 in PTHR11727:SF7. This is a *Plasmodium falciparum* leaf, downstream of the duplication at PTN001366253 and the alveolate node PTN000197894. PANTHER v20 has no *Cryptosporidium* leaf in this family. TreeGrafter's placement is electronic evidence for the ancestral chemistry. The submitted Iowa II annotations include no direct IBA. The mitochondrial-matrix gain at PTN000197910 and the human nucleolar gain at PTN000919679 do not lie on this graft path. PTN000919725, the other nucleolus gain seeded by Q585P9, is also absent from the ancestral path to PTN000919719. [PANTHER family tree](https://www.pantherdb.org/panther/family.do?clsAccession=PTHR11727)

## Primary evidence and limits

Shen and colleagues compared human wild-type DIMT1 with a catalytically inactive variant. Expression of the variant reduced 18S rRNA dimethylation, while its effect on 40S abundance differed from its effect on methylation. [PMID:32616653](https://pubmed.ncbi.nlm.nih.gov/32616653/)

Zorbas and colleagues mapped small-subunit rRNA dimethylation and pre-rRNA processing in human cells. They distinguished the requirement for the enzyme in processing from the requirement for its catalytic activity. Even yeast and human homologs methylate their substrates in different compartments. [PMID:25851604](https://pubmed.ncbi.nlm.nih.gov/25851604/)

The Iowa genome study reported loss of the mitochondrial genome and the apicoplast. This favors a nuclear-encoded small-subunit rRNA substrate over a mitochondrially encoded one. It does not locate the enzyme within the cell or identify a modified Iowa II nucleotide. [PMID:15044751](https://pubmed.ncbi.nlm.nih.gov/15044751/)

A Europe PMC search on 2026-12-20 for `cgd6_930`, `Q5CXI8`, or `Cryptosporidium` with `DIMT1` or `Dim1` in titles or abstracts returned no locus-specific study. The proposed chemistry rests on sequence signatures and the ancestral PAINT gains. The independent role of human DIMT1 in assembly is unresolved for Q5CXI8.
