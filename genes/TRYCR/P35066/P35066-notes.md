# Histone H2A in T. cruzi

## Sequence and sources

X67287 encodes CAA47703.2. The annotated genomic CDS (positions 220–627, 1-based inclusive) translates exactly to the 135 residues of UniProt P35066. The cloning paper identifies the gene and its transcript. It does not measure dimerization, nucleosome assembly or a particular DNA contact in this species. [Sequence deposit](https://www.ebi.ac.uk/ena/browser/view/X67287) · [Cloning paper](https://pubmed.ncbi.nlm.nih.gov/8078513/) · [UniProt P35066](https://www.uniprot.org/uniprotkb/P35066/entry)

The UniProt record describes a canonical H2A–H2B heterodimer in the histone octamer around which DNA wraps. A T. brucei nucleosome structure independently supports the conserved architecture. It also shows local differences in DNA contacts. I have used it to support the family-level interpretation without transferring individual contacts or binding strengths to T. cruzi. [Kinetoplastid nucleosome structure](https://pubmed.ncbi.nlm.nih.gov/37427792/)

## PAINT coverage

A search of the release 19.0 tree index returned no leaf for P35066. UniProt assigns PTHR23430. The PAINT snapshot of 2026-08-28 asserts GO:0030527, GO:0000786 and GO:0005634 at root PTN000604564. QuickGO propagates those terms from that root to both T. brucei Q57YA3 and L. major Q4QCA4. The project diagnosis found no reference leaf export for T. cruzi. The review records a candidate terminal-coverage request for these terms. [PAINT assertions](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf) · [Neighbor annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AQ57YA3%2CUniProtKB%3AQ4QCA4) · [Project diagnosis](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)

The H2A root also carries GO:0031507. The evidence reviewed for this T. cruzi sequence establishes nucleosome structure, but does not resolve a dedicated heterochromatin-formation role. That term is outside the proposed coverage request.

I searched the primary sequence identifiers and the literature on T. cruzi histones and kinetoplastid nucleosome structures. Direct sequence evidence, comparative structural evidence and ancestral assertions are distinguished above.
Falcon and Perplexity were unavailable. The source checks above were performed manually.

## Ancestral assertion evidence

Selected fields from the 2026-08-28 IBD.gaf snapshot linked above. Each line preserves the node, term, evidence code and donor identifiers from one root assertion.

```tsv
PTN000604564	GO:0031507	IBD	SGD:S000005372|UniProtKB:O75367|UniProtKB:Q9P0M6
PTN000604564	GO:0030527	IBD	UniProtKB:P04908|UniProtKB:P06897|dictyBase:DDB_G0279667|UniProtKB:O75367
PTN000604564	GO:0000786	IBD	RGD:621462|UniProtKB:Q7L7L0|UniProtKB:P0C0S5|MGI:MGI:1915481|UniProtKB:P06897|FB:FBgn0001197|UniProtKB:P0C5Z0|UniProtKB:P0C5Y9|SGD:S000002633|UniProtKB:P04908|UniProtKB:Q71UI9|UniProtKB:P0C0S8|UniProtKB:O97320
PTN000604564	GO:0005634	IBD	UniProtKB:Q582M3|UniProtKB:O75367|UniProtKB:P0C0S8|UniProtKB:Q6FI13|UniProtKB:Q8IUE6|UniProtKB:P20671|UniProtKB:Q9P0M6|MGI:MGI:1349392|UniProtKB:P0C5Y9|UniProtKB:P0C5Z0|FB:FBgn0001197|PomBase:SPCC622.08c|MGI:MGI:2448285|AGI_LocusCode:AT4G27230|UniProtKB:P0C0S5|UniProtKB:Q99878|UniProtKB:Q7L7L0|UniProtKB:C6KT18|MGI:MGI:1888388|MGI:MGI:102688|UniProtKB:Q96KK5|UniProtKB:P04908|UniProtKB:Q71UI9|WB:WBGene00019947|PomBase:SPAC19G12.06c|UniProtKB:Q57YA3|UniProtKB:Q96QV6|UniProtKB:P16104|MGI:MGI:3649874|FB:FBgn0001196|UniProtKB:P08844|UniProtKB:Q93077|MGI:MGI:1915481|UniProtKB:Q16777|AGI_LocusCode:AT1G54690|AGI_LocusCode:AT1G08880
```
