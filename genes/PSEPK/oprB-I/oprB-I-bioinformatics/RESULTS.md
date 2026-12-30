# KT2440 glucose uptake proteins

Run `python compare_uptake.py` with Biopython. The script reads the KT2440 UniProt records in the gene folders and the versioned full-length comparison sequences in `comparators.fasta`. Global BLOSUM62 alignments use gap opening −10 and extension −0.5. The denominator counts columns occupied in both proteins. For GtsB and GtsC the script counts the annotated transmembrane segments.

```text
oprB-I (Q88P34) versus A5VZA8: 446/447 identical residue pairs in 447 alignment columns.
Precursor position 213: E in Q88P34, A in A5VZA8.
4GEY chain A/A5VZA8/Q88P34 glucose contacts: R83/R109/R109, E106/E132/E132, R110/R136/R136.
oprB-II (Q88MX3) versus A5VZA8: 318/444 identical residue pairs in 447 alignment columns.
4GEY chain A/A5VZA8/Q88MX3 glucose contacts: R83/R109/R106, E106/E132/E129, R110/R136/R133.
gtsA (Q88P38) versus H7BRJ8: 294/421 identical residue pairs in 428 alignment columns.
gtsB (Q88P37) has 6 predicted transmembrane segments in the KT2440 UniProt record (23–45, 81–103, 115–135, 164–189, 210–235, 270–293).
gtsC (Q88P36) has 5 predicted transmembrane segments in the KT2440 UniProt record (15–37, 73–97, 109–131, 143–165, 249–271).
```

UniProt assigns A5VZA8 (Pput_1057) to strain F1, taxon 351746. Van den Berg also identifies F1. PDBe/SIFTS maps chain A of glucose-bound 4GEY to A5VZA8 residues 27–447 and reports identity 0.97. The 446/447 comparison above uses the two full-length UniProt precursors. The deposited PDB header names strain F1 but gives BIRD-1 taxon 931281, locus PPUBIRD1_1069 and DBREF E4R6F8. Thus the alignment identifies its input unambiguously, while the biological source of the deposited channel has conflicting metadata. [FASTA source, A5VZA8 v87](https://rest.uniprot.org/unisave/A5VZA8?format=txt&versions=87) · [Study](https://pubmed.ncbi.nlm.nih.gov/23066028/) · [4GEY record](https://files.rcsb.org/header/4GEY.pdb) · [SIFTS mapping](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/4gey)

The CSV86 sequence is H7BRJ8, the glucose-bound 5DVI chain A protein. Its structure and ligand measurements support a binding-site inference for GtsA. The KT2440 protein's own affinity remains unresolved. [FASTA source, H7BRJ8 v68](https://rest.uniprot.org/unisave/H7BRJ8?format=txt&versions=68) · [Study](https://pubmed.ncbi.nlm.nih.gov/26861882/) · [5DVI structure](https://www.rcsb.org/structure/5DVI)

The glucose-contact triples use 4GEY chain A author numbers, A5VZA8 precursor numbers and KT2440 precursor numbers, respectively. The residue-level SIFTS record maps mature-chain Arg83, Glu106 and Arg110 to A5VZA8 Arg109, Glu132 and Arg136. The script checks those identities before mapping the aligned positions to each paralog. Conservation supports a similar glucose-binding constriction. No individual KT2440 pore was assayed in the structural study. [4GEY residue map](https://ftp.ebi.ac.uk/pub/databases/msd/sifts/xml/4gey.xml.gz) · [Van den Berg](https://pubmed.ncbi.nlm.nih.gov/23066028/)

The target records and the versioned comparator records give the following subfamily assignments. Q88P34 and A5VZA8 share PANTHER subfamily PTHR37944:SF1. Q88MX3 and A5VZA8 share PANTHER subfamily PTHR37944:SF1. Q88P38 and H7BRJ8 share PANTHER subfamily PTHR43649:SF28. Subfamily membership supports the comparisons. The substrate and transport measurements come from the primary studies cited above.

Five reviews cite this file. After editing it, run the quote check across oprB-I, oprB-II, gtsA, gtsB and gtsC together.
