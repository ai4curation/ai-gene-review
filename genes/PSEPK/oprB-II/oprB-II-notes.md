# oprB-II evidence notes

## 2026-12-14

OprB-II shares 318 identical residues across 444 aligned residue pairs with the structurally characterized F1 OprB outer-membrane sugar channel (A5VZA8, PDB 4GEY). The full-length alignment spans 447 columns. Van den Berg resolved a glucose-occupied constriction in the F1 channel and found that it preferentially passes monosaccharides. This supports the channel mechanism by homology. [F1 structure and transport study](https://pubmed.ncbi.nlm.nih.gov/23066028/) · [PDB 4GEY](https://www.rcsb.org/structure/4GEY)

Del Castillo and colleagues identify PP_1445 as one of two glucose-responsive outer-membrane porins in KT2440. Table 5 reports an expression ratio of 1.96 for PP1445 on glucose relative to citrate. Its gene lies next to gcd, which encodes the periplasm-facing glucose dehydrogenase, and is transcribed separately from gcd. Expression and family membership support involvement in uptake. The contribution to glucose flux through this individual pore was not measured in that study. [Del Castillo et al., 2007, results and Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC1951859/)

InterPro IPR007049 describes a carbohydrate-selective OprB channel and explicitly places sugar passage at the outer membrane. The uptake endpoint for the porin is the periplasm. Crossing the inner membrane requires a separate transporter. [InterPro IPR007049](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR007049/)

For the sequence comparison, I used the KT2440 precursor from the local UniProt record and the full-length UniProt sequence of the named PDB chain A homolog. Biopython PairwiseAligner used a global BLOSUM62 alignment with gap-open score −10 and gap-extension score −0.5. The counts above specify exact matches and positions occupied in both proteins.

Periplasmic glucose can enter the [2-ketogluconate loop](../../../modules/pseudomonad_2_ketogluconate_loop.yaml) or reach glucokinase through GtsABCD. The loop starts with periplasm-facing glucose dehydrogenase and explicitly places porin-mediated entry upstream.

Automated deep research was unavailable in this runtime. I checked the primary literature and sequence records directly. The FEBA lookup returned no accessible data source.
