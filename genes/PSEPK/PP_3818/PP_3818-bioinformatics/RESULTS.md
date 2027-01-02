# PP_3818 receptor and envelope domains

PP_3818 retains seven of ten phosphate-contact positions in Pseudomonas aeruginosa PstS (4OMB), eight of ten in the Clostridium perfringens receptor (4GD5), and five of ten in Synechocystis Sll0540 (9L8J). The RCSB sequence query used Q88GA6 v1 and experimental structures (minimum identity 0.25, E-value at most 0.001). Of 16 polymer-entity hits, the first four were chains from 9L8J. All three structures compared here contain phosphate in chain A. The receptor in 4OMB also has independent phosphate-binding measurements. The range of contact conservation and the substitutions near the start of the pocket limit inference about affinity or discrimination against other oxyanions. [4OMB](https://www.rcsb.org/structure/4OMB) · [4GD5](https://www.rcsb.org/structure/4GD5) · [9L8J](https://www.rcsb.org/structure/9L8J)

In the local alignment to the Acinetobacter OmpA domain (3TD5), the diaminopimelate-contacting Asp271 aligns to Val367 in PP_3818, while Arg286 aligns to Arg388. The alignment is local and divergent. It neither establishes peptidoglycan binding nor rules out a different wall contact. After cleavage of residues 1–18 the mature sequence starts with Glu19. The target record contains neither a transmembrane feature nor a lipid attachment site. The N-terminal phosphate receptor and C-terminal OmpA-like domain are compatible with export to the periplasm. [3TD5](https://www.rcsb.org/structure/3TD5)

Run `python compare_pockets.py` with Biopython and NumPy. Phosphate contacts are chain-A protein residues within 4 Å of a phosphate heavy atom. Positions on the left use deposited construct sequence numbering for the three phosphate structures and author numbering for 3TD5. Positions on the right use the Q88GA6 v1 precursor. The local alignments use BLOSUM62 with gap-open and extension penalties of 10 and 0.5. A gap includes positions outside the local alignment.

```text
9L8J chain A: 69/192 identical aligned residue pairs
  S13 -> gap
  T14 -> gap
  S15 -> gap
  G42 -> G83
  T43 -> S84
  S61 -> S102
  S132 -> S181
  G133 -> G182
  T134 -> T183
  D160 -> E207
5/10 contact positions identical
4OMB chain A: 81/290 identical aligned residue pairs
  S59 -> N61
  D60 -> E62
  T61 -> W63
  G88 -> G83
  S89 -> S84
  S107 -> S102
  R192 -> R177
  S196 -> S181
  G197 -> G182
  T198 -> T183
7/10 contact positions identical
4GD5 chain A: 70/234 identical aligned residue pairs
  S44 -> S28
  T45 -> N29
  S46 -> T30
  G73 -> G83
  S74 -> S84
  S92 -> S102
  R158 -> R177
  S162 -> S181
  G163 -> G182
  T164 -> T183
8/10 contact positions identical
3TD5 chain A: diaminopimelate-site comparison (author numbering)
  D271 -> V367
  R286 -> R388
```

PP_3817 encodes an annotated polyamine transporter ATPase on the same strand. PP_3819 (gor) is on the opposite strand. The adjacent genes do not form a recognizable pstSCAB operon with PP_3818. These observations leave a distal uptake partner possible. [KT2440 locus records](https://rest.kegg.jp/get/ppu:PP_3817+ppu:PP_3818+ppu:PP_3819)

The native KT2440 ribosome profiling matrix records 2557, 2383 and 1367 footprints for PP_3818. RS-counts.csv preserves the header and complete locus row. These counts document translation in glucose-grown cells. [Published count matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv)
