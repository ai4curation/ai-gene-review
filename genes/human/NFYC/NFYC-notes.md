# NFYC review notes

## Scope

NFYC is the gamma subunit of the heterotrimeric NF-Y/CCAAT-binding factor
complex. NFYC first dimerizes with NF-YB through an H2A/H2B-like histone fold;
the dimer is imported into the nucleus, recruits NF-YA, and the full complex
binds CCAAT elements in RNA polymerase II promoters.

The direct function reviewed here is the NF-Y CCAAT-box transcription-factor
activity. Downstream target-gene effects, including the HSP70 enhancer paper
cited on the `GO:0006457` protein-folding row, are treated as transcriptional
regulation rather than as direct participation in the process performed by the
target gene.

## Reactome nucleoplasm rows

Reactome carries fourteen TAS rows to `GO:0005654` nucleoplasm for individual
SREBP promoter-binding events. The cached Reactome summaries support that NF-Y
binds or contributes to activation at those human promoters, but they do not
expose the compartment field or the exact nucleoplasm text. Because the GOA
`DR GO;` line in the UniProt flat file is circular, those exact nucleoplasm rows
are left `UNDECIDED` while the broader nucleus rows are accepted.

## PANTHER

PANTHER places the conserved NF-YC DNA-binding transcription-factor rows on
`PTN000028719` and the CCAAT-binding factor complex row on `PTN000741666`.
Those placements are sound for human NFYC: Q13952 is itself a PAINT seed for
the MF rows and the complex row, and the PANTHER slice separates NFYC from the
NC2-alpha and CHRAC/POLE4 branches of the broader histone-fold family.
