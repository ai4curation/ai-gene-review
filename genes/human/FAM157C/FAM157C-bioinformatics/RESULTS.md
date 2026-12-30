# Evidence for the FAM157C RNA and putative protein

The two qRT-PCR primers in Table 2 of PMID:36607351 match RefSeq NR_126161.1 in the expected orientation, spanning bases 136–335 (200 nt). This identifies a compatible RNA sequence. It neither assigns the cellular effect to this single isoform nor establishes the specificity of the separate shRNA. [Human knockdown study](https://pubmed.ncbi.nlm.nih.gov/36607351/) · [RefSeq transcript](https://www.ncbi.nlm.nih.gov/nuccore/NR_126161.1)

All 15 MassIVE spectrum matches assigned to P0CG43 reduce to 11 distinct peptide sequences. Each has an exact match in putative FAM157B (P0CG42), THAP11 (Q96EK4), or both. The non-polyglutamine sequences PERAQPPPPQ, SVCAEPWRHQRAR, HQRARDPAPTNFPLK and ARDPAPTNFPLKCQKQR all match FAM157B. These spectra cannot identify which locus produced the peptide. [MassIVE protein explorer](https://massive.ucsd.edu/ProteoSAFe/protein_explorer.jsp?protein_name=P0CG43) · [FAM157B](https://www.uniprot.org/uniprotkb/P0CG42/entry) · [THAP11](https://www.uniprot.org/uniprotkb/Q96EK4/entry)

Run `python map_evidence.py` here using Biopython 1.85 and compare with [mapping.txt](mapping.txt). The inputs include the versioned RefSeq transcript, two UniProt sequences (versions in the FASTA headers) and the spectrum matches with source file, scan, charge and search task. The program strips mass modifications and searches each sequence by exact amino acid identity. The MassIVE-KB query on 2026-12-30 was:

```sh
curl -Gs https://massive.ucsd.edu/ProteoSAFe/ProteinCoverageServlet \
  --data-urlencode 'query_type=provenance' \
  --data-urlencode 'query={"protein_name":"P0CG43","libraries":"1,2,3,4,5,6,7","overlaps":false}' \
  --data-urlencode 'pageSize=300' --data-urlencode 'offset=0'
```
