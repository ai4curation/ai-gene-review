# PP_3391 sequence and substrate comparisons

PP_3391 (Q88HG7, sequence version 1) has a major facilitator superfamily (MFS) profile across residues 30–437. Phobius predicts twelve transmembrane helices in the 438-residue protein. The ExuT/GudP-like CDD profile cd17319 occurs in PP_3391, the AB4 tartrate-utilization protein TtuB, and the E. coli K-12 hexuronate carrier ExuT. Daley et al. mapped the topology of E. coli inner-membrane proteins. The reviewed ExuT record attributes its inner-membrane location to that study. The shared fold and target topology support an inner-membrane location for PP_3391. [PP_3391](https://www.uniprot.org/uniprotkb/Q88HG7/entry) · [ExuT](https://www.uniprot.org/uniprotkb/P0AA78/entry) · [Daley et al.](https://pubmed.ncbi.nlm.nih.gov/15919996/)

PP_3391 and A. vitis AB4 TtuB (Q44470, sequence version 1) share 166 identical residues across 449 global alignment columns (37.0%). The denominator includes gaps. Both proteins belong to PTHR43791:SF36. The same subfamily includes a plasmid protein annotated as a phthalate transporter (Pht1, Q05181) and the putative KT2440 metabolite transporter NicT (Q88FY6). The subfamily assignment alone cannot distinguish these substrate hypotheses. Crouzet and Otten linked the AB4 protein to tartrate entry by mutational analysis. The sequence comparison makes tartrate a candidate for PP_3391, but cannot establish which compound it transports in KT2440. [PTHR43791 member records](../../../../interpro/panther/PTHR43791/PTHR43791-entries.csv) · [AB4 TtuB](https://www.uniprot.org/uniprotkb/Q44470/entry) · [Crouzet and Otten](https://pubmed.ncbi.nlm.nih.gov/7592429/)

None of the 332 samples in the Borchert et al. KT2440 fitness metadata names tartrate or tartaric acid. We searched the primary and secondary condition fields and the short, long and combined condition descriptions. This screen therefore gives no tartrate-specific fitness measurement for PP_3391. [Borchert et al.](https://pubmed.ncbi.nlm.nih.gov/38323821/) · [Sample metadata at the analyzed revision](https://github.com/fModules/putida-code/blob/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data/updated_sample_table.csv)

## Reproduction

Run the command below from the repository root. It aligns the deposited UniProt sequences with Biopython using BLOSUM62 and global affine gap scores of −10 (open) and −0.5 (extend), then reads the pinned sample table. Use `--samples PATH` to read a local copy of the same table.

```sh
uv run python genes/PSEPK/PP_3391/PP_3391-bioinformatics/compare_evidence.py
```
