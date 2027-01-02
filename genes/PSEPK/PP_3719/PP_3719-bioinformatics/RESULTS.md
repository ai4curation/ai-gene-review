# PP_3719 ligand recognition and transport evidence

Five of the six mapped E. coli PotF binding residues are identical in PP_3719. Asn84 occupies the position of E. coli Ser85. The target retains both mapped tryptophans and all three mapped acidic residues. Asparagine can participate in hydrogen bonding but lacks the serine hydroxyl. The alignment supports recognition of the ligand class. Its affinity and preference among polyamines require measurement. [PotF structure and mutational analysis](https://pubmed.ncbi.nlm.nih.gov/9651355/)

PP_3719 shares 160 of 375 global alignment columns with identical residues with E. coli PotF, 122 of 382 with E. coli PotD and 94 of 401 with V. cholerae NspS. Run `python compare_receptors.py` with Biopython 1.85 to align the complete precursors. The script checks accession, sequence version and reference site identities. It uses BLOSUM62 and global gap-opening and extension scores of −10 and −0.5. Alignment lengths include gaps.

```text
P31133: 160/375 identical
  W37 -> W36
  S85 -> N84
  E185 -> E183
  W244 -> W241
  D247 -> D244
  D278 -> D275
P0AFK9: 122/382 identical
Q9KU25: 94/401 identical
```

PP_3719 insertion fitness was −0.102 and −0.008 with putrescine dihydrochloride as the nitrogen source and −0.079 and 0.009 with spermidine. The scores show little growth disadvantage in these two conditions. A redundant importer could mask an uptake contribution. These pooled growth measurements cannot establish ligand binding, transport or sensing. The accompanying nitrogen-source-fitness.tsv retains both replicate scores for each of the five tested polyamine or diamine nitrogen sources. To reproduce the extract, select the single-solute nitrogen-source rows for the five listed condition_1 values in updated_sample_table.csv, then read each expName column on the PP_3719 row of rb_tn_Seq_332.csv. [KT2440 fitness study](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Source matrices at the analyzed revision](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

The iJN1463 putrescine uptake reaction assigns several receptors to the same distal membrane components, PP_5177, PP_5178 and PP_5179. PP_3719 does not occur in the reaction rule below. The model provides no assignment for this receptor. Its immediate neighbors encode a putative aminotransferase (PP_3718) and a putative NAD(P)H quinone oxidoreductase (PP_3720). A receptor can act with a distant membrane protein, so spacing cannot distinguish import from sensing. [BiGG reaction](https://biggdata.ucsd.edu/api/v2/models/iJN1463/reactions/PTRCabcpp) · [KT2440 locus records](https://rest.kegg.jp/get/ppu:PP_3718+ppu:PP_3719+ppu:PP_3720)

```text
(PP_0411 and PP_0413 and PP_0414 and PP_0412) or (PP_5180 and PP_5179 and PP_5178 and PP_5177) or (PP_5181 and PP_5179 and PP_5178 and PP_5177) or (PP_3147 and PP_5179 and PP_5178 and PP_5177) or (PP_5341 and PP_5179 and PP_5178 and PP_5177) or (PP_0873 and PP_5179 and PP_5178 and PP_5177)
```

The primary ribosome-profiling matrix records 529, 634 and 293 footprints for PP_3719 in three glucose-grown KT2440 cultures. RS-counts.csv contains its header and the full PP_RS19365 row. [Profiling study](https://pubmed.ncbi.nlm.nih.gov/40413180/) · [Deposited matrix](https://raw.githubusercontent.com/jdtibochab/pputidame/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv)

## PANTHER 19.0 tree placement

The three imported annotations are IEA. `just phylo PSEPK PP_3719` reported no IBA rows and produced no gene-level tree file. A direct accession lookup in the release tree for PTHR30222 found no Q88GK2 leaf. InterPro reports an SF12 model match spanning residues 6–363. Its target record gives a subfamily identifier but no target PTN. [InterPro match on Q88GK2](https://www.ebi.ac.uk/interpro/api/entry/panther/PTHR30222/protein/uniprot/Q88GK2/)

PTN002410366 separates the PotF branch (PTN002524385) from PTN002015567, which includes the NspS sensor and the experimentally characterized uptake receptors SpuD and SpuE. E. coli PotD branches outside this group under PTN002410383. The Pseudomonas uptake receptors descend from PTN002410372 within PTN002015567. This topology explains why a sensor name on the subfamily cannot distinguish the process. [PANTHER family tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30222) · [PAO1 mutant uptake measurements](https://pubmed.ncbi.nlm.nih.gov/12081945/) · [NspS signaling study](https://pubmed.ncbi.nlm.nih.gov/24530989/)

The two minimum-cost placements of Q88GK2 were on the stem of PTN000766942 and the terminal edge to PA0295 (PTN002410374) within the PotF branch. Each added 157 substitutions. The next best edge required 163. These are placements inferred for this review. Neither the SF12 match nor this comparison establishes a target-specific experimental seed or a cognate partner.

To reproduce the calculation, run `PYTHONPATH=src python genes/PSEPK/PP_3719/PP_3719-bioinformatics/place_receptor.py` from the repository root with the release database used by `just phylo` and MAFFT 7.505 on PATH. The script adds Q88GK2 to the fixed 113-leaf alignment while preserving all 389 reference columns (354 aligned target residues). It evaluates all 193 reference-tree edges by equal-cost amino-acid parsimony, retaining the original multifurcations and treating gaps as missing states. Each score counts additional substitutions relative to the same tree without Q88GK2. The scores do not estimate branch probabilities.

```text
113 reference leaves, 193 edges, 389 columns, 354 aligned query residues
157  PTN008624361 -> PTN000766942 (AN141, 19 descendant leaves)
157  PTN002524386 -> PTN002410374 (AN161, 1 descendant leaves)
163  PTN000766942 -> PTN002824622 (AN142, 3 descendant leaves)
164  PTN000766942 -> PTN000766943 (AN146, 1 descendant leaves)
168  PTN002410372 -> PTN002410373 (AN153, 1 descendant leaves)
169  PTN002524385 -> PTN002524386 (AN160, 2 descendant leaves)
169  PTN002524386 -> PTN002410378 (AN162, 1 descendant leaves)
170  PTN000766942 -> PTN002410366 (AN147, 15 descendant leaves)
170  PTN002015567 -> PTN002015577 (AN150, 1 descendant leaves)
170  PTN002410372 -> PTN002410377 (AN156, 1 descendant leaves)
P31133: PTN001249912 -> PTN000766935 -> PTN008624361 -> PTN000766942 -> PTN002410366 -> PTN002524385 -> PTN002015570 -> PTN007824380 -> PTN000766953
P0AFK9: PTN001249912 -> PTN000766935 -> PTN008624361 -> PTN002410383 -> PTN001575706 -> PTN002015582 -> PTN000766975
Q9KU25: PTN001249912 -> PTN000766935 -> PTN008624361 -> PTN000766942 -> PTN002410366 -> PTN002015567 -> PTN002015577
Q9I6J1: PTN001249912 -> PTN000766935 -> PTN008624361 -> PTN000766942 -> PTN002410366 -> PTN002015567 -> PTN002410372 -> PTN002410379
Q9I6J0: PTN001249912 -> PTN000766935 -> PTN008624361 -> PTN000766942 -> PTN002410366 -> PTN002015567 -> PTN002410372 -> PTN002410380
```
