# PLSCR notes

## Evidence summary

PLSH_PLABA (A0A509AGE2; PBANKA_0506900) is the reviewed *Plasmodium berghei*
ANKA phospholipid scramblase, or PbPLS. UniProt classifies the 431 aa protein
in InterPro `IPR005552` and PANTHER family `PTHR23248:SF9`, predicts a single
C-terminal transmembrane helix, and transfers calcium-dependent
phosphatidylethanolamine scrambling from the *P. falciparum* ortholog Q8IJH8,
whose scramblase activity Cha et al. note was experimentally confirmed.

PMID:34799567 is full text in the repository cache and is the direct source for
the experimental PbPLS rows. Cha et al. used a hepatocyte-binding HP1 peptide
mimotope and anti-HP1 antibody to identify PbPLS from a ~50 kDa mature
salivary-gland sporozoite band, showed that recombinant PbPLS binds primary
mouse hepatocytes, showed that anti-PbPLS antibodies stain unpermeabilized
*P. berghei* sporozoites and inhibit sporozoite-primary hepatocyte interaction
by 78%, and identified host CPS1 as a PbPLS-binding surface-exposed hepatocyte
protein.

The paper supports PbPLS as a cell-surface parasite ligand for host CPS1 during
sporozoite-hepatocyte interaction. It does not directly assay the conserved
phospholipid scramblase activity in *P. berghei*, and the authors caution that
PLS may not use its enzyme activity for host-CPS1 interaction because the
enzyme-substrate pocket is predicted to sit within the parasite plasma membrane.

## PANTHER / PAINT

The UniProt record places A0A509AGE2 in PANTHER family `PTHR23248` and subfamily
`PTHR23248:SF9`. QuickGO has no IBA rows for PbPLS, and `just paint-losses PLABA
PLSCR` reported that A0A509AGE2 is not a leaf of the PTHR23248 tree. If PAINT
adds *P. berghei* to the reference-proteome export and places PbPLS in the
phospholipid scramblase tree, the existing `PTN001146928` node already associated
with the UniProt combined IEA rows would be the likely candidate for propagated
phospholipid scramblase activity, plasma-membrane phospholipid scrambling and
plasma-membrane localization.

## Research log

- 2026-12-09: `just deep-research-falcon PLABA PLSCR --fallback perplexity-lite`
  did not produce a provider research file because the Falcon and Perplexity Lite
  providers were unavailable in this checkout; the wrapper listed only
  `claude_code`.
