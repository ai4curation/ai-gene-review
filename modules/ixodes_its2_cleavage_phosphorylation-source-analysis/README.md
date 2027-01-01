# Identifying the tick Las1 and NOL9 candidates

From the repository root, use the project Python environment with Biopython and the PANTHER 19.0 release database installed.

~~~sh
uv run python modules/ixodes_its2_cleavage_phosphorylation-source-analysis/compare.py
~~~

The script queries UniProtKB release 2026_04 for all *Ixodes scapularis* entries in PTHR15002 and PTHR12755, plus the named reference proteins. The participant table retains UniProt gene and protein names, GeneID and versioned RefSeq cross-references, lengths, sequence versions, and domain and family assignments. A dash in the last column means that an exact accession lookup in that family's release tree found no leaf. The reference leaf identifiers in the comparison table come from the PANTHER tree itself.

Each row compares complete UniProt sequences by global alignment with BLOSUM62 and affine gap scores of −10 to open and −0.5 to extend. Paired residues count alignment columns containing a residue in both sequences. The two products of LOC8039352 share IPR057570 and both align more extensively to human NOL9 than to human CLP1. The separate tick cbc protein aligns to human CLP1 along its full length. Together these observations distinguish the kinase candidates within PTHR12755. The results identify candidate loci while leaving their native substrates and active isoforms open.

The motif table maps the yeast Las1 HEPN Arg129–His134 window and the Grc3 nucleotide-binding loop (residues 246–253 in UniProtKB Q07845) through the same alignments. Coordinates are one-based. Both tick Las1 products retain the Arg and His. Both NOL9 products retain residues corresponding to yeast Lys252 and Ser253. The assay in PMID:38180340 assigns cleavage to the Las1 HEPN catalytic residues. These comparisons establish motif retention while leaving tick catalytic activity open.
