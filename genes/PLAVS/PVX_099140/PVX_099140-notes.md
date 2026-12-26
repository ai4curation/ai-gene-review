# Trm5 in *Plasmodium vivax* Sal-1

PVX_099140 encodes the 693-residue Swiss-Prot entry A5K6L0. The genome paper supplies sequence provenance. “We sequenced the genome of P. vivax to shed light on its distinctive biological features, and as a means to drive development of new drugs and vaccines.” A Europe PMC search for `"PVX_099140" OR "A5K6L0"` returned zero hits on December 26, 2026. [Sal-1 record](PVX_099140-uniprot.txt) · [PMID:18843361](https://pubmed.ncbi.nlm.nih.gov/18843361/)

### What supports the reaction

IPR025792 identifies eukaryotic Trm5, and the Sal-1 HAMAP match assigns RHEA:36899 and EC 2.1.1.228. The biochemical comparison comes from budding yeast. “The TRM5 gene encodes a tRNA (guanine-N1-)-methyltransferase (Trm5p) that methylates guanosine at position 37 (m(1)G37) in cytoplasmic tRNAs in Saccharomyces cerevisiae.” “Primer extension demonstrated that the site of methylation was guanosine 37 in both mitochondrial tRNA(Met)(f) and tRNA(Phe). High pressure liquid chromatography analysis showed the methylated product to be m(1)G.” [PMID:17652090](https://pubmed.ncbi.nlm.nih.gov/17652090/) · [UniRule UR000166087](../../../rules/unirule/UR000166087/UR000166087.json)

### Evidence for localization

The *P. falciparum* study reports a result for a group of enzymes. “Experimental studies confirmed apicoplast localization for 14 enzymes, including two with dual localization.” The abstract does not identify Trm5 among them. Do Tables 1 and 2 identify PF3D7_0914300? Which residues does Figure 3G compare? Which protein, construct and cell line does Figure 4 show, and does it resolve full-length Trm5 localization? These questions remain open in the review. [PMID:40335414](https://pubmed.ncbi.nlm.nih.gov/40335414/)

The deposited Sal-1 Trm5 aligns from residue 1 to residue 38 of 3D7 Trm5 in the best local BLOSUM62 alignment. The first 20 residues contain 8 hydrophobic residues in Sal-1 and 16 in 3D7 under the same count. The offset raises a gene-model question. A5K6L0 may start downstream of the native Sal-1 start. A genuine difference between the two orthologs remains possible. The deposited sequences cannot distinguish these explanations or determine the native Sal-1 compartment. Mitochondrial matrix and nuclear assignments in A5K6L0 come from the same eukaryotic HAMAP rule. ARBA00086088 tests the Trm5 FunFam and Eukaryota membership. Neither test identifies the compartment in which the enzyme encounters its substrate. [N-terminal comparison](PVX_099140-bioinformatics/N_TERMINI.md) · [ARBA conditions](https://rest.uniprot.org/arba/ARBA00086088.json)

### Candidate PAINT request

PANTHER 19.0 has an SF43 leaf for the 3D7 protein. TreeGrafter uses that leaf as the Sal-1 donor. Sal-1 A5K6L0 has no leaf in this reference tree and its eight GOA rows are all IEA. If Sal-1 enters the reference set, evaluate inheritance of the three tRNA activity/process assertions, including N1 methylation at PTN000582806. Both experimental seeds of that node belong to SF36. Keep this protein-specific inference separate from a claim that every SF43 member uses the same acceptor. The yeast and human mitochondrial assignments descend from PTN000582732, outside the path to the 3D7 leaf. The native Sal-1 compartment remains open. [Family review](../../../interpro/panther/PTHR23245/PTHR23245-review.yaml) · [Donor trace](PVX_099140-bioinformatics/RESULTS.md)

### Reproduction

From the repository root with the project environment, run the scripts in `genes/PLAVS/PVX_099140/PVX_099140-bioinformatics/`:

- `trace_donor.py /path/to/PANTHER19.0.sqlite /path/to/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz` uses the tagged PANTHER 19.0 reference and the August 28, 2026 TreeGrafter export. [TreeGrafter download](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz)
- `compare_n_termini.py /path/to/C0H537.fasta` compares sequence version 1 of each reviewed entry. [3D7 FASTA](https://rest.uniprot.org/uniprotkb/C0H537.fasta)

Falcon and its Perplexity fallback returned provider-configuration errors. The evidence above comes from the cited papers, records and reproducible comparisons.
