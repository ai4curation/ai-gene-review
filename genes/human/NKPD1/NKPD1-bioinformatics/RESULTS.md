# Walker motifs of human NKPD1

The canonical Walker A pattern was absent across all 610 residues of human NKPD1 (UniProtKB Q17RQ9, sequence version 1). Residues 91–104 read FSVYSVLGNKPATR.

The sole Walker A prefix match, AVYSVGKH at residues 173–180, ends in histidine. The KAP Walker B pattern had no match in the human protein. Residues 173–177 overlap the end of the predicted 157–177 helix. An alignment would be needed to identify the partial match as the ancestral phosphate-binding loop.

Aravind et al. found retained Walker signatures in ARMS orthologs and disrupted signatures in a vertebrate ARMS paralog. They also noted the absence of ankyrin repeats in the apparently inactive vertebrate paralogs. Human Q17RQ9 has a KAP domain, no annotated ankyrin repeats, and no canonical Walker A or KAP Walker B match. These observations support probable degeneration of the ancestral catalytic site. Residual nucleotide binding and hydrolysis remain biochemical questions. [PMID:15128444](https://pubmed.ncbi.nlm.nih.gov/15128444/)

## Checks

- The scan reads the protein record supplied on the command line, verifies its length, and derives the coordinates and hits from its sequence.
- The positive control was human HRAS (P01112, 189 residues). The same scan found GAGGVGKS at residues 10–17.
- The NKPD1 command and control command completed. The human NKPD1 output is in [walker-a.txt](walker-a.txt), with instructions and pattern provenance in [README.md](README.md).
