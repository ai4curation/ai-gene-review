# MreD sequence and locus in KT2440

The original KT2440 chromosome AE015451.2 places PP_0935 (AAN66560.1, 163 residues) at 1077617–1078108. RefSeq NC_002947.4 places PP_RS04915 (WP_003255161.1, 162 residues) at 1077620–1078108. The 162 residues of the RefSeq protein exactly match residues 2–163 of Q88PB5 and AAN66560.1. Both CDSs are on the plus strand and use the same stop. Only the first methionine of MMAASRRNNG differs between the translations. Neither genomic model establishes initiation experimentally.

Both chromosome annotations place mreB, mreC and mreD consecutively on the plus strand. In the original record the tags are PP_0933, PP_0934 and PP_0935. The corresponding RefSeq tags are PP_RS04905, PP_RS04910 and PP_RS04915. This conserved neighborhood supports the identification of MreD. Transcription as a single unit was not measured here.

The global alignment of KT2440 Q88PB5 with the experimentally studied E. coli K-12 MreD P0ABH4 has 61 identical residues among 161 paired positions (164 alignment columns). The proteins have 163 and 162 residues, respectively. The alignment spans both proteins, and the KT2440 family-specific Pfam and PIRSF matches provide additional evidence for transfer at the level of membrane compartment and cell shape.

## Reproduction

Run `python compare_records.py ORIGINAL.embl REFSEQ.gbff.gz ../mreD-uniprot.txt P0ABH4.txt` from this directory using Biopython. Coordinates are 1-based and inclusive. The comparison uses a global BLOSUM62 alignment with gap open −10 and extension −0.5. Sources are the [original chromosome](https://www.ebi.ac.uk/ena/browser/view/AE015451.2), the [RefSeq chromosome](https://www.ncbi.nlm.nih.gov/nuccore/NC_002947.4) and [E. coli MreD](https://www.uniprot.org/uniprotkb/P0ABH4/entry) sequence version 1.

`RS-counts.csv` preserves the header and PP_0935 row of the [KT2440 ribosome-footprint count matrix](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv) accompanying PMID:40413180. Counts in three samples show translation of the locus. These aggregate measurements do not discriminate between the two start sites.

## Electronic source checks

PANTHER release 19.0 maps PTN002444749 to AN6 in PTHR37484, the PA4479/Q9HVU2 leaf descending directly from AN0. The KT2440 protein has a TreeGrafter assignment to that node in GOA. The release has no separate Q88PB5 leaf. Reproduce with `PantherRelease.locate_node("PTN002444749")`, `tree("PTHR37484").leaf("AN6")` and `locate_accession("Q88PB5")` in the repository's panther_release module. There is no IBA row on the target.

[UniRule UR000236416](https://rest.uniprot.org/unirule/UR000236416.json) names P0ABH4 as a reference and requires PIRSF018472, a length of 133–183 residues, Gammaproteobacteria and a nonfragment sequence. [InterPro IPR007227](https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR007227/) maps the family to regulation of cell shape and membrane. Its description identifies a hydrophobic family without resolving the membrane compartment. The [QuickGO ancestor query](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0005886/ancestors?relations=is_a%2Cpart_of) returns GO:0016020 for GO:0005886.
