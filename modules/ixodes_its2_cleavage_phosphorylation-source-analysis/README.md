# Identifying the tick Las1 and NOL9 candidates

From the repository root, use the project Python environment with Biopython and the PANTHER 19.0 release database installed.

~~~sh
uv run python modules/ixodes_its2_cleavage_phosphorylation-source-analysis/compare.py
~~~

The script queries UniProtKB release 2026_04 for all *Ixodes scapularis* entries in PTHR15002 and PTHR12755, plus the named reference proteins. The participant table retains UniProt gene and protein names, GeneID and versioned RefSeq cross-references, lengths, sequence versions, and domain and family assignments. A dash in the last column means that an exact accession lookup in that family's release tree found no leaf. The reference leaf identifiers in the comparison table come from the PANTHER tree itself. Exact reproduction requires the pinned UniProtKB release. To update to a later release, change the pin and recheck the sequence versions, mappings and results.

Each row compares complete UniProt sequences by global alignment with BLOSUM62 and affine gap scores of −10 to open and −0.5 to extend. Paired residues count alignment columns containing a residue in both sequences. Both LOC8039352 products carry the NOL9, C-terminal domain signature (IPR057570) and fall in the NOL9 subfamily PTHR12755:SF3. Tick cbc lacks IPR057570 and falls in the CLP1 subfamily PTHR12755:SF6. Both Las1 products carry IPR007174 (Las1). [InterPro NOL9 domain](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR057570/) · [InterPro Las1 family](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR007174/)

Both LOC8039352 products align more extensively to human NOL9 than to human CLP1. The separate tick cbc protein aligns to human CLP1 along its full length. Together these observations distinguish the kinase candidates within PTHR12755. The results identify candidate loci while leaving their native substrates and active isoforms open.

The script maps the yeast windows to human coordinates by full-length global alignment, then aligns each tick product separately to each reference. Coordinates are one-based. Yeast Las1 residues 129–134 are `RHWGTH`, human LAS1L residues 155–160 are `RHELTH`, and both tick windows are `RNTSAH`. The R-x4-H spacing agrees across all four sequences. The yeast structures place Arg129, His130 and His134 in the catalytic pocket. Both tick products retain the aligned Arg129 and His134. Yeast His130 and human His156 align to Asn156 in A0ACM8F8P2 and Asn128 in A0ACM8F9I8. The effect on cleavage of tick ITS2 is unknown. [Yeast Las1–Grc3 structures, Fig. 5](https://pubmed.ncbi.nlm.nih.gov/38180340/)

Both tick NOL9 products retain the residues aligned to yeast Grc3 Lys252 and Ser253 and human NOL9 Lys312 and Ser313. The human window at 306–313 is `GSQDVGKS`. Gln at the position of yeast Lys248 is shared by human and tick.

The Europe PMC search on 2027-01-01 returned 29 records with HSP70 as a positive control for the tick species filter. One hit was PMID:39139404 (*iScience*, 2024, DOI 10.1016/j.isci.2024.110468). The study examined the tick HSP70 promoter in ISE6 cells. The query with the six Las1 and NOL9 names returned zero. [Control search](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%22Ixodes%20scapularis%22%20AND%20%28HSP70%29&format=json&pageSize=100) · [PubMed record](https://pubmed.ncbi.nlm.nih.gov/39139404/) · [Las1 and NOL9 search](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%22Ixodes%20scapularis%22%20AND%20%28LAS1%20OR%20LAS1L%20OR%20GRC3%20OR%20NOL9%20OR%20LOC8039750%20OR%20LOC8039352%29&format=json)
