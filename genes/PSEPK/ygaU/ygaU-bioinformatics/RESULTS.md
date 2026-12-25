# Potassium-binding site comparison for KT2440 YgaU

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

PAO1 Kbp (NP_253865.1, UniProtKB Q9HU11) and KT2440 YgaU share 105 identical residues across 145 aligned pairs (72.4%). The alignment covers all 145 PAO1 residues and 145 of 146 KT2440 residues. PAO1 V7, A10, G72, V74 and V77 align to KT2440 V7, A10, G72, I74 and V77, respectively. Both Pseudomonas proteins therefore carry valine at the position corresponding to E. coli I80. The PAO1 fluorescent fusion mNG-Pa-Kbp retained a potassium response in an isotonic titration (Figure 3b). These data support tolerance of the I80V change. The indicator and KT2440 YgaU are distinct proteins. [Versioned PAO1 sequence](https://www.ncbi.nlm.nih.gov/protein/NP_253865.1) · [UniProt Q9HU11](https://www.uniprot.org/uniprotkb/Q9HU11/entry) · [Primary paper, Figure 3](https://pubmed.ncbi.nlm.nih.gov/35427452/)

Roma-Rodrigues et al. identified PP_0258 in three KT2440 membrane preparations. The [gene-specific table](PMID_20153847-fractions.tsv) reproduces the spot, protein name, accession, Mascot score and peptide count from the corresponding row of each [published supplementary table](https://ars.els-cdn.com/content/image/1-s2.0-S1874391910000400-mmc1.doc). [Paper](https://pubmed.ncbi.nlm.nih.gov/20153847/)

The CC row maps through the [SL-0086 crosswalk](uniprotkb_sl2go-excerpt.txt). [GO mapping file](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

## Native fitness

The PP_0258 row in the Borchert et al. matrix has 332 growth measurements. Its minimum is −1.066 on 4-acetoxybenzoate (set101IT034) and its maximum is 0.705 on glutamate supplied as the monopotassium salt (set10IT008). The latter is a carbon-source experiment. Neither extreme establishes a physiological response to varying potassium. [Fitness study](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Data revision](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

## Reproduction

Save the linked P0ADE6 v128 UniSave flat file as `P0ADE6.txt`. Place `rb_tn_Seq_332.csv` and `updated_sample_table.csv` from the linked data revision in a directory named `raw_data`. From this directory run `uv run --script compare_kbp.py P0ADE6.txt raw_data` (Biopython 1.85, pinned in the script). The script reads the archived KT2440 sequence and the [PAO1 RefSeq FASTA](NP_253865.1.faa). It maps the five measured E. coli sites onto PAO1 before comparing each donor with KT2440. It uses the first global BLOSUM62 alignment with gap opening −10 and extension −0.5 and excludes gap columns from the identity denominator.
