# ANOGA CRZ notes

## Manual literature search

The standard deep-research step was attempted with `just deep-research-falcon
ANOGA CRZ --fallback perplexity-lite`, but this checkout's installed
`deep-research-client` exposed only the `claude_code` provider, so automated
Falcon/Perplexity research was unavailable for this review.

Manual searches for `Anopheles corazonin` and `Anopheles gambiae corazonin`
identified two direct primary references:

- PMID:16616003 cloned four related *A. gambiae* GPCRs and de-orphanized one as
  a corazonin receptor with an EC50 of 4 nM for *A. gambiae* corazonin.
- PMID:22404523 described the *A. gambiae* CRZ gene and transcript structure,
  reported that it encodes the common [Arg7]-corazonin peptide, examined CRZ
  and CRZR developmental transcription, and directly tested peptide injection
  plus CRZ/CRZR RNAi without finding a significant role in mosquito heart
  physiology.

PMID:2753132 is the cockroach source paper for the original cardioactive
corazonin peptide. Its heart-beat assay supports the UniProtKB:P11496 source
annotation, but Hillyer et al. 2012 show that the positive regulation of heart
contraction annotation should not be transferred to *A. gambiae* CRZ.

The A0NDK8 UniProt entry has InterPro IPR020190 and Pfam PF17308 procorazonin
cross-references, but no PANTHER family. No ANOGA-specific IBA row or PAINT gap
is visible for this gene.
