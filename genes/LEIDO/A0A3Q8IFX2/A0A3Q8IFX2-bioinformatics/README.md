# ACT67434.1 and the LdCL aldolase

Both protein FASTAs retain their downloaded headers and sequences. The NCBI copy omits a trailing blank line. From this directory, use Python with Biopython 1.85 and run `just compare` to reproduce `alignment.txt` offline. The report lists all optimal global BLOSUM62 alignments. Internal and terminal gaps have the same opening (−10) and extension (−0.5) penalties. Percent identity uses the full number of aligned columns, including gaps.

| FASTA | Source | SHA-256 of downloaded file |
| --- | --- | --- |
| ACT67434.1.fasta | [NCBI Protein FASTA](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&id=ACT67434.1&rettype=fasta&retmode=text) | 817cb18d94ba6748721cbefda686af4ba9435d0943d5922457b959683335a4cb |
| A0A3Q8IFX2.fasta | [UniProtKB FASTA](https://rest.uniprot.org/uniprotkb/A0A3Q8IFX2.fasta) | 188eb2d79e35466ec57e90874edba293d27c86e0487f474aa7757c1c0201bd58 |

The [archived ENA flat file](GQ220750.1.embl) contains the deposited CDS nucleotides, feature coordinates, annotated protein translation and source strain. Its SHA-256 is recorded with the [transcribed fields](source-receipt.yaml). Run `just verify-sources` offline to translate the CDS, compare it to the NCBI protein and check the UniProt FASTA against the gene’s tracked flat file. To check another download, pass its path to the same recipe. [ENA GQ220750.1](https://www.ebi.ac.uk/ena/browser/api/embl/GQ220750.1)

Run `just frames` to reproduce [frames.txt](frames.txt). The split after codon 300 is the boundary proposed in review. The script verifies that the protein alignment is gap-free through the split, translates complete triplets at all three offsets, and compares each tail with reference residues 301–371 using the scoring scheme above. It reports internal stops, exact prefix length, terminal heptapeptide agreement and identity counts under all optimal alignments. It reports separate counts for the complete triplet series and for the peptide ending at the first stop.
