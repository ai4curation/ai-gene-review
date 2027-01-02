# The two catalytic domains in the LARGE family

Human LARGE1 has an N-terminal GT8 xylosyltransferase domain and a C-terminal GT49 glucuronosyltransferase domain. The two aspartates of its first DXD motif are Asp242 and Asp244. Those of its second are Asp563 and Asp565. The corresponding sites in human LARGE2 are Asp201/Asp203 and Asp521/Asp523.

## Comparison across PANTHER release 19

The 97-leaf alignment separates the vertebrate LARGE1/LARGE2 duplication (PTN000957235) from the Gnt12- and Gnt13-related groups. Counts below require an aligned Asp at both ends of each DXD motif. The middle residue can vary. Pfam calls were read independently from UniProt. The Pfam column counts proteins with both PF01501 (GT8) and PF13896 (GT49).

| Release-19 subfamily | Leaves | N-terminal DXD | C-terminal DXD | Both motifs | Both Pfam domains |
| --- | ---: | ---: | ---: | ---: | ---: |
| SF48, LARGE1 | 22 | 22 | 21 | 21 | 21 |
| SF23, LARGE2 | 23 | 23 | 22 | 22 | 21 |
| SF25, LARGE-like | 29 | 22 | 18 | 14 | 15 |
| SF50, Gnt12-related | 3 | 0 | 3 | 0 | 0 |
| SF52, Gnt13-related | 20 | 1 | 20 | 1 | 0 |

All 14 proteins on the PTN008337796 daughter of the eukaryotic root have a GT49 call and the aligned C-terminal DXD. None has a GT8 call. The single N-terminal DXD match on this daughter, Marchantia A0A2R6WER0, therefore provides little evidence of a complete xylose-transfer site. All 45 vertebrate LARGE1/LARGE2 sequences retain the N-terminal DXD. The C-terminal site is unaligned in gorilla LARGE1 A0A2I2Z685 and macaque LARGE2 F7H9D5. These two records leave the C-terminal function uncertain for those accessions. They provide insufficient evidence of a loss in either species.

Both Pfam domains occur in 15 of 29 SF25 members. Some invertebrate and choanoflagellate proteins could therefore retain both activities. The alignment identifies candidates for biochemical comparison. Even a retained GT49 fold with a DXD motif does not identify the sugar donor or establish that the acceptor is an O-mannosyl glycan.

## Sources and reproduction

Run `python interpro/panther/PTHR12270/compare_sites.py` against the PANTHER 19.0 database to regenerate `catalytic-sites.tsv`. Columns refer to the two motifs anchored on canonical human O95461 sequence version 1. A dash is an alignment gap. A dot in a position field means the residue could not be assigned an unambiguous native position.

`uniprot-domains.tsv` contains the UniProtKB search response for the 97 release accessions, using the fields `accession,gene_primary,length,xref_pfam,xref_interpro` and TSV format. Accession batches were joined under the original header. The tree and Pfam records serve different purposes. For example, a Pfam domain can still be recognized in a protein missing the particular columns used here.
