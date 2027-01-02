# PP_2870 receptor comparisons

The HatA precursor has 134 identities over 360 global alignment columns with PP_2870, compared with 84 over 399 for E. coli PotF. PP_2870 matches two of nine HatA signature residues and one of six PotF recognition residues in the global alignments. HatA Arg243 and Tyr303 align to Arg234 and Tyr293. Three differences that alter side-chain chemistry include HatA Phe37 to Gly37, Val135 to Trp128 and Tyr265 to Gly255. The analogous PotF pocket also differs, including Asp247 to Arg234. These comparisons support the receptor fold while leaving the physiological ligand open.

The experimental-structure sequence search used the 347-residue Q88IX9 version 2 precursor with the RCSB sequence service, protein target, E-value ceiling 0.01 and identity floor 0.15. Of 33 experimental polymer entities returned, the two highest-scoring entities were the same HatA protein with different ligands (9UK0 and 9X96). Search rank measures sequence similarity. Run `python compare_receptors.py` with Biopython 1.85 for the global alignments below. Positions use full precursor numbering. [HatA structure](https://www.rcsb.org/structure/9UK0) · [PotF binding-site study](https://pubmed.ncbi.nlm.nih.gov/9651355/)

```text
A0AA36XLZ6.1: 134/360 identical
  W33 -> Y33
  F37 -> G37
  D86 -> E86
  V135 -> W128
  F240 -> Y231
  R243 -> R234
  Y265 -> G255
  N267 -> D257
  Y303 -> Y293
Q89F76.1: 118/369 identical
Q6N0W2.1: 108/384 identical
P31133.3: 84/399 identical
  W37 -> G35
  S85 -> E86
  E185 -> D182
  W244 -> Y231
  D247 -> R234
  D278 -> D257
P0AFK9.1: 94/368 identical
```

The cd13589 profile includes RPA4648 (3RPW) and BLL6825 (4I1D). The authors reported weak stabilization by aromatic compounds and apo structures for these two proteins. Neither is a ligand-specific donor for PP_2870. The PTHR30222:SF2 classification agrees with HatA at the family-model level. Q88IX9 has no leaf in the PANTHER 19.0 family tree and no IBA row in GOA. [CDD profile](https://www.ncbi.nlm.nih.gov/Structure/cdd/cd13589) · [RPA4648 and BLL6825 study](https://pubmed.ncbi.nlm.nih.gov/23606130/)

## Native measurements and neighborhood

PP_2870 insertion fitness on L-proline, spermidine and putrescine as sole nitrogen sources ranged from −0.103 to 0.14 across six measurements. The 4-aminobutyrate and p-coumarate measurements also have absolute scores below 0.2. The table contains every available entry matching the five named condition_1 values, including carbon and nitrogen conditions and the indicated solvent controls. Join the PP_2870 row of rb_tn_Seq_332.csv to updated_sample_table.csv by expName. Growth in a pooled experiment measures a requirement under that condition and can be buffered by other transport systems. [Fitness and sample data](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

The ribosome-profiling dataset contains 148, 200 and 99 footprints for PP_2870 (PP_RS14900) in glucose-grown KT2440. RS-counts.csv preserves the header and the complete locus row. [Published count matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv)

PP_2869 encodes a predicted oxidoreductase on the opposite strand and PP_2871 encodes a putative class II aldolase/adducin-domain protein on the same strand. No iJN1463 gene-reaction rule contains PP_2870. The modeled putrescine importer can use several other receptors with shared distal permease subunits, so neighborhood alone cannot exclude uptake. Neither the genomic context nor the growth measurements identify the transmembrane partner or a signaling role. [KT2440 locus records](https://rest.kegg.jp/get/ppu:PP_2869+ppu:PP_2870+ppu:PP_2871) · [iJN1463 putrescine uptake rule](https://biggdata.ucsd.edu/api/v2/models/iJN1463/reactions/PTRCabcpp)
