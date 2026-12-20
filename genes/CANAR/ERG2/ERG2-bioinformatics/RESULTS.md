# B8441 Erg2 sequence and TreeGrafter evidence

Global protein alignments used UniProt A0A2H0ZC88 (218 residues), budding yeast Erg2 P32352 (222 residues) and C. albicans Erg2 P32360 (217 residues). Biopython PairwiseAligner used BLOSUM62 with gap opening −10 and extension −0.5. Excluding gap columns, B8441 Erg2 and P32352 have 116 identical residues in 217 paired positions. B8441 and P32360 have 141 identical residues in 216 paired positions.

The most hydrophobic 19-residue window starts at position 3 and ends at 21 (WWLKIIAIFVAVYAVLEAS, mean Kyte–Doolittle score 1.71). Its position agrees with the predicted N-terminal membrane span of the budding yeast donor. Hydropathy alone cannot identify the organelle.

The B8441 GOA extract supplies PTN001280221 as the WITH value for both TreeGrafter rows. In PANTHER release 19.0 this is the Saccharomycetaceae-Candida speciation node in PTHR10868. The list below shows its root-to-node path, followed by its reference leaves. The graft lands below the Dikarya IBD for C-8 sterol isomerase activity and ergosterol synthesis. The sigma receptor molecular-function IBD is on a different branch, PTN001593709. The B8441 protein itself is not one of the reference leaves.

Reproduce the tree query with the release reader: load PTHR10868, map PTN001280221 with the tree’s an_of dictionary, then inspect lineage and leaves_below. Each leaf carries its release accession. The corresponding ancestral annotations are in the repository PTHR10868-paint.tsv.

```
AN0 PTN001328958 Eukaryota SPECIATION
AN1 PTN001280216 Unikonts SPECIATION
AN2 PTN001280217 Opisthokonts SPECIATION
AN65 PTN001280219 Dikarya SPECIATION
AN66 PTN000788442 Ascomycota SPECIATION
AN67 PTN000788443 Pezizomycotina-Saccharomycotina SPECIATION
AN68 PTN001280220 Saccharomycetales SPECIATION
AN69 PTN001280221 Saccharomycetaceae-Candida SPECIATION
leaves
PTN000788445 YEAST|SGD=S000004815|UniProtKB=P32352
PTN000788446 EREGS|EnsemblGenome=AGOS_AFL181C|UniProtKB=Q755Q1
PTN002586929 CANAL|CGD=CAL0000177093|UniProtKB=A0A1D8PCB9

```
