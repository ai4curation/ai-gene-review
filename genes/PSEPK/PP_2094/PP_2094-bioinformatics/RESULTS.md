# Identity of the KT2440 NasS used in the interaction study

The two NasS construct endpoints in Supplementary Table S2 of PMID:38000372 match exactly one annotated CDS on KT2440 chromosome NC_002947.4, PP_RS10870 (PP_2094). The matching 3′ ends span 20 and 16 bases at the forward and reverse boundaries, respectively. The encoded WP_010953094.1 translation is identical to UniProtKB Q88L41. The NasT gene PP_2093 lies immediately downstream on the same strand. These checks distinguish the two proteins used in the assay.

In the published supplementary figure S5D, the nitrate series shows less His-NasS recovered with GST-NasT at the high end of the series. The GST-NasT band persists. The c-di-GMP series shows neither trend. This comparison measures retention of NasS by NasT and does not establish a dissociation constant for nitrate binding to isolated NasS. Panels A–B measure NasS–NasT association in E. coli BTH101. [Nie et al., supplementary figure S5 and table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC10783516.1/gkad1117_supplemental_file.pdf)

The 404-residue KT2440 Q88L41 and 390-residue Paracoccus denitrificans PD1222 Pden_4454 (A1BAH4, adjacent to Pden_4455/NasT) share 129 identities over 358 paired positions in a 436-column global alignment. This comparison supports a homologous sensor. Quantitative ligand affinities and complex stoichiometry measured in Paracoccus cannot be read from this alignment.

## Reproduction

Run `python check_identity.py gkad1117_supplemental_file.pdf NC_002947.4.gbff.gz ../PP_2094-uniprot.txt A1BAH4.txt` with Biopython and PyMuPDF. Use the published supplement above, the [KT2440 RefSeq chromosome](https://www.ncbi.nlm.nih.gov/nuccore/NC_002947.4) and [UniProtKB A1BAH4](https://www.uniprot.org/uniprotkb/A1BAH4/entry). For each annotated CDS the script compares the suffixes of both published primers to its coding-strand boundaries and reports matches of at least 12 bases at both ends. The independent protein alignment uses BLOSUM62 with gap-open −10 and gap-extension −0.5.

The adjacent file RS-counts.csv contains the original header and PP_2094 row from the [published ribosome-profiling matrix](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) accompanying PMID:40413180. These counts establish native translation under the sampled conditions.
