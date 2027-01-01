# PP_0949 nucleotide-binding and RNA-binding comparisons

The ATP-site segment of PP_0949 (8–15, GRSGSGKS) is identical to E. coli RapZ residues 8–15. It aligns to B. subtilis YvcJ residues 16–23 (GMSGAGKT), including the Walker A lysine at YvcJ position 22 and PP_0949 position 14. The second annotated segment of PP_0949 (60–63, DARN) aligns to E. coli RapZ 56–59 (DVRN) and B. subtilis YvcJ 67–70 (DLRG). All three retain the aspartate and arginine of the HAMAP D-x-R-x pattern. The global alignments contain 144 identical positions across 292 columns for E. coli and 110 across 300 for B. subtilis. The two marked segments are predictions in KT2440. The experimentally observed nucleotide binding in the homologs supplies the ligand assignment. [HAMAP MF_00636](https://hamap.expasy.org/rule/MF_00636.txt) · [Luciano et al.](https://pubmed.ncbi.nlm.nih.gov/19074378/)

Of the four residues in the E. coli RapZ RNA-binding mutant, Lys270 aligns to KT2440 Lys275. The other three E. coli positions (281–283, KRK) align to gaps in PP_0949. The reference UniProt record identifies all four substitutions as a combined perturbation. The alignment cannot establish individual requirements for RNA binding. Divergence of the basic tail limits transfer of the specific GlmZ adaptor function. [E. coli RapZ record](https://www.uniprot.org/uniprotkb/P0A894/entry) · [Göpel et al.](https://pubmed.ncbi.nlm.nih.gov/23475961/)

The three PP_0949 ribosome-profiling counts in glucose-grown KT2440 were 10884, 12563 and 6078 in PPutida_1, PPutida_2 and PPutida_4, respectively. The source notebook loads RS-counts.csv as ribosome profiling and RNA-counts.csv as RNA sequencing. The name rapZ in the matrix is a locus label. [Count matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) · [Analysis notebook](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/1.1.OmicsOverview.ipynb)

## Reproduce the comparison

Run in this directory using the repository environment (Biopython 1.85). The comparison uses global BLOSUM62 alignment, gap-open penalty 11 and gap-extension penalty 1. All three canonical sequences are version 1.

```sh
mkdir -p inputs
for accession in P0A894 O06973; do
    curl -fsSL "https://rest.uniprot.org/uniprotkb/${accession}.txt" -o "inputs/${accession}.txt"
done
python compare_sequences.py inputs/P0A894.txt inputs/O06973.txt
```
