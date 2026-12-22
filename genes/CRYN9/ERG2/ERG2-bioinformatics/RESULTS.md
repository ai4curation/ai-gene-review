# H99 sterol isomerase evidence

Run `python genes/CRYN9/ERG2/ERG2-bioinformatics/compare.py` from the repository root (Biopython 1.85). The script reads the three tracked UniProt flat files and reports one-based inclusive hydropathy coordinates.

Global sequence alignments used the UniProt records for H99 J9VMS8 (253 residues), S. cerevisiae Erg2 P32352 (222 residues) and C. albicans Erg2 A0A1D8PCB9 (217 residues). Biopython PairwiseAligner used BLOSUM62 with gap opening −10 and extension −0.5. J9VMS8 and P32352 have 108 identities in 213 paired positions. J9VMS8 and A0A1D8PCB9 have 115 identities in 208 paired positions. Gap columns were excluded. A 19-residue Kyte–Doolittle scan gives its highest mean hydropathy at residues 31–49 (1.62). This sequence feature is consistent with membrane association; it does not determine an organelle.

PTN001280229, the WITH value on the two H99 TreeGrafter rows, is the JEC21 leaf Q5KMZ5 within PTHR10868. The Dikarya node PTN001280219 carries IBDs for the C-8 sterol isomerase reaction and fungal ergosterol synthesis. The ER IBD lies at PTN001328958. This branch excludes the metazoan receptor-function IBD at PTN001593709. To reproduce the path below, resolve PTN001280229 in the PANTHER 19.0 release tree with an_of and inspect lineage and leaves_below.

```
AN0 PTN001328958 Eukaryota SPECIATION
AN1 PTN001280216 Unikonts SPECIATION
AN2 PTN001280217 Opisthokonts SPECIATION
AN65 PTN001280219 Dikarya SPECIATION
AN87 PTN001280228 Basidiomycota SPECIATION
AN88 PTN001280229  LEAF
leaves
PTN001280229 CRYNJ|EnsemblGenome=CNA08290|UniProtKB=Q5KMZ5

```

The Dikarya GO:0000247 IBD is dated 20251127. The H99 GOA extract includes a TreeGrafter GO:0006696 row dated 20260727 with the descendant PTN001280229 as its WITH value. Neither the four GOA rows nor the two UniProt GO cross-references include GO:0000247.
