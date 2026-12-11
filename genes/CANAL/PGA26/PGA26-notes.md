# PGA26 manual curation notes

## Fetch and source status

`just fetch-gene CANAL PGA26` created a seven-row review stub: one ND
molecular-function row, one UniProtKB-SubCell plasma-membrane row, and five CGD
IMP biological-process rows from Laforet et al. 2011.

The fetched Q5AA09 UniProtKB record has no PANTHER cross-reference, so there are
no PAINT IBA rows for PGA26. UniProt classifies Pga26 as a 131-residue
precursor with a predicted signal peptide at residues 1-18, a predicted
GPI-anchor amidated glycine at residue 110, `InterPro; IPR063437; PGA`, and
`Pfam; PF29361; PGA`.

## Literature search

On 2026-12-08, a PubMed title/abstract search for `(PGA26 OR Pga26 OR Q5AA09 OR
CaO19.10012 OR CaO19.2475 OR C1_05760C_A) AND Candida albicans` returned the
2011 Laforet PGA26 mutant paper and a 2019 Mms21 paper that named PGA26 only as
a transcriptionally induced hyphal gene.

## Laforet et al. 2011

The cached PMID:21439008 record is abstract-only. The abstract directly states
that PGA26 deletion causes hypersensitivity to Calcofluor white, Congo red and
zymolyase; increased sensitivity to fluconazole, posaconazole and amphotericin
B; altered heat, osmotic and oxidative stress sensitivities; a threefold
increase in beta-1,6-glucan; a slightly widened outer mannoprotein layer;
hyperfilamentation; increased biofilm formation; and reduced virulence in a
mouse model of disseminated candidiasis.

The abstract supports the signed negative-regulation interpretation for
filamentous growth and biofilm formation because the deletion mutant has more of
both outputs. It also supports a cell-wall-integrity role while stating that
Pga26 does not seem to be directly involved in wall-component synthesis. The
cached abstract does not state which experiment CGD used for
GO:0009267 cellular response to starvation, so this review leaves that row
undecided pending a full-text check.
