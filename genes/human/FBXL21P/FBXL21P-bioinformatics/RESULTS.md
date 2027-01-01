# Human FBXL21P transcript and peptide mapping

The GenBank FBXL21P cDNA has TAT at codon 56 (AF129533.1 bases 187–189). The aligned bases in the human RefSeq noncoding transcript are TAA (NR_152421.1 bases 570–572). The two sequence records represent different alleles at this site. Neither gives the frequency of a full coding haplotype. [GenBank AF129533.1](https://www.ncbi.nlm.nih.gov/nuccore/AF129533.1) · [RefSeq NR_152421.1](https://www.ncbi.nlm.nih.gov/nuccore/NR_152421.1)

MassIVE-KB lists two overlapping peptides downstream of codon 56 in the displayed human FBXL21P sequence. Both peptides also match human FBXL3 exactly. Either paralog could account for both spectra.

| Peptide | Scan | Spectrum match ID | FBXL21P (Q9UKT6) | FBXL3 (Q9UKT7) |
| --- | ---: | ---: | ---: | ---: |
| DTPVDDPSLK | 5807 | 845928886 | 187–196 | 181–190 |
| TPVDDPSLK | 5071 | 845931108 | 188–196 | 182–190 |

Both matches have charge 2+ and come from the BioPlex affinity-purification run `b9762_CRY1.mzXML` in MSV000080679, reanalyzed in RMSV000000354. The two scans sample the same stretch of sequence in the same run. The separate FBXL21P-bait experiments in the gene review address a different question. [Source dataset](https://massive.ucsd.edu/ProteoSAFe/dataset.jsp?accession=MSV000080679) · [MS-GF+ search](https://massive.ucsd.edu/ProteoSAFe/status.jsp?task=292ff46ab98e46d6a0458c77bd631f57)

## Reproduce the coordinates

Run `just map` here with the repository's Python environment (Biopython 1.85). Compare standard output with [mapping.tsv](mapping.tsv). The versioned FASTA inputs contain the sequences of the two NCBI records cited above. The partial CDS in AF129533.1 begins at base 22. The script uses local nucleotide alignment with scores +2 for a match, −3 for a mismatch, −8 for opening a gap and −1 for extending it. It reports the first optimal alignment and searches each repository Swiss-Prot sequence for exact peptide matches. All positions are one-based and inclusive.

[massive-psms.tsv](massive-psms.tsv) retains the two spectrum matches returned for Q9UKT6 by the MassIVE-KB provenance service on 2026-12-30. The query covers library IDs 1 through 7. Both hits were in the combined library. To repeat the source query:

```sh
curl -Gs 'https://massive.ucsd.edu/ProteoSAFe/ProteinCoverageServlet' \
  --data-urlencode 'query_type=provenance' \
  --data-urlencode 'query={"protein_name":"Q9UKT6","libraries":"1,2,3,4,5,6,7","overlaps":false}' \
  --data-urlencode 'pageSize=250' --data-urlencode 'offset=0'
```
