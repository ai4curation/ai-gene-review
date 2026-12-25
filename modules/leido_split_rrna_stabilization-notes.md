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

## Protein identities

The deposited 222-residue uL13 polymer (author chain M) matches UniParc UPI00097159CE at every position. The archive cross-reference below identifies 5T2A chain M directly. The current *L. donovani* UniProtKB candidate A0A3Q8IN17 matches 220 of 222 residues. At deposited positions 195 and 199 the chain has Asp and Ser, respectively, and the candidate has Glu and Ala. The participant identifier therefore denotes the exact deposited polymer. [5T2A entity 13](https://data.rcsb.org/rest/v1/core/polymer_entity/5T2A/13) · [UniParc sequence and cross-reference](https://rest.uniprot.org/uniparc/UPI00097159CE) · [Candidate sequence](https://www.uniprot.org/uniprotkb/A0A3Q8IN17/entry)

```json
{"database":"PDB","id":"5t2a","versionI":1,"active":true,"created":"2017-01-20","lastUpdated":"2026-08-21","organism":{"scientificName":"Leishmania donovani","taxonId":5661},"chain":"M"}
```

The eL33 polymer is author chain j (label chain JA). Its 144 residues match UniProtKB A0A3Q8II82. The original mmCIF alignment names E9BR22, now a secondary accession of A0A3Q8II82. The current SIFTS cross-reference from RCSB appears below. These full-length comparisons use deposited sequences. For M and j the first modeled positions are 2 and 13, respectively. [5T2A entity 36](https://data.rcsb.org/rest/v1/core/polymer_entity/5T2A/36) · [UniProtKB accession history and sequence](https://rest.uniprot.org/uniprotkb/A0A3Q8II82.json)

```json
{"database_accession":"A0A3Q8II82","database_name":"UniProt","entity_sequence_coverage":1.0,"provenance_source":"SIFTS","reference_sequence_coverage":1.0}
```

The structure supports contact between eL33 and the srRNA3 backbone. The stabilizing effect at its 3′ end is the authors’ interpretation. “A previously unmodeled trypanosome-specific extension of eL33 interacts with the backbone of srRNA3 at the base of the KSD (Fig. 5c,g, Supplementary Fig. 4e). We propose that this extension may also help secure the 3′ end of srRNA3.” [PMID:27752045, Results and Figure 5g](https://pmc.ncbi.nlm.nih.gov/articles/PMC5071889/)
