# Histone H2B in T. cruzi

## Sequence and sources

X60982 encodes CAA43297.1. The annotated genomic CDS (positions 120–458, 1-based inclusive) translates exactly to the 112 residues of UniProt P27795. The cloning paper identifies the gene and its transcript. It does not measure dimerization, nucleosome assembly or a particular DNA contact in this species. [Sequence deposit](https://www.ebi.ac.uk/ena/browser/view/X60982) · [Cloning paper](https://pubmed.ncbi.nlm.nih.gov/7854118/) · [UniProt P27795](https://www.uniprot.org/uniprotkb/P27795/entry)

The UniProt record describes a canonical H2A–H2B heterodimer in the histone octamer around which DNA wraps. A T. brucei nucleosome structure independently supports the conserved architecture. It also shows local differences in DNA contacts. I have used it to support the family-level interpretation without transferring individual contacts or binding strengths to T. cruzi. [Kinetoplastid nucleosome structure](https://pubmed.ncbi.nlm.nih.gov/37427792/)

## PAINT coverage

A search of the release 19.0 tree index returned no leaf for P27795. UniProt assigns PTHR23428. The PAINT snapshot of 2026-08-28 asserts GO:0003677, GO:0030527, GO:0006325 and GO:0005634 at root PTN008599313. QuickGO propagates those terms from that root to both T. brucei Q389S5 and L. major Q4QHP1. The project diagnosis found no reference leaf export for T. cruzi. The review records a candidate terminal-coverage request for these terms. [PAINT assertions](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf) · [Neighbor annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AQ389S5%2CUniProtKB%3AQ4QHP1) · [Project diagnosis](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)

The GO:0006325 line below reproduces the first eight GAF columns (the qualifier column is empty). The two QuickGO IBA rows name the same node in WITH/FROM. [PAINT release 19.0, 2026-08-28](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf) · [QuickGO ortholog rows](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AQ389S5%2CUniProtKB%3AQ4QHP1&goId=GO%3A0006325&goUsage=exact)

```tsv
PANTHER	PTN008599313	PTN008599313		GO:0006325	GO_REF:0000033	IBD	UniProtKB:Q96A08|MGI:MGI:2448375|SGD:S000002632
```

I searched the primary sequence identifiers and the literature on T. cruzi histones and kinetoplastid nucleosome structures. Direct sequence evidence, comparative structural evidence and ancestral assertions are distinguished above.
Falcon and Perplexity were unavailable. The source checks above were performed manually.
