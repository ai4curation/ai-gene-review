# B8441 Erg2 sequence and TreeGrafter evidence

Global protein alignments used UniProt A0A2H0ZC88 (218 residues), budding yeast Erg2 P32352 (222 residues) and C. albicans SC5314 Erg2 A0A1D8PCB9 (217 residues). Biopython PairwiseAligner used BLOSUM62 with gap opening −10 and extension −0.5. Excluding gap columns, B8441 Erg2 and P32352 have 116 identical residues in 217 paired positions. B8441 and A0A1D8PCB9 have 141 identical residues in 216 paired positions.

The donor FASTA contains sequence version 1 of P32352 and A0A1D8PCB9 from the repository UniProt records. Both accessions are leaves of the graft clade. The earlier P32360 label was a misidentification. UniProt assigns P32360 to the 241-residue Mycosarcoma maydis Erg2. [UniProt P32360](https://rest.uniprot.org/uniprotkb/P32360)

The most hydrophobic 19-residue window starts at position 3 and ends at 21 (WWLKIIAIFVAVYAVLEAS, mean Kyte–Doolittle score 1.71). Its position agrees with the predicted N-terminal membrane span of the budding yeast donor. Hydropathy alone cannot identify the organelle.

The B8441 GOA extract supplies PTN001280221 as the WITH value for both TreeGrafter rows. In PANTHER release 19.0 this is the Saccharomycetaceae-Candida speciation node in PTHR10868. The list below shows its root-to-node path, followed by its reference leaves. The graft lands below the Dikarya IBD for C-8 sterol isomerase activity and ergosterol synthesis. The sigma receptor molecular-function IBD is on a different branch, PTN001593709. The B8441 protein itself is not one of the reference leaves.

Run both scripts from the repository root with the project Python environment (Biopython 1.85). The first script reads the deposited donor FASTA and the B8441 UniProt record, counts identical and mismatched residue pairs in the first optimal global alignment and averages each 19-residue hydropathy window. The tree script reads the graft identifier from the target GOA table, uses the repository release reader and checks each relevant PAINT node against the graft lineage. Pass the path to an existing PANTHER 19.0 SQLite index.

```sh
analysis=genes/CANAR/ERG2/ERG2-bioinformatics
python "$analysis/compare_sequences.py"
PYTHONPATH=src python "$analysis/reference_graft.py" --db .cache/panther_release/PANTHER19.0.sqlite
```

```
Family PTHR10868 graft PANTHER:PTN001280221 PAINT IBA rows 0
A0A2H0ZC88 reference leaf: absent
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
PTN001280219 GO:0000247 IBD 20251127 on graft lineage
PTN001280219 GO:0006696 IBD 20170228 on graft lineage
PTN001328958 GO:0005783 IBD 20260528 on graft lineage
PTN001593709 GO:0038023 IBD 20260828 outside graft lineage
```
