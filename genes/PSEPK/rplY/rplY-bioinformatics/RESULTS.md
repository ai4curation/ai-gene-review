# Pseudomonas bL25 and the 5S rRNA interface

KT2440 Q88PX7 and PAO1 Q9HVC4 share 140 identities across 197 aligned positions (lengths 197 and 204).

In 7UNU the closest modeled heavy atoms of PAO1 bL25 and 5S Ribosomal RNA (chain Z) are 2.7 Å apart. Of 26 bL25 positions within 5 Å, 22 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 bL25 and 23S Ribosomal RNA (chain Y) are 3.0 Å apart. Of 10 bL25 positions within 5 Å, 6 are identical in KT2440.

Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy using the [deposited PAO1 coordinates](https://files.rcsb.org/download/7UNU.cif.gz). The script uses the mmCIF label chain UA (author chain X), verifies the entity and accession, and aligns the deposited polymer sequence to the reviewed KT2440 sequence. Distances use modeled heavy atoms. A contact in the intact particle establishes proximity. Independent binding of isolated 5S RNA is supported by the TL5 complex below.

“The crystal structure of Thermus thermophilus ribosomal protein TL5 in complex with a fragment of Escherichia coli 5S rRNA has been determined at 2.3 A resolution.” [PMID:11418764](https://pubmed.ncbi.nlm.nih.gov/11418764/)

## Mapping records

[InterPro2GO](../../../../rules/arba/_interpro2go.txt) mappings contributing to the imported rows

```text
InterPro:IPR001021 Ribosomal protein bL25, long-form > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR001021 Ribosomal protein bL25, long-form > GO:5S rRNA binding ; GO:0008097
InterPro:IPR001021 Ribosomal protein bL25, long-form > GO:translation ; GO:0006412
InterPro:IPR001021 Ribosomal protein bL25, long-form > GO:ribosome ; GO:0005840
InterPro:IPR011035 Large ribosomal subunit protein bL25/Gln-tRNA synthetase, anti-codon-binding domain superfamily > GO:translation ; GO:0006412
InterPro:IPR020055 Ribosomal protein bL25, short-form > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR020055 Ribosomal protein bL25, short-form > GO:5S rRNA binding ; GO:0008097
InterPro:IPR020055 Ribosomal protein bL25, short-form > GO:translation ; GO:0006412
InterPro:IPR020055 Ribosomal protein bL25, short-form > GO:ribosome ; GO:0005840
InterPro:IPR020930 Large ribosomal subunit protein uL5, bacterial-type > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR020930 Large ribosomal subunit protein uL5, bacterial-type > GO:translation ; GO:0006412
InterPro:IPR020930 Large ribosomal subunit protein uL5, bacterial-type > GO:ribosome ; GO:0005840
InterPro:IPR029751 Large ribosomal subunit protein bL25, L25 domain > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR029751 Large ribosomal subunit protein bL25, L25 domain > GO:translation ; GO:0006412
InterPro:IPR029751 Large ribosomal subunit protein bL25, L25 domain > GO:ribosome ; GO:0005840
```

IPR020930 is named for uL5. The [InterPro entry for Q88PX7](https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR020930/protein/uniprot/Q88PX7/) lists a match at residues 3–185 and includes PTHR33284 among its member signatures. The full-length two-domain protein and its PAO1 ortholog identify bL25. The uL5-specific assignment warrants checking independently of the correct GO terms.

[UniRule UR000167104](https://rest.uniprot.org/unirule/UR000167104) requires bacterial MF_01334 and excludes fragments. GO cross-references

```json
{"database":"GO","id":"GO:0003723","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```

[PAINT 19.0](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/) graft export and IBD.gaf entries on the path PTN002116473 → PTN002116523 → PTN002116548 → PTN002116551 → PTN002432619

```text
PTHR33284:AN229	PTHR33284:SF1  GO:0006412;GO:0008097;GO:0022625;  PC00202;	PTN002432619
PANTHER	PTN002116473	PTN002116473		GO:0008097	GO_REF:0000033	IBD	UniProtKB:P68919	F			protein	taxon:	20170228	GO_Central		
PANTHER	PTN002116473	PTN002116473		GO:0022625	GO_REF:0000033	IBD	UniProtKB:P68919	C			protein	taxon:	20170228	GO_Central		
PANTHER	PTN002116473	PTN002116473		GO:0006412	GO_REF:0000033	IBD	UniProtKB:P68919	P			protein	taxon:	20170228	GO_Central
```
