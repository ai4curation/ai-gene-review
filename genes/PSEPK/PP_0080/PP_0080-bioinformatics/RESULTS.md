# PP_0080 and dinucleotide-binding structures

The PP_0080 model aligns to 144 C-alpha positions in the NADPH-bound Lactobacillus casei structure 3H2S, 168 in the NADP-bound Bacillus halodurans structure 3E8X and 176 in human BVR-B bound to NADP in 1HDO. Of the 24, 22 and 25 residues contacting the dinucleotide in those three crystals, respectively, 22, 20 and 25 have structurally aligned positions in PP_0080. The structures and the target PF13460 match support a dinucleotide-binding pocket. A basic residue contacting the adenosine 2′-phosphate in each crystal aligns to Asp40 in the target model. Only one of the four human phosphate-contact residues is identical in PP_0080. The low side-chain identity at contact positions limits inference about ligand specificity. These comparisons do not determine substrate, affinity, cofactor preference or the oxidation state of the native ligand.

The crystal chains are A in each entry. Q03B84 (LSEI_0698) contains NDP (NADPH), Q9KCP9 (BH1520) contains NAP (NADP+), and human P30043 contains NAP. The first two are structural-genomics depositions. The human complex and its cofactor preference are described in PMID:11224564. Target coordinates are predicted. [3H2S](https://www.rcsb.org/structure/3H2S) · [3E8X](https://www.rcsb.org/structure/3E8X) · [1HDO](https://www.rcsb.org/structure/1HDO) · [Human BVR-B study](https://pubmed.ncbi.nlm.nih.gov/11224564/)

Download the [AlphaFold v6 model](https://alphafold.ebi.ac.uk/files/AF-Q88RP9-F1-model_v6.pdb) and the experimental [3H2S](https://files.rcsb.org/download/3H2S.pdb), [3E8X](https://files.rcsb.org/download/3E8X.pdb) and [1HDO](https://files.rcsb.org/download/1HDO.pdb) files. Run `just compare AF-Q88RP9-F1-model_v6.pdb 3H2S.pdb NDP`, then substitute `3E8X.pdb NAP` and `1HDO.pdb NAP`. The script accepts the structures, ligand and chain as inputs. Biopython 1.85 combinatorial extension aligns resolved C-alpha positions (window 8, maximum gap 30). Among the longest returned paths, the least-squares fit with the lowest RMSD is used. Selenomethionine is counted as methionine. A contact is a protein residue with any heavy atom within 4.0 Å of a ligand heavy atom in the experimental structure. Phosphate contacts use P2B and O1X/O2X/O3X. The counts refer to contacts measured in the crystal, mapped onto the target by alignment.

```
3H2S: 144 C-alpha pairs; RMSD 4.67 A; 21 identical residues
  Whole ligand: 24 crystal contacts; 22 aligned; 1 identical
  Adenosine 2'-phosphate: 4 crystal contacts; 2 aligned; 1 identical
    THR9 -> unaligned
    ARG32 -> ASP40
    ASP33 -> ASP41
    LYS36 -> unaligned
3E8X: 168 C-alpha pairs; RMSD 3.48 A; 27 identical residues
  Whole ligand: 22 crystal contacts; 20 aligned; 2 identical
  Adenosine 2'-phosphate: 3 crystal contacts; 3 aligned; 0 identical
    ASN9 -> GLU17
    ARG32 -> ASP40
    GLN36 -> ARG44
1HDO: 176 C-alpha pairs; RMSD 3.59 A; 30 identical residues
  Whole ligand: 25 crystal contacts; 25 aligned; 5 identical
  Adenosine 2'-phosphate: 4 crystal contacts; 4 aligned; 1 identical
    THR12 -> GLU17
    ARG35 -> ASP40
    ARG39 -> ARG44
    ARG78 -> ALA82
```

As a positive control, aligning 1HDO chain A to itself gave 200 identical C-alpha pairs at 0.00 Å RMSD, with all 25 ligand contacts and all four phosphate contacts recovered.

RS-counts.csv retains the header and complete PP_0080 row from the deposited KT2440 ribosome-profiling matrix (PMID:40413180). It records 1267, 1330 and 394 footprints for PP_RS00410. These are counts from native cultures. They support expression and provide no ligand or reaction measurement. [Count matrix at the source revision](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv)
