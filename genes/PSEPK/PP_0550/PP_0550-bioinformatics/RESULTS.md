# Comparison of the PP_0550 dinucleotide-binding pocket

PDB 2BKA contains full-length human HTATIP2 expressed in Escherichia coli BL21(DE3). The PDBe alignment maps chain A to residues 1–242 of UniProt Q9BUP3 at 100% identity. Both proteins match PF13460 and PTHR14097:SF7. RefSeq WP_010951825.1 places the KT2440 protein in the CC3-like atypical SDR family (cd05250, residues 8–208) and predicts a dinucleotide-binding site including residues 39 and 40. [PDBe chain mapping](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/2bka) · [RefSeq record](https://www.ncbi.nlm.nih.gov/sviewer/viewer.fcgi?id=WP_010951825.1&db=protein&report=genpept&retmode=text)

In the 2BKA human HTATIP2 crystal, the guanidinium groups of Arg52 and Arg53 contact nonbridging oxygens of the NADPH adenosine 2′-phosphate at 2.78 and 2.88 Å, respectively. These residues align to Arg39 and Arg40 of PP_0550. The third contacting side chain, Ser27, aligns to Thr14, retaining a hydroxyl group. In the global alignment, PP_0550 shares 66 identities in 243 columns with human HTATIP2. Ten of the twelve NADPH-binding positions annotated in HTATIP2 retain the same amino acid in PP_0550. The KT2440 PF13460 comparator PP_0080 (Q88RP9) retains one of the twelve side chains. The two phosphate-contacting arginines align to gaps in that pairwise alignment. Family membership alone therefore does not explain the PP_0550 pocket match. The distances are measured in the human crystal. The KT2440 sequence comparison supports accommodation of the phosphate but cannot measure cofactor affinity, redox preference or substrate turnover.

In a second PF13460 comparator, Streptomyces antibioticus SimC7, structure 5L3Z contains NADP+. SimC7 has 284 residues and belongs to PTHR43162, whereas PP_0550 has 214 residues and belongs to PTHR14097. SimC7 supplies a comparison for cofactor use. Its polyketide substrate is specific to its own pathway. [5L3Z](https://www.rcsb.org/structure/5L3Z)

Run the following with Q9BUP3 (sequence version 2), Q88RP9 (sequence version 1) in UniProt flat-file format and the 2BKA mmCIF. The script uses global BLOSUM62 alignments with gap-open and extension scores of −10 and −0.5. It measures minimum side-chain nitrogen or oxygen distances within 3.5 Å of NDP atoms O1X, O2X and O3X, the three nonbridging oxygens on P2B. [2BKA coordinates](https://files.rcsb.org/download/2BKA.cif) · [NDP atom names](https://files.rcsb.org/ligands/view/NDP.cif)

```sh
python compare_pocket.py Q9BUP3.txt 2BKA.cif Q88RP9.txt
```

```text
Q88QE4: 66 identical / 243 alignment columns
10 identical among 12 donor NADPH-binding positions
S27 OG to O1X: 2.62 A -> T14
R52 NH2 to O3X: 2.78 A -> R39
R53 NH2 to O1X: 2.88 A -> R40
Q88RP9: 48 identical / 272 alignment columns
1 identical among 12 donor NADPH-binding positions
S27 OG to O1X: 2.62 A -> E17
R52 NH2 to O3X: 2.78 A -> gap
R53 NH2 to O1X: 2.88 A -> gap
```

RS-counts.csv retains the header and the PP_0550 row of the glucose-grown KT2440 ribosome profiling matrix associated with PMID:40413180. The authors' OmicsOverview notebook reads RS-counts.csv into the ribo dataset and RNA-counts.csv into the rna dataset, selecting PPutida_1, PPutida_2 and PPutida_4 from each. These three columns correspond to the three biological replicates reported for the paired assays. The PP_0550 row contains 3940, 4453 and 2418 counts, respectively. [Analysis notebook at the matrix revision](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/1.1.OmicsOverview.ipynb) [Published count matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv)
