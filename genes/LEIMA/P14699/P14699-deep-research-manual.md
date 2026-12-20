# P14699 manual literature synthesis

`just deep-research-falcon LEIMA P14699 --fallback perplexity-lite` could not
produce a provider research file in this workspace because the configured
remote research providers were unavailable. I therefore built the P14699 review
from the cached UniProt-cited primary paper, a manual check of its open PMC full
text, and the local UniProt record.

## Key evidence

- PMID:3502718 cloned *L. major* genomic expression-library clones with
  antibodies raised against *L. major* membranes. Clone 20 encoded a
  14-amino-acid tandem repeat peptide, hybridized to two large RNA species, and
  produced a fusion protein whose antibodies recognized a series of proteins of
  about 250 kDa.
- The UniProtKB P14699 entry records clone 20 as a fragment with four
  14-amino-acid repeats and maps it to TriTrypDB locus `LmjF.16.1460`, but it
  lists no experimentally supported function, no resolved subcellular location,
  and no InterPro or PANTHER family. Its eggNOG `KOG0241` cross-reference is a
  kinesin-like orthologous group. The 214-aa P14699 sequence covers too little
  of the approximately 250 kDa clone-20 antigens to test whether the full-length
  locus is a kinesin-like protein whose stalk carries the repeats, and the
  assignment does not by itself resolve a curatable clone-20 repeat-antigen
  family.
- The Wallis and McMaster full text confirms that the anti-clone-20 fusion
  protein antibodies recognized total denatured *L. major* proteins but did not
  significantly surface-label promastigotes, so the paper itself left the
  clone-20 proteins' native location unresolved. This PMC2188794 passage is
  quoted in the P14699 review as PMID:3502718 `supporting_text_fulltext`.

## Annotation conclusions

P14699 currently has no QuickGO GOA rows. The clone-20 paper supports its
identity as a repeat-containing L. major membrane-antiserum hit but not a
specific molecular function, cellular component or biological process. The
membrane-antiserum screen is not by itself a direct localization assay for the
P14699 product, and the UniProtKB record has no transmembrane, signal-peptide,
or family features that would justify a new membrane or surface annotation.

No PAINT request is made because the UniProt record carries no PANTHER family.
The KOG0241 kinesin-like assignment is an unconfirmed lead for the full-length
LmjF.16.1460 product, not a basis for a motor-activity annotation on this
fragment or a candidate PAINT request without a PANTHER model. The open
classification question is whether LmjF.16.1460 is a kinesin-like protein whose
stalk carries the clone-20 repeats or instead corresponds to a full-length
repeat-antigen family that InterPro or PANTHER should model separately.
