# Protein and RNA assignments in 5T2A

Zhang et al. identified their experimental material as strain 1S LdBob. “Cells of L. donovani, strain 1S LdBob (MHOM/SD/62/1S-CI2D) obtained from S. Beverley at Washington University in St Louis, were authenticated by sequencing of minicircles and maxicircles of kinetoplast-mitochondrial DNA (ref. 34).” Their deposition statement distinguishes the two models. “The coordinates of atomic models of the leishmanial and human ribosomes have been deposited in the Protein Data Bank under the accession number 5T2A and 5T2C, respectively.” [PMID:27752045, Methods and Data availability](https://pmc.ncbi.nlm.nih.gov/articles/PMC5071889/)

## Which RNA ends were assigned?

The nomenclature here follows Figure 5 of Zhang et al. The author chains are B for LSU-β, F for srRNA3 and G for srRNA2. The mmCIF entity and alignment records below associate each name with a chain. Chain F has atom records for polymer positions 3–73. The claim about the 5′ end refers to the region assigned by the authors. The first two nucleotides have no coordinates in this model. “Notably, uL13-pin binds the 5′ end of srRNA3 and 5′ end of srRNA2 on one side of the pocket.” [PMID:27752045, Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5071889/) · [Deposited mmCIF](https://files.rcsb.org/download/5T2A.cif.gz)

```text
2  polymer nat LSU-beta    471465.188 1 ? ? ? ?
6  polymer nat srRNA3      23360.961  1 ? ? ? ?
7  polymer nat srRNA2      59084.016  1 ? ? ? ?
13 polymer nat uL13        25479.178  1 ? ? ? ?
36 polymer nat eL33        16492.312  1 ? ? ? ?

2  2  5T2A B  1 ? 1465 ? 5T2A      0       ? 1464    ? 0  1464
6  6  5T2A F  1 ? 73   ? 5T2A      1       ? 73      ? 1  73
7  7  5T2A G  1 ? 183  ? 5019758   429     ? 611     ? 1  183
13 13 5T2A M  1 ? 222  ? 5T2A      1       ? 222     ? 1  222
36 36 5T2A j  1 ? 144  ? E9BR22    1       ? 144     ? 1  144
```

Shalev-Benami et al. describe a larger cluster of RNA ends in their independent structure. “Focal point I includes both 5’ and 3’ ends of delta, epsilon and zeta, as well as the 5’ end of the 5.8S rRNA (Fig. 3B).” A global comparison of the deposited RNA sequences identifies Zhang’s srRNA2 (5T2A chain G) with delta (3JCS chain 4, 181 of 183 positions identical, no gaps), and srRNA3 (5T2A chain F) with zeta (3JCS chain 6, 72 identical positions, one mismatch and three gap positions). Figure 3B locates the cluster. The individual protein–RNA contacts are assigned from Zhang’s Figure 5. [PMID:27373148, Figure 3B](https://pubmed.ncbi.nlm.nih.gov/27373148/) · [PMID:27752045, Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5071889/) · [3JCS mmCIF](https://files.rcsb.org/download/3JCS.cif.gz) · [5T2A mmCIF](https://files.rcsb.org/download/5T2A.cif.gz)

## Protein identities

The deposited 222-residue uL13 polymer (author chain M) matches UniParc UPI00097159CE at every position. The archive cross-reference below identifies 5T2A chain M directly. Chain M and A0A3Q8IN17 match at 220 of 222 positions. Relative to chain M, A0A3Q8IN17 has D195E and S199A. Residues 1–194, including Arg6 of the RNA-contacting pin, are identical. A0A3Q8IN17 represents uL13 at the species level. UniParc preserves the exact LdBob structure sequence. [5T2A entity 13](https://data.rcsb.org/rest/v1/core/polymer_entity/5T2A/13) · [UniParc sequence and cross-reference](https://rest.uniprot.org/uniparc/UPI00097159CE) · [UniProtKB species representative](https://www.uniprot.org/uniprotkb/A0A3Q8IN17/entry)

Zhang et al. identify the contact involving Arg6. “On another side of the binding pocket, Arg6 of uL13-pin binds the 3′ end of srRNA2 (Fig. 5e, Supplementary Fig. 11a).” [PMID:27752045, Figure 5e](https://pmc.ncbi.nlm.nih.gov/articles/PMC5071889/)

```json
{"database":"PDB","id":"5t2a","versionI":1,"active":true,"created":"2017-01-20","lastUpdated":"2026-08-21","organism":{"scientificName":"Leishmania donovani","taxonId":5661},"chain":"M"}
```

The eL33 polymer is author chain j (label chain JA). Its 144 residues match UniProtKB A0A3Q8II82. The original mmCIF alignment names E9BR22, now a secondary accession of A0A3Q8II82. The current SIFTS cross-reference from RCSB appears below. These full-length comparisons use deposited sequences. For M and j the first modeled positions are 2 and 13, respectively. [5T2A entity 36](https://data.rcsb.org/rest/v1/core/polymer_entity/5T2A/36) · [UniProtKB accession history and sequence](https://rest.uniprot.org/uniprotkb/A0A3Q8II82.json)

```json
{"database_accession":"A0A3Q8II82","database_name":"UniProt","entity_sequence_coverage":1.0,"provenance_source":"SIFTS","reference_sequence_coverage":1.0}
```

The structure supports contact between eL33 and the srRNA3 backbone. The stabilizing effect at its 3′ end is the authors’ interpretation. “A previously unmodeled trypanosome-specific extension of eL33 interacts with the backbone of srRNA3 at the base of the KSD (Fig. 5c,g, Supplementary Fig. 4e). We propose that this extension may also help secure the 3′ end of srRNA3.” [PMID:27752045, Results and Figure 5g](https://pmc.ncbi.nlm.nih.gov/articles/PMC5071889/)

## eL28 at the LSU-α junction

Zhang et al. assign the protein contact to ES42L, in LSU-α. They describe the nearby RNA pairing separately in Figure 6. “We suggest that the kissing–helix interaction stabilizes ES42L in conjunction with the Leishmania unique protein extension of eL28.” [PMID:27752045, Results and Figure 6](https://pubmed.ncbi.nlm.nih.gov/27752045/)

For the eL28 assignment, we compared the complete deposited polymer sequences with the two *L. donovani* CL records. Both 5T2A entity 27 (author chain a) and 3JCS entity 34 (author chain Z) match A0A3Q8I959 at 147 of 147 positions. A0A3Q8I930 matches 146 of 147 and has Ser at position 71, where the deposited polymers and A0A3Q8I959 have Asn. The comparison identifies the representative sequence for the structural model. It leaves expression of the two CL loci unresolved. [RCSB response](leido_split_rrna_stabilization-source-analysis/el28-rcsb.json) · [RCSB query](https://data.rcsb.org/graphql?query=%7Bpolymer_entities%28entity_ids%3A%5B%225T2A_27%22%2C%223JCS_34%22%5D%29%7Brcsb_id+rcsb_polymer_entity%7Bpdbx_description%7D+rcsb_polymer_entity_container_identifiers%7Basym_ids+auth_asym_ids+reference_sequence_identifiers%7Bdatabase_name+database_accession+provenance_source%7D%7D+entity_poly%7Bpdbx_seq_one_letter_code_can%7D%7D%7D) · [UniProtKB response](leido_split_rrna_stabilization-source-analysis/el28-uniprot.tsv) · [UniProtKB query](https://rest.uniprot.org/uniprotkb/search?query=accession%3AA0A3Q8I959+OR+accession%3AA0A3Q8I930&fields=accession%2Cprotein_name%2Cgene_names%2Corganism_id%2Clength%2Csequence&format=tsv)

## eL8 at focal point II

Figure 3C shows the 3′ end of 5.8S rRNA and the 5′ end of LSU-α alongside eL8 in the mature large subunit from Ethiopian *L. donovani* promastigotes. The authors propose a role for 5.8S in assembly. The structure establishes the arrangement of the mature RNAs but does not measure their folding order. [Shalev-Benami et al., Figure 3C](https://pubmed.ncbi.nlm.nih.gov/27373148/)

In 3JCS, eL8 is entity 15 (author chain G), 5.8S is entity 7 (chain 7) and LSU-α is entity 1 (chain 1). The depositor supplied E9B949 as the eL8 cross-reference. The full CL sequence A0A3S7WPW6 matches residues 85–348 of the 348-residue deposited polymer without substitutions or gaps. PDBe reports coordinates for residues 113–338, all within that match. UniProt lists two CL loci under A0A3S7WPW6. The accession represents the observed protein region without assigning its expression to either CL locus or resolving the additional 84 N-terminal residues. [RCSB response](leido_split_rrna_stabilization-source-analysis/el8-rcsb.json) · [RCSB query](https://data.rcsb.org/graphql?query=%7Bprotein%3Apolymer_entity%28entry_id%3A%223JCS%22%2Centity_id%3A%2215%22%29%7Brcsb_id+rcsb_polymer_entity%7Bpdbx_description%7D+rcsb_polymer_entity_container_identifiers%7Bauth_asym_ids+reference_sequence_identifiers%7Bdatabase_accession+provenance_source%7D%7D+entity_poly%7Bpdbx_seq_one_letter_code_can%7D%7D+rnas%3Apolymer_entities%28entity_ids%3A%5B%223JCS_1%22%2C%223JCS_7%22%5D%29%7Brcsb_id+rcsb_polymer_entity%7Bpdbx_description%7D+rcsb_polymer_entity_container_identifiers%7Bauth_asym_ids%7D%7D%7D) · [PDBe coverage](leido_split_rrna_stabilization-source-analysis/el8-coverage.json) · [PDBe query](https://www.ebi.ac.uk/pdbe/api/pdb/entry/polymer_coverage/3jcs/chain/G) · [UniProtKB response](leido_split_rrna_stabilization-source-analysis/el8-uniprot.tsv) · [UniProtKB query](https://rest.uniprot.org/uniprotkb/search?query=accession%3AA0A3S7WPW6&fields=accession%2Cprotein_name%2Cgene_names%2Corganism_id%2Clength%2Csequence&format=tsv)

The archived BPK282A1 record E9B949 (LDBPK_070550, entry version 76) encodes all 348 residues of the deposited sequence. The BPK282A1 and CL records therefore differ in their annotated N termini. Neither sequence comparison nor the resolved density identifies the native translation start. [E9B949 version 76](https://rest.uniprot.org/unisave/E9B949?format=txt&versions=76)

The mature 3JCS and 5T2A models each place eL8 within 3 Å of both RNA chains near their converging ends. The table records one example per RNA in each model. Atom identifiers use author chain and residue numbers, followed by mmCIF label residue numbers and Cartesian coordinates in Å. Distances are Euclidean distances between the indicated model-1 atoms of positive occupancy. These coordinate measurements are independent checks of Figure 3C. [Coordinate pairs](leido_split_rrna_stabilization-source-analysis/el8-junction-distances.tsv) · [3JCS coordinates](https://files.rcsb.org/download/3JCS.cif.gz) · [5T2A coordinates](https://files.rcsb.org/download/5T2A.cif.gz)

In 5T2A, eL8 is entity 48 (author chain v, label chain VA), and 5.8S rRNA is entity 3 (chain C). The deposited 5.8S polymers have different starting points. The first 91 positions of the 262-position 5T2A polymer precede the region aligned to the 171-position 3JCS polymer and have no modeled atoms. Both sequences end in `AGUGUCGAAC`, at label positions 253–262 in 5T2A and 162–171 in 3JCS. The phosphate contacted by Arg172 belongs to the same aligned G, at label 259 in 5T2A and 168 in 3JCS. [Deposited polymer records](leido_split_rrna_stabilization-source-analysis/el8-5t2a-assignments.json) · [RCSB query](https://data.rcsb.org/graphql?query=%7Bprotein%3Apolymer_entity%28entry_id%3A%225T2A%22%2Centity_id%3A%2248%22%29%7Brcsb_id+rcsb_polymer_entity%7Bpdbx_description%7D+rcsb_polymer_entity_container_identifiers%7Basym_ids+auth_asym_ids%7D%7D+rnas%3Apolymer_entities%28entity_ids%3A%5B%225T2A_3%22%2C%223JCS_7%22%5D%29%7Brcsb_id+rcsb_polymer_entity%7Bpdbx_description%7D+rcsb_polymer_entity_container_identifiers%7Basym_ids+auth_asym_ids%7D+entity_poly%7Bpdbx_seq_one_letter_code_can%7D%7D%7D)

The 5T2A mmCIF numbering table (`_pdbx_poly_seq_scheme`) places an unmodeled U at label 248, PDB number 247 with insertion code A. The next nucleotide has label 249 and author number 248. This one-position difference persists through label G259, author G258. In 3JCS, label and author numbers both give G168. Shalev-Benami et al. place a 5.8S–α base interaction at m2A162 and U8. In their 3JCS numbering, that 5.8S adenine is six positions upstream of the G168 phosphate measured here. [Primary paper, Figure 4](https://pubmed.ncbi.nlm.nih.gov/27373148/) · [5T2A mmCIF](https://files.rcsb.org/download/5T2A.cif.gz) · [3JCS mmCIF](https://files.rcsb.org/download/3JCS.cif.gz)

To regenerate the distance table, run `python measure_el8_junction.py 3JCS.cif.gz 5T2A.cif.gz` from the source-analysis directory with the two deposited files. The script selects the four named atom pairs in model 1 and writes the distances, identifiers and coordinates as TSV. The two models can thus be compared at the same eL8 side chains, Arg172 and Arg270, near the RNA ends. [Measurement script](leido_split_rrna_stabilization-source-analysis/measure_el8_junction.py) · [Generated table](leido_split_rrna_stabilization-source-analysis/el8-junction-distances.tsv)
