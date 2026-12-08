# ADF1 bioinformatics results

## P46589 domain check

Input sequence: UniProtKB P46589/ADF1_CANAL, 612 aa, 68,794 Da.

Database checks:

- The fetched UniProtKB record has no curated Pfam, PANTHER or InterPro cross
  references and has no annotated signal peptide, transmembrane helix or
  GPI-anchor feature.
- An EBI InterPro 111.0 UniProt/P46589 lookup on 2026-12-05 returned no
  integrated signatures for P46589.

Manual inspection of P46589 recovered two Myb/SANT-like helix-turn-helix
regions: residues 324-360, FTPEQDDMIVNLKKKGKSWVEIAEITGVGSYLAARNR, and residues
391-425, GEIEKWRFICCELNKSTNKNFTDYECREMIRQLFW. These are the two predicted SANT
blocks that Xu et al. 2025 diagram for *Candida albicans* Aaf1 and align across
Aaf1-related proteins in Fig. 2A-C.

This tandem Myb/SANT-like architecture supports treating Aaf1 as a probable
transcriptional regulator, not as a cell-surface adhesin. It is still a domain
prediction: no *C. albicans* paper has shown that either region binds DNA,
mapped a bound DNA motif, or identified a direct Aaf1 biochemical activity, so
the prediction does not justify adding `GO:0140110` or `GO:0003700`.
