# PP_0729 domain architecture and expression

The PP_0729 and PP_0728 coding intervals abut on the reverse strand. PP_0729 carries PF01326 and PP_0728 carries the mobile-domain signature PF00391. KEGG places PP_0729 at complement(846009..847199) and PP_0728 at complement(844839..846008). PP_0730 lies 59 bases away on the same strand and has a separate ATP-grasp assignment. Adjacency supports a possible functional association. No direct interaction is documented here. [PP_0729](https://www.kegg.jp/entry/ppu:PP_0729) · [PP_0728](https://www.kegg.jp/entry/ppu:PP_0728) · [PP_0730](https://www.kegg.jp/entry/ppu:PP_0730)

Full-length Clostridium symbiosum PPDK P22983 and KT2440 PpsA Q88L53 each carry PF01326, PF00391 and PF02896. PP_0729 has only PF01326 among those three signatures. PF01326 marks the nucleotide-binding module, PF00391 the mobile phosphocarrier domain and PF02896 the terminal PEP-utilizer domain. The PP_0729 sequence is 396 residues long. The expression dataset’s product label mentions PEP/pyruvate binding, but the corresponding PF02896 signature is present in KT2440 PpsA and absent from PP_0729. The label is not a substrate measurement. [P22983](https://www.uniprot.org/uniprotkb/P22983/entry) · [Q88L53](https://www.uniprot.org/uniprotkb/Q88L53/entry)

Local alignments place KT2440 PP_0729 against residues 6–364 and PP_0728 against residues 392–776 of the same 779-residue reference protein Q0P8J6. PP_0729 positions 12–370 contribute 119 identities over 366 alignment columns. PP_0728 positions 4–385 contribute 117 over 391. KEGG assigns K22424 to PP_0728 and no KO to PP_0729. The experimentally characterized comparator is a single chain. These comparisons support a split architecture as a hypothesis. They do not establish assembly of the KT2440 proteins or identify their substrate. [Q0P8J6](https://www.uniprot.org/uniprotkb/Q0P8J6/entry) · [Comparator assay](https://pubmed.ncbi.nlm.nih.gov/28650156/)

The source matrix reports 1581, 1942 and 748 ribosome-profile counts for PP_0729 in PPutida_1, PPutida_2 and PPutida_4. The source notebook imports RS-counts.csv as ribosome profiling, separately from RNA-counts.csv. These are counts from glucose-grown KT2440. [Count matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) · [Notebook](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/1.1.OmicsOverview.ipynb)

## Reproduce the domain comparison

Run from this directory with the repository environment (Biopython 1.85). The target sequence comes from the tracked UniProt record. The alignments use local BLOSUM62 scoring with gap-open and extension penalties of 11 and 1.

```sh
mkdir -p inputs
for accession in P22983 Q0P8J6 Q88PX0 Q88L53; do
    curl -fsSL "https://rest.uniprot.org/uniprotkb/${accession}.txt" -o "inputs/${accession}"
done
python compare_domains.py inputs
```

```text
Q88PW9 version 1 length 396 Pfam PF01326
P22983 version 5 length 874 Pfam PF00391, PF02896, PF01326
Q0P8J6 version 1 length 779 Pfam PF00391
Q88PX0 version 1 length 389 Pfam PF00391
Q88L53 version 1 length 791 Pfam PF00391, PF02896, PF01326
Q0P8J6 6-364 vs Q88PW9 12-370: 119/366 identical columns, score 453
Q0P8J6 392-776 vs Q88PX0 4-385: 117/391 identical columns, score 484
P22983 237-408 vs Q88PW9 114-285: 53/185 identical columns, score 86
```
