# Aldolase sequence discrepancy and assay attribution

ACT67434.1 and A0A3Q8IFX2 match in 297/300 initial columns without gaps, then in 23/78 columns (320/378 overall, 84.66%). The +1 frame matches LdCL residues 301–315 exactly and reaches an internal stop at its 70th tail codon. The change in conservation near codon 301 supports a local frame discrepancy in the deposited CDS. Both optimal global protein alignments give the same regional counts. [Protein alignments](alignment.txt) · [Frame comparison](frames.txt)

| Offset from the annotated frame after codon 300 | Initial exact match to reference tail | First stop (tail codon) | Identity across the reference tail, using only codons before the first stop |
| --- | ---: | ---: | ---: |
| 0 | 0 aa | 75 (terminal) | 23/78 |
| +1 | 15 aa | 70 (internal) | 46/74 |
| +2 | 0 aa | 7 (internal) | 1/71 |

The reference tail is residues 301–371 of LdCL. Neither alternate frame reproduces its complete sequence or terminal heptapeptide. In the +1 offset, comparing even the triplets after the internal stop gives 47/74 identities. Those triplets are useful for assessing the deposit but do not extend the predicted protein. The alignment identifies where the records diverge. Establishing the exact underlying nucleotide error would require independent sequence evidence. [Archived ENA record](GQ220750.1.embl) · [Methods](README.md)

The reported primer-defined termini match LdCL. Together with the near-identical N-terminal 300 residues and the deposited accession, this supports assigning the measured aldolase activity to the gene represented by A0A3Q8IFX2. The FBP Km of 2.06 mM describes recombinant rLdAld in that study. Figure S5B reports endogenous aldolase in presumed glycosomes and along the flagellum of the study’s promastigotes. Dd8 is the strain on the deposit. The authors describe their material as a clinical isolate and do not identify its strain. Their model numbered through residue 374 supplies no independent sequencing of the construct, and the enzyme assay did not test the archived tail separately. [Primary study](../../../../publications/PMID_24475071.md) · [ENA source fields](source-receipt.yaml)
