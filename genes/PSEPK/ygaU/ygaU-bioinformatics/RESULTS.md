# KT2440 YgaU and the potassium-binding site of E. coli Kbp

A global alignment of KT2440 YgaU (Q88R76) and E. coli K-12 Kbp (P0ADE6) gives 85 identical residues among 144 aligned residue pairs (59.0%). The alignment covers 144 of 146 KT2440 residues and 144 of 149 K-12 residues. The BON and LysM domains occur in the same order in each sequence. Their UniProt feature intervals are 15–88 and 95–144 in KT2440 and 23–91 and 97–146 in K-12. [Q88R76 v105](https://rest.uniprot.org/unisave/Q88R76?versions=105&format=txt) · [P0ADE6 v128](https://rest.uniprot.org/unisave/P0ADE6?versions=128&format=txt)

Ashraf et al. measured potassium binding to purified E. coli Kbp by isothermal titration calorimetry (Figure 1f and Table S1). The isolated BON domain bound potassium much more weakly than the intact protein. Torres Cabán et al. identified five backbone carbonyls in native E. coli Kbp by NMR using thallium(I) as a potassium mimic. They used these positions to restrain potassium in the refined structure (Figure 2 and PDB 7PVC). [Binding assay](https://doi.org/10.1016/j.str.2016.03.017) · [Site assignment](https://doi.org/10.1021/acssensors.1c02201)

| E. coli Kbp position | Aligned KT2440 YgaU position |
| --- | --- |
| Val7 | Val7 |
| Ala10 | Ala10 |
| Gly75 | Gly72 |
| Ile77 | Ile74 |
| Ile80 | Val77 |

Both binding-site loops align. Four of the five corresponding residues are identical and the fifth is a conservative isoleucine-to-valine substitution. The donor ligands come from the peptide backbone. The alignment supports conservation of the binding site while leaving its geometry and affinity in the KT2440 protein unmeasured.

## Native fitness

The PP_0258 row in the Borchert et al. matrix has 332 growth measurements. Its minimum is −1.066 on 4-acetoxybenzoate (set101IT034) and its maximum is 0.705 on glutamate supplied as the monopotassium salt (set10IT008). The latter is a carbon-source experiment. Neither extreme establishes a physiological response to varying potassium. [Fitness study](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Data revision](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

## Reproduction

Save the linked P0ADE6 v128 UniSave flat file as `P0ADE6.txt`. Place `rb_tn_Seq_332.csv` and `updated_sample_table.csv` from the linked data revision in a directory named `raw_data`. From this directory run `python compare_kbp.py P0ADE6.txt raw_data` with Biopython. The script reads the archived KT2440 sequence in the parent gene folder. It uses the first global BLOSUM62 alignment with gap opening −10 and extension −0.5 and excludes gap columns from the identity denominator.
