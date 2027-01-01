# YfcH cofactor-pocket comparison

Human SDR39U1 was expressed in Escherichia coli BL21(DE3) for structure 4B4O. SIFTS maps the recombinant chain to residues 1–291 of the displayed human sequence Q9NRG7 (UniProt isoform Q9NRG7-2). The depositor calls the construct isoform2. The SIFTS sequence includes the N-terminal phosphate contacts. NDP is present in chains A–H. [4B4O deposition](https://www.rcsb.org/structure/4B4O) · [SIFTS chain mapping](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/4b4o)

All eight chains of 4B4O place Thr9, Ser31 and Arg32 within 3.5 Å of the adenosine 2′-phosphate of the modeled NADPH. In chain A the shortest side-chain contacts are Thr9 OG1–O3X at 2.55 Å, Ser31 OG–O3X at 2.55 Å and Arg32 NE–O1X at 2.79 Å. KT2440 YfcH and human SDR39U1 share 112 identical residues across 311 global alignment columns. Thr9, Ser31 and Arg32 of the human structure align to identical residues at positions 9, 31 and 32 of KT2440 YfcH. The repeated chains are copies from one crystal. [4B4O coordinates](https://files.rcsb.org/download/4B4O.cif)

A local Rossmann-core superposition of 4B4O and 1A9Y maps human Thr9, Ser31 and Arg32 to GalE Ser9, Asp31 and Asn32. GalE Asp31 contacts the NAD adenosine-ribose 2′- and 3′-hydroxyls at 2.61 and 2.66 Å, respectively. The GalE control structure 1A9Y contains NAD and UPG. A single control tests whether this pocket pattern is inevitable for an epimerase fold; it cannot establish exclusion of NAD by YfcH. [1A9Y ligand records](https://www.ebi.ac.uk/pdbe/api/pdb/entry/ligand_monomers/1a9y)

The chain A fit uses 14 Cα atoms in the glycine-rich loop and the strand around the shared Gly24–His25 pair (positions 6–8, 11–13 and 23–30). The three tested sites were held out. The anchor RMSD is 0.67 Å. The nearest GalE Cα to each human site is Ser9 (0.27 Å), Asp31 (1.31 Å) and Asn32 (1.31 Å), respectively. Thr9→Ser9 retains a hydroxyl; the two positions beside the adenosine ribose differ in both side-chain identities. The GalE construct carries S124A/Y149F, outside these sites. The three phosphate-site side chains match the corresponding wild-type control sequence.

Wild-type GalE P09147 contains Tyr149–xxx–Lys153; a scan of the complete YfcH and human SDR39U1 sequences finds no Tyr–xxx–Lys pair. This limits transfer of the GalE catalytic mechanism. An upstream serine or threonine in isolation does not identify a catalytic triad or a substrate.

### Reproduce the comparison

From this directory, with the repository environment active (Biopython 1.85 was used for these measurements):

```sh
mkdir -p inputs
for accession in Q9NRG7 P09147; do
    curl -fsSL "https://rest.uniprot.org/uniprotkb/${accession}.txt" -o "inputs/${accession}.txt"
done
for structure in 4B4O 1A9Y; do
    curl -fsSL "https://files.rcsb.org/download/${structure}.cif" -o "inputs/${structure}.cif"
done
python compare_sites.py inputs/4B4O.cif inputs/Q9NRG7.txt inputs/P09147.txt inputs/1A9Y.cif
```

The script checks the accessions and sequence versions. It uses global BLOSUM62 alignment for the human-to-KT2440 inference and the local structural fit for the GalE control.

## Native expression

The published PP_0743 row records 16329, 22747 and 7015 counts for the glucose-grown KT2440 samples PPutida_1, PPutida_2 and PPutida_4. The authors’ OmicsOverview notebook loads RS-counts.csv as ribosome profiling and the separate RNA-counts.csv as RNA sequencing. [Count matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) · [Analysis notebook](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/1.1.OmicsOverview.ipynb)
