# P14699 manual literature synthesis

`just deep-research-falcon LEIMA P14699 --fallback perplexity-lite` could not
produce a provider research file in this workspace because the configured
remote research providers were unavailable. I therefore built the P14699 review
from the cached UniProt-cited primary paper and the local UniProt record.

## Key evidence

- PMID:3502718 cloned *L. major* genomic expression-library clones with
  antibodies raised against *L. major* membranes. Clone 20 encoded a
  14-amino-acid tandem repeat peptide, hybridized to two large RNA species, and
  produced a fusion protein whose antibodies recognized a series of proteins of
  about 250 kDa.
- The UniProtKB P14699 entry records clone 20 as a fragment with four
  14-amino-acid repeats and maps it to TriTrypDB locus `LmjF.16.1460`, but it
  lists no experimentally supported function, no resolved subcellular location,
  and no InterPro or PANTHER family.

## Annotation conclusions

P14699 currently has no QuickGO GOA rows. The clone-20 paper supports its
identity as a repeat-containing L. major membrane-antiserum hit but not a
specific molecular function, cellular component or biological process. The
membrane-antiserum screen is not by itself a direct localization assay for the
P14699 product, and the UniProtKB record has no transmembrane, signal-peptide,
or family features that would justify a new membrane or surface annotation.

No PAINT request is made because the UniProt record carries no PANTHER family.
The open classification question is whether the historical clone-20 fragment
corresponds to a full-length repeat-antigen family that InterPro or PANTHER
should model.
