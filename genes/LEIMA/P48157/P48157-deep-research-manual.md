# P48157 manual literature synthesis

`just deep-research-falcon LEIMA P48157 --fallback perplexity-lite` could not
produce a provider research file in this workspace because the configured
remote research providers were unavailable. I therefore built the P48157 review
from the local UniProt record, the cached Leishmania 80S ribosome papers, and
the newly cached PMID:38722744 abstract.

## Key evidence

- P48157 is a reviewed L. major protein named large ribosomal subunit protein
  uL5 and 60S ribosomal protein L11. UniProt places it in InterPro uL5
  signatures and PTHR11994, the PANTHER 60S ribosomal protein L11-related
  family.
- UniProt maps full-length P48157 to multiple cryo-EM structures of L. major
  80S ribosomes, including chain D in the 8OVJ parental-strain ribosome from
  Rajan et al. 2024 and chain LD in the 9FXO structure.
- Zhang et al. 2016 solved a 2.9 A L. donovani 80S ribosome and modeled uL5
  among 41 large-subunit proteins. Shalev-Benami et al. 2017 solved a fully
  active cytosolic Leishmania ribosome, confirming that these structures are
  cytosolic rather than mitochondrial.
- Love et al. 1995 cloned and characterized a Leishmania ribosomal L11 gene.
  UniProt cites this PMID for NIH S genomic DNA sequence, but the local cache
  has no abstract or full text that would show a functional, expression or
  localization assay.

## Annotation conclusions

- The structural constituent of ribosome and cytosolic large ribosomal subunit
  IBA rows match the curated uL5 family and the P48157 structural mappings and
  are accepted.
- RNA binding is correct but should be refined to rRNA binding for this
  ribosomal subunit, as in the prior TriTrypDB RPL30 and RPL37 reviews.
- The broad InterPro2GO `ribosome` row should be refined to the cytosolic large
  ribosomal subunit, and the two broad `translation` rows should be refined to
  cytoplasmic translation.
- The nucleus rows are kept as non-core expected ribosome-biogenesis
  localizations inherited from Saccharomyces uL5. The cytoplasm rows are too
  general once the cytosolic large ribosomal subunit is accepted.

The PTHR11994/PTN000242048 PAINT node already propagates the ribosomal
structural-function, cytosolic-large-subunit and translation rows to L. major
RPL11. There was no PAINT loss on the P48157 lineage. `just phylo` could not
reconstruct the detailed PAINT path because the local PANTHER19.0 SQLite
release is not installed in this workspace.
