# Orotate phosphoribosyltransferase in P. falciparum 3D7

PF3D7_0512700 (OPRT, Q8I3Y0) encodes the fifth enzyme of de novo UMP biosynthesis. Its product is orotidine monophosphate (OMP). The next enzyme, OMP decarboxylase (Q8IJH3), forms UMP. Both activities occur in one chain in human UMPS. The parasite encodes the two activities separately. [3D7 OPRT](https://www.ncbi.nlm.nih.gov/gene/812941) · [3D7 pathway module](../../../modules/de_novo_pyrimidine_synthesis.yaml)

Krungkrai and colleagues characterized the parasite transferase and detected a dimer of its subunits. Their later study identified a native OPRT–OMP decarboxylase complex and supported a 2:2 assembly. The two observations concern different levels of assembly. The abstracts report species-level experiments and do not specify the 3D7 strain. They provide no compartment-resolved microscopy or fractionation. [PfOPRT biochemistry, PMID 15003844](https://pubmed.ncbi.nlm.nih.gov/15003844/) · [Enzyme complex, PMID 15683248](https://pubmed.ncbi.nlm.nih.gov/15683248/)

The reference protein links the orotate-to-OMP step UER00119 to UniPathway UPA00070. The GOA mapping on 20 December 2026 reads

> UniPathway:UPA00070 UMP biosynthesis via de novo pathway > GO:'de novo' UMP biosynthetic process ; GO:0044205

[3D7 UniProt record](OPRT-uniprot.txt) · [UniPathway mapping](https://ftp.ebi.ac.uk/pub/databases/GO/goa/external2go/unipathway2go)

## PAINT coverage

The PANTHER 19.0 lineage runs from PTN002928258 through PTN002319175 to the 3D7 leaf PTN001060237 without a duplication. Five IBA rows in the QuickGO snapshot derive from that root. Fungal and bacterial donors support the transferase and de novo pyrimidine pathway. The phosphorylation state distinguishes the two similarly named product classes. The two budding yeast seed genes URA5 and URA10 produce a nucleotide. Their placement supplies no biochemical basis for transferring ribonucleoside synthesis. For the cytoplasm row, the sole donor is bacterial PyrE. That supports a broad compartment assignment with limited resolution in the parasite. [QuickGO rows](OPRT-goa.tsv) · [PANTHER tree and donors](OPRT-phylo.yaml)

The existing PTHR46683 family review recommends retiring the GO:0046132 IBD at PTN002928258. This 3D7 review supports that request and the family review’s GO:0044205 scope for catalytic members. The de novo UMP annotation on Q8I3Y0 currently comes from UniPathway. PF3D7_0512700 supplies parasite biochemical evidence for PAINT to consider. [Family assessment](../../../interpro/panther/PTHR46683/PTHR46683-review.yaml) · [Yeast URA5 precedent](../../yeast/URA5/URA5-ai-review.yaml)
