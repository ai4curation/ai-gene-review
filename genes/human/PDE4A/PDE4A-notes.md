# PDE4A notes

## Literature synthesis

- PDE4A is a cAMP-specific type IV phosphodiesterase. Multiple human splice isoforms have been
  expressed biochemically and shown to hydrolyze cAMP with micromolar Km values, including h6.1
  [PMID:7888306], HSPDE4A10 [PMID:11306681], PDE4A11 [PMID:15738310], PDE4A8 [PMID:18095939]
  and RD1/PDE4A1 [PMID:9677330].
- The PDE4A annotations to `GO:0004115` are each retained separately because issue #7042 requires
  one review entry per GOA row. The rows differ by PMID and each PMID is evidence for the same
  conserved cAMP hydrolysis activity, rather than duplicate curation noise.
- The PANTHER IBA row to cGMP phosphodiesterase activity is over-propagated from a broad cyclic
  nucleotide phosphodiesterase node. PDE4A is repeatedly described as cAMP-specific, and PMID:7888306
  explicitly tested h6.1 against cAMP and cGMP and found cAMP, not cGMP, to serve as substrate.
- PDE4A localization is isoform-specific. UniProt curates cytosol, membrane, ruffle-membrane and
  perinuclear annotations for different isoforms, so these locations are context rather than the
  conserved molecular function.
