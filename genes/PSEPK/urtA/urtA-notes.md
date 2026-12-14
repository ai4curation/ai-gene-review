# UrtA (PP_4841)

KT2440 UrtA (Q88DI4) shares 187 identical residues over 397 aligned residue pairs with C. glutamicum ATCC 13032 UrtA (Q8NRW1). Full-length UniProt sequences were aligned globally with Biopython PairwiseAligner, BLOSUM62, gap opening −10 and gap extension −0.5. The denominator counts alignment positions occupied by both proteins. [KT2440 sequence](https://www.uniprot.org/uniprotkb/Q88DI4/entry) · [C. glutamicum sequence](https://www.uniprot.org/uniprotkb/Q8NRW1/entry)

The urea-contact residues Ser122, Gln144, Tyr190 and Asn246 of Prochlorococcus marinus MIT 9313 UrtA (PDB 8HIC) align to Ser108, Gln130, Tyr176 and Asn235 in KT2440 UrtA. The same global alignment gives 200 identical residues among 396 aligned residue pairs. The homolog was crystallized with urea and its binding affinity was measured. [Urea-bound 8HIC](https://www.rcsb.org/structure/8HIC) · [Structural and molecular basis for urea recognition](https://pubmed.ncbi.nlm.nih.gov/37380083/)

Beckers and colleagues found that disruption of urtA, urtC or urtE in Corynebacterium glutamicum strongly reduced urea uptake while retaining urease activity. The authors report, “Each single gene disruption resulted in loss of urea transport activity”. Isoleucine and valine did not significantly compete with urea uptake in the C. glutamicum assay. These results distinguish the Urt system from related Liv amino-acid importers. [Beckers et al., 2004, Results and Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC524917/)

Valladares and colleagues assigned Anabaena PCC 7120 UrtA to the periplasm, UrtB and UrtC to the membrane, and UrtD and UrtE to the nucleotide-binding portion of the importer. Urea uptake fell in the urtA, urtB and urtE mutants. The genetic measurements establish the substrate of the Anabaena system. The individual structural roles were inferred from sequence. [Valladares et al., 2002](https://pubmed.ncbi.nlm.nih.gov/11929526/)

The KT2440 iJN1463 reconstruction assigns PP_4841 through PP_4845 jointly to ATP-dependent movement of urea from the periplasm to the cytoplasm. The reconstruction gives a five-gene AND rule for UREAabcpp. Its reaction is “atp_c + h2o_c + urea_p → adp_c + h_c + pi_c + urea_c”. KEGG independently lists PP_4841–PP_4845 under K11959–K11963 in the same order. Both resources supply functional assignments. [BiGG UREAabcpp](https://biggdata.ucsd.edu/models/iJN1463/reactions/UREAabcpp) · [KEGG locus](https://www.kegg.jp/entry/ppu:PP_4841)

Hervás et al. identified PP4841–PP4845 among the KT2440 nitrogen-responsive loci and described the cluster as a branched-chain amino-acid transporter. Their readout was transcription. Dąbrowska et al. subsequently listed urtA through urtD in Table 2 and named the first three proteins as urea transporter components. Neither expression study measured the transported ligand. [Hervás et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2223721/) · [Dąbrowska et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7801951/)

Urea uptake precedes the hydrolysis reaction described in the [urease biogenesis and urea hydrolysis module](../../../modules/urease_biogenesis_urea_hydrolysis.yaml). That module explicitly excludes transport from its scope.

The FEBA lookup returned no accessible KT2440 fitness data. The literature and protein records were checked manually.
