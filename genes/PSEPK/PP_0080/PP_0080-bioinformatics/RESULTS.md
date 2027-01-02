# PP_0080 and dinucleotide-binding structures

The PP_0080 model aligns to 144 C-alpha positions in the NADPH-bound Lactobacillus casei structure 3H2S, 168 in the NADP-bound Bacillus halodurans structure 3E8X and 176 in human BVR-B bound to NADP in 1HDO. Of the 24, 22 and 25 residues contacting the dinucleotide in those three crystals, respectively, 22, 20 and 25 have structurally aligned positions in PP_0080. A C-alpha pairing locates corresponding fold positions. The control below tests whether such pairings distinguish cofactor classes. A basic residue contacting the adenosine 2′-phosphate in each crystal aligns to Asp40 in the target model. Only one of the four human phosphate-contact residues is identical in PP_0080. The low side-chain identity at contact positions limits inference about ligand specificity. These comparisons do not determine substrate, affinity, cofactor preference or the oxidation state of the native ligand.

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

The target has a more specific sequence assignment in addition to the Rossmann fold. RefSeq WP_010951486.1 assigns residues 10–201 of PP_0080 to YwnB (CDD:442154, COG2910), a putative NADH-flavin reductase family explicitly designated as a general function prediction. The region and its qualifier are recorded in the FEATURES section of the [versioned target record](https://www.ncbi.nlm.nih.gov/sviewer/viewer.fcgi?id=WP_010951486.1&db=protein&report=genpept&retmode=text).

### Control for recovery of contact positions

Rat catechol O-methyltransferase (COMT, P22734) uses S-adenosylmethionine (SAM) as its methyl donor (PMID:8127373). Chain A of 1VID has the Rossmann fold (CATH 3.40.50.150) and contains SAM, magnesium and dinitrocatechol. Using it as the mobile chain against the same three reference chains measures how many pocket positions a different cofactor-binding protein recovers. [1VID coordinates](https://files.rcsb.org/download/1VID.pdb) · [CATH domain 1vidA00](https://www.cathdb.info/version/latest/domain/1vidA00)

| Ligand-bound reference | Q88RP9 aligned / contacts (identical) | COMT aligned / contacts (identical) | COMT aligned C-alpha pairs | COMT RMSD (Å) |
| --- | ---: | ---: | ---: | ---: |
| 3H2S, NADPH | 22/24 (1) | 20/24 (1) | 120 | 4.65 |
| 3E8X, NADP+ | 20/22 (2) | 18/22 (2) | 128 | 4.57 |
| 1HDO, NADP+ | 25/25 (5) | 22/25 (0) | 128 | 4.08 |

COMT recovers most of the crystal contact positions despite using SAM. Even the 3E8X phosphate-contact Arg32 aligns to an aspartate in COMT (Asp94). Thus mapping a ligand-contacting residue by its C-alpha position gives little evidence of ligand identity or side-chain binding geometry.

### Does Asp40 or Asp41 identify NAD binding?

The target sequence contains adjacent Asp40 and Asp41. An acidic side chain can accept hydrogen bonds from the free 2′/3′-hydroxyls of adenosine ribose and disfavor its 2′-phosphate. This gives a biochemical reason to test NAD first. Yeast alcohol dehydrogenase I provides an experimental precedent for the contribution of an aspartate to this preference (PMID:2054345). Asp41 in Q88RP9 also aligns to Asp33 in NADPH-bound 3H2S, and Arg44 aligns to a phosphate-contacting residue in both 3E8X and 1HDO.

Chain A of porcine cytosolic malate dehydrogenase (4MDH) provides an independent comparison with bound NAD (PMID:2775751). The 4MDH Asp41 carboxylate lies 2.84 Å from O2B and 3.19 Å from O3B (shortest distances to either carboxylate oxygen). In the NAD-bound 4MDH alignment, the ribose-contacting Asp41 maps to PP_0080 Val39 and the adjacent Ile42 maps to Asp40. The alignment places the acidic patch near the ribose but does not establish a shared hydrogen-bonding side chain. [4MDH coordinates](https://files.rcsb.org/download/4MDH.pdb)

```
4MDH: 112 C-alpha pairs; RMSD 4.85 A; 8 identical residues
  Whole ligand: 23 crystal contacts; 20 aligned; 3 identical
  Adenosine 2'/3'-hydroxyls: 4 crystal contacts; 4 aligned; 0 identical
    ALA12 -> GLU17
    GLY13 -> SER18
    ASP41 -> VAL39
    ILE42 -> ASP40
```

RS-counts.csv retains the header and complete PP_0080 row from the deposited KT2440 ribosome-profiling matrix (PMID:40413180). It records 1267, 1330 and 394 footprints for PP_RS00410. These are counts from native cultures. They support expression and provide no ligand or reaction measurement. [Count matrix at the source revision](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv)
