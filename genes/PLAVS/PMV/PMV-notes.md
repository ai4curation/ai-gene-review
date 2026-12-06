# PMV notes

## Summary

PMV/PVX_116695 encodes *Plasmodium vivax* plasmepsin V, an ER membrane
peptidase A1 aspartic protease with a lumenal catalytic domain and a predicted
C-terminal transmembrane helix. Sleebs et al. expressed HA-tagged PvPMV in
*P. falciparum* and showed that the protein colocalized with the ER marker ERC,
that immunopurified PvPMV cleaved a KAHRP PEXEL peptide after the conserved
leucine, that R/K and L/I PEXEL substitutions were poorly cleaved, and that
catalytic Asp-to-Ala mutant PvPMV did not cleave the KAHRP peptide.

Deep research using Falcon with a Perplexity-lite fallback failed because
neither provider is configured in this runtime, so this review relies on the
cached Swiss-Prot record and the cached full text of PMID:24983235.

## Annotation review

- `GO:0004190` aspartic-type endopeptidase activity: accept the InterPro2GO row.
  PvPMV has the A1 active-site motifs and directly cleaves PEXEL peptides.
- `GO:0006508` proteolysis: accept the InterPro2GO row. The specific
  PEXEL-processing reaction is central to PMV, but no direct *P. vivax* row or
  current GO term captures a narrower established process.
- `GO:0005789` endoplasmic reticulum membrane: accept both the direct and
  UniProtKB-SubCell rows. PvPMVHA colocalized with the ER marker ERC in
  *P. falciparum*, and the UniProt topology places the catalytic domain outside
  a C-terminal transmembrane helix.
- `GO:0005737` cytoplasm and `GO:0012505` endomembrane system: both ARBA rows
  are true only at a generic level and should be treated as too general beside
  the ER membrane location.

## PANTHER and PAINT follow-up

PMV is classified in PANTHER `PTHR13683` / `PTHR13683:SF375`, the broad
aspartyl protease family. Its current *P. vivax* GOA has no IBA rows because
`PLAVS` is absent from the GO/PANTHER terminal export set documented in
`projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md`; this is not evidence
against propagation from a PMV-appropriate PANTHER node. The candidate PAINT
follow-up is to check whether `PTHR13683` contains a Plasmodium plasmepsin V
branch on which GO can place aspartic-type endopeptidase activity and
proteolysis once terminal `PLAVS` export is repaired.
