# PP_2372 receptor comparisons

The Pf-5 protein PFL_3664 (Q4KAG7) shares 202 identities across 361 global alignment columns with PP_2372. Its 1.60 Å structure, 3H75, contains sulfate and glycerol as its only non-water small molecules. The RCSB experimental protein sequence search used the Q88KB8 v1 precursor, minimum identity 0.20 and maximum E-value 0.01. 3H75 was the top hit (28 polymer entities returned). PDB describes the source as Pseudomonas fluorescens Pf-5, now Pseudomonas protegens Pf-5. The recombinant structure covers residues 23–361 of Q4KAG7. Its bound compounds do not establish a physiological sugar. [Pf-5 experimental structure](https://www.rcsb.org/structure/3H75)

Five of the twelve GafA positions within 4 Å of bound arabinofuranose in chain A of 5OCP have identical residues in PP_2372. Six align to different residues and one aligns to a gap. In particular, GafA Asp110 and Arg111 align to two asparagines in PP_2372. GafA and E. coli RbsB are experimental comparators for carbohydrate recognition, while their distinct pockets limit transfer of the particular ligand. Run `python compare_receptors.py` with Biopython and NumPy to repeat global precursor alignments and the 5OCP contact calculation. It maps deposited construct coordinates to precursor positions, includes both arabinofuranose anomers assigned to chain A, and excludes hydrogen and deuterium. [GafA study](https://pubmed.ncbi.nlm.nih.gov/36920280/) · [GafA structure](https://www.rcsb.org/structure/5OCP) · [RbsB structure study](https://pubmed.ncbi.nlm.nih.gov/1583688/)

```text
Q4KAG7.2: 202/361 identical
A0ABV4VKB0.1: 79/369 identical
  E33 -> E34
  S34 -> T35
  W36 -> W37
  R37 -> gap
  D110 -> N111
  R111 -> N112
  A161 -> A175
  R165 -> R179
  F189 -> W203
  N217 -> N229
  D245 -> N257
  L265 -> G277
P02925.1: 79/390 identical
P39265.1: 77/380 identical
P39325.1: 68/385 identical
```

## Location of glycerol in the Pf-5 homolog

In the chain A structural superposition, the nearest heavy atoms of 3H75 glycerol and 5OCP arabinofuranose are 0.44 Å apart (Cα CE RMSD 2.58 Å). All six Pf-5 side chains within 4 Å of glycerol are identical at the aligned PP_2372 positions F36, R179, W203, N229, N257 and H278. The deposited 3H75 growth solution lists 5 mM xylitol, 0.2 M potassium sulfate and 20% PEG 3350 at pH 6.5. It lists no monosaccharide or glycerol, and the coordinates contain glycerol rather than xylitol. The model places glycerol in the sugar cleft. The deposition does not identify its source or establish an affinity ranking for sugars and polyols.

| 3H75 chain A residue (author) | Q4KAG7.2 precursor | Q88KB8.1 precursor | Nearest side-chain atom to glycerol | Distance (Å) |
|---|---|---|---|---:|
| Phe66 | F37 | F36 | CD2–C2 | 3.84 |
| Arg199 | R182 | R179 | NH1–O2 | 2.90 |
| Trp223 | W206 | W203 | CD2–C3 | 3.91 |
| Asn249 | N232 | N229 | ND2–O3 | 2.98 |
| Asn277 | N260 | N257 | OD1–O2 | 2.72 |
| His298 | H281 | H278 | NE2–O1 | 3.18 |

Run `python locate_glycerol.py 3H75.cif 5OCP.cif` on the deposited mmCIF files with Biopython, SciPy and NumPy. The calculation superposes the protein chains, independently of ligand positions. It includes both modeled 5OCP sugar anomers. The contact table uses the 3H75 author coordinates, then maps the deposited construct sequence to the current Pf-5 and KT2440 precursors. [3H75 deposition](https://files.rcsb.org/download/3H75.cif) · [5OCP deposition](https://files.rcsb.org/download/5OCP.cif)

In 5OCP, GafA precursor Arg37, Asp110, Arg111, Asp245 and Leu265 contact the sugar through NH2, OD1, NH2, OD1 and CD2, respectively (3.16, 2.57, 2.87, 2.53 and 3.67 Å). The alignment places a gap opposite Arg37. The other four positions lose their guanidinium, carboxylate or hydrophobic side-chain chemistry in PP_2372. Ser34→Thr35 retains a hydroxyl and Phe189→Trp203 retains an aromatic ring. These comparisons bear on GafA's furanose selectivity.

## Family placement and scope

Among 58 edges of the PTHR46847 reference tree, the minimum-cost placement of PP_2372 is the terminal edge leading to Q89MX9 (PTN001282752), with 172 extra substitutions. The next edge costs 206. Q88KB8 and Q4KAG7 have no leaf in PANTHER 19.0 PTHR46847. Q89MX9 (Bradyrhizobium blr4063) and Q88KB8 have an SF2 assignment. The best edge descends from the PAINT sugar-receptor node PTN000794993 through PTN002083538, PTN002083541 and PTN009203605. This is a computed placement, not a PAINT annotation on Q88KB8. The PAINT IBD at PTN000794993 assigns monosaccharide binding to the sugar-receptor clade. The family review rates that node SOUND. Its term-level scope contrasts periplasmic receptors with LacI regulators, and its structured subfamily list names SF1 and SF3. PP_2372 has an SF2 match. The same node carries a SOUND periplasmic-space IBD. Its molecular-function assessment favors a monosaccharide; conservation of the polyol-occupied Pf-5 pocket leaves the ligand class open in this member. Its root transmembrane transport assessment at PTN005323160 supports a general process inference for a receptor; it supplies neither the membrane partner nor a sugar identity. No IBA rows were present for `just phylo PSEPK PP_2372`. Run `PYTHONPATH=src python genes/PSEPK/PP_2372/PP_2372-bioinformatics/place_receptor.py` with the PANTHER 19.0 reference database and MAFFT 7.505. It scores the extra substitutions for each insertion on the fixed alignment and tree, treating gaps as missing. [PANTHER family tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR46847)

```text
38 reference leaves, 58 edges, 313 columns, 295 aligned query residues
172  PTN009203605 -> PTN001282752 (AN31, 1 descendant leaves)
206  PTN009203605 -> PTN001282755 (AN32, 1 descendant leaves)
208  PTN005323162 -> PTN005323163 (AN3, 1 descendant leaves)
209  PTN005323160 -> PTN005323161 (AN1, 1 descendant leaves)
209  PTN005323160 -> PTN005323162 (AN2, 37 descendant leaves)
209  PTN002083541 -> PTN009203605 (AN30, 2 descendant leaves)
209  PTN005323162 -> PTN005323164 (AN4, 1 descendant leaves)
210  PTN002083538 -> PTN002083541 (AN29, 3 descendant leaves)
210  PTN005323165 -> PTN005323166 (AN6, 4 descendant leaves)
212  PTN005323162 -> PTN005323165 (AN5, 35 descendant leaves)
P02925: PTN005323160 -> PTN005323162 -> PTN005323165 -> PTN000794993 -> PTN002083538 -> PTN001282747 -> PTN008218835 -> PTN002083548 -> PTN002083551 -> PTN001293462 -> PTN000794996
P39265: PTN005323160 -> PTN005323162 -> PTN005323165 -> PTN000794993 -> PTN002083538 -> PTN001282747 -> PTN008218835 -> PTN002083548 -> PTN002083551 -> PTN001293462 -> PTN001293463
P39325: PTN005323160 -> PTN005323162 -> PTN005323165 -> PTN000794993 -> PTN002083538 -> PTN005323170 -> PTN005323171 -> PTN001293461
Q9X053: PTN005323160 -> PTN005323162 -> PTN005323165 -> PTN000794993 -> PTN002426061
Q89MX9: PTN005323160 -> PTN005323162 -> PTN005323165 -> PTN000794993 -> PTN002083538 -> PTN002083541 -> PTN009203605 -> PTN001282752
```

## Native context

The KT2440 profiling matrix reports 3771, 3509 and 2366 ribosome footprints for PP_2372 (PP_RS12375) in the three glucose-grown samples. RS-counts.csv retains the complete header and locus row. Across thirteen KT2440 measurements with D-glucose as the sole specified carbon source, PP_2372 insertion fitness ranged from −0.037 to 0.140. glucose-fitness.tsv includes all samples with expGroup equal to carbon source, condition_1 equal to D-Glucose and an empty condition_2, joined to the PP_2372 row by expName. Running `python extract_glucose_fitness.py SOURCE_DIR` on the two published CSV files reproduces glucose-fitness.tsv. The counts show translation under this condition. Fitness measures growth of the pooled insertion mutants and does not identify a transported sugar. [Published count matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) · [Published fitness and sample tables](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

PP_2371 (cysI) is on the opposite strand. PP_2373 is a short predicted protein on the same strand. Neither neighbor identifies a cognate ABC permease. No iJN1463 gene-reaction rule names PP_2372. Uptake through a distal partner remains possible. The neighborhood gives no basis for specifying an importer, sugar or chemotaxis receptor. [KT2440 locus records](https://rest.kegg.jp/get/ppu:PP_2371+ppu:PP_2372+ppu:PP_2373) · [iJN1463 model](https://bigg.ucsd.edu/models/iJN1463)
