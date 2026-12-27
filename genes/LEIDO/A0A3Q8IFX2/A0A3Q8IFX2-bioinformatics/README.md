# ACT67434.1 and the LdCL aldolase

Both protein FASTAs retain their downloaded headers and sequences. The NCBI copy omits a trailing blank line. From this directory, use Python with Biopython 1.85 and run `just compare` to reproduce `alignment.txt` offline. The report lists all optimal global BLOSUM62 alignments. Internal and terminal gaps have the same opening (−10) and extension (−0.5) penalties. Percent identity uses the full number of aligned columns, including gaps.

| FASTA | Source | SHA-256 of downloaded file |
| --- | --- | --- |
| ACT67434.1.fasta | [NCBI Protein FASTA](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&id=ACT67434.1&rettype=fasta&retmode=text) | 817cb18d94ba6748721cbefda686af4ba9435d0943d5922457b959683335a4cb |
| A0A3Q8IFX2.fasta | [UniProtKB FASTA](https://rest.uniprot.org/uniprotkb/A0A3Q8IFX2.fasta) | 188eb2d79e35466ec57e90874edba293d27c86e0487f474aa7757c1c0201bd58 |

For an independent input check, download the [GQ220750.1 EMBL flat file](https://www.ebi.ac.uk/ena/browser/api/embl/GQ220750.1) and run `just verify-sources /path/to/GQ220750.1.embl`. This translates the deposited CDS, checks its annotated translation against the NCBI FASTA and compares the UniProt FASTA to the gene folder’s tracked flat file. The ENA fields used for the strain assignment and the hash of the source file are in [source-receipt.yaml](source-receipt.yaml).
