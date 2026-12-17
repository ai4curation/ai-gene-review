# RBP2b notes

## Summary

RBP2b/PVX_094255 encodes the *Plasmodium vivax* reticulocyte-binding protein
PvRBP2b, a large predicted type I membrane invasion ligand. Gruszczyk et al.
2018 in *Science* identified human TFRC/TfR1 as the reticulocyte receptor for
PvRBP2b and showed in the cached abstract that RBP2b-blocking antibodies inhibit
both reticulocyte binding and P. vivax entry into reticulocytes [PMID:29302006].
Gruszczyk et al. 2018 in *Nature* solved a cryo-EM structure of PvRBP2b bound to
human TfR1 and transferrin, and UniProt curates the Lys-600 mutagenesis that
reduces reticulocyte binding and abolishes TFRC binding, supporting the same
host receptor-binding function [PMID:29950717].

Deep research using Falcon with a Perplexity-lite fallback failed because
neither provider is configured in this runtime, so this review relies on the
cached Swiss-Prot record and the two cached abstracts. Both PMID caches are
abstract-only, so the review quotes only their abstracts plus curated UniProt
`CC` and `FT` lines.

## Annotation review

- Both IntAct `GO:0005515` protein binding rows should be refined to
  `GO:0046789 host cell surface receptor binding`. Human TFRC is not an
  arbitrary binding partner; it is the host reticulocyte receptor for PvRBP2b.
- The UniProtKB-SubCell `GO:0005886` plasma membrane row is correct for the
  Swiss-Prot cell-membrane location and the predicted single C-terminal
  transmembrane helix.
- I added `GO:0044650 adhesion of symbiont to host cell` because the 2018
  *Science* abstract directly connects the RBP2b-TFRC pathway to reticulocyte
  recognition and reports antibodies that inhibit reticulocyte binding and
  block parasite entry.

## PANTHER and PAINT follow-up

UniProt currently classifies RBP2b in PANTHER `PTHR32114` /
`PTHR32114:SF2`, which is named for ABC transporter ABCH.3 and, in the cached
InterPro export, is dominated by bacterial and archaeal Rad50/SbcC-like ATPases
plus unrelated viral proteins. Current GOA has no PANTHER-derived rows for
RBP2b, and this is not a family on which PAINT should place Plasmodium
host-receptor-binding annotations. The candidate PANTHER follow-up is a family
classification request for RBP2b-domain invasion ligands, or removal of PvRBP2b
from `PTHR32114`, rather than a PAINT propagation request on the existing family.
