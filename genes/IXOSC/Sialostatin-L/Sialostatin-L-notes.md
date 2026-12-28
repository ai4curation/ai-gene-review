# Sialostatin-L notes

## Deep research

`just deep-research IXOSC Sialostatin-L --provider perplexity` was attempted on
2026-12-07 but the configured local provider list only exposed the
`claude_code` provider. The VectorBase campaign is not launching sub-workers, so
this review used the fetched UniProt record, GOA rows, PANTHER family files and
locally cached primary papers instead of writing a synthetic provider file.

## Literature synthesis

- Sialostatin-L is the reviewed Swiss-Prot accession Q8MVB6, a 133 aa
  I. scapularis salivary cystatin precursor with a predicted 1-19 signal
  peptide, a 20-133 mature chain, and a 30-118 cystatin domain.
- Kotsyfakis et al. 2006 first identified the secreted tick saliva cystatin and
  showed it inhibits a restricted set of host papain-family cysteine proteases,
  naming it for cathepsin L inhibition.
- Kotsyfakis et al. 2007 found that the two I. scapularis salivary cystatins
  differ in target-enzyme preference and used combined RNAi to show a joint role
  for the cystatin pair in tick-feeding success; that joint knockdown is
  evidence for the salivary cystatin module but not enough to assign a
  single-gene blood-feeding process term to Sialostatin-L alone.
- Sa-Nunes et al. 2009 connected Sialostatin-L cathepsin S inhibition to host
  dendritic-cell immune suppression: exogenous Sialostatin-L reduced
  LPS-induced costimulatory-molecule expression, produced a cathepsin
  S-dependent invariant-chain processing defect, and blocked antigen-specific
  CD4-positive T-cell proliferation.
- Kotsyfakis et al. 2010 solved crystal structures for Sialostatin-L and L2 and
  refined the target profile: Sialostatin-L inhibits papain, cathepsin L and
  cathepsin S, whereas Sialostatin-L2 is a weaker cathepsin S inhibitor. The
  Borrelia coinjection phenotype was specific to Sialostatin-L2, so
  Sialostatin-L should not get a pathogen-binding or Borrelia-transmission
  process row.
- Lieskovska et al. 2015 showed narrower Borrelia/TLR dendritic-cell effects for
  Sialostatin-L than for L2, including Sialostatin-L inhibition of
  TLR7-induced IFN-beta in plasmacytoid dendritic cells. A separate 2015
  IFN/JAK-STAT paper cited by UniProt on Q8MVB6 has a cached title and abstract
  that describe Sialostatin-L2 rather than Sialostatin-L, so this review treats
  its Q8MVB6 support as unverified and did not add the JAK/STAT-specific
  `GO:0039514`.
- Klein et al. 2015 showed that Sialostatin-L also suppresses mast-cell IL-9
  production through an IL-1/IRF4 transcriptional route, supporting the
  host-innate immune suppression row alongside the dendritic-cell evidence.
- Wu et al. 2024 treated mannan-induced psoriasis-like inflammation in mice
  with recombinant Sialostatin-L and three other tick cystatins; this supports
  continued pharmacologic immunomodulatory activity in vivo but not an
  additional natural tick-feeding process term for Sialostatin-L alone.

## Annotation decisions

- Accepted `GO:0004869` because Sialostatin-L is a direct cysteine cathepsin
  inhibitor, with strongest support from the 2010 biochemical/structural paper.
- Accepted `GO:0005576` because the mature protein has a signal peptide and is
  verified in tick saliva.
- Marked TreeGrafter `GO:0005737` and `GO:0031982` as over-annotated. PTHR46186
  is the correct type-2 cystatin family and the inhibitor function holds, but
  the root cytoplasm/vesicle IBDs from `PTN005285938` are a poor fit for a
  secreted salivary protein. The host dendritic-cell paper implies that
  Sialostatin-L reaches cathepsin S after exogenous uptake, but it does not
  directly localize the tick protein to a specific host vesicle lumen.
- Added the broad interspecies immune-suppression processes `GO:0052170` and
  `GO:0039504`, plus `GO:0039722` for the 2015 Sialostatin-L/TLR7 evidence.
  Current OLS4 ancestor checks do not place `GO:0039722` under `GO:0052170` or
  `GO:0052170` under `GO:0039722`, so the TLR row is not an
  ancestor/descendant duplicate of the broad innate row; the broad row remains
  justified by non-TLR mast-cell IL-9/IRF4 evidence. GO has an MHC
  class I-specific interspecies antigen-presentation suppression term and the
  host-side class II negative-regulation term `GO:0002581`, but no
  symbiont-mediated MHC class II counterpart, so the review records a proposed
  new term instead of forcing the adaptive row into an inexact existing term.
