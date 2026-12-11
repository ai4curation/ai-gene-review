# P14700 manual literature synthesis

Automated deep research was unavailable in this checkout, so this file records a
manual synthesis from UniProt P14700, the seeded UniProt SubCell GOA row, and
the two Wallis primary papers on Lm39/clone 39.

## Key evidence

- PMID:3502718 isolated clone 39 from an *L. major* genomic expression library
  with antibodies raised against *L. major* membranes. Clone 39 encoded a
  10-amino-acid repeat and hybridized to a single 7.5-kb RNA species.
- PMID:8119372 followed up the Lm20/Lm39 repeat genes. Its abstract reports
  that the Lm39 30-bp tandem repeat is conserved among *Leishmania* species and
  that antibodies to a synthetic Lm39 repeat peptide localized Lm39-reactive
  proteins to the endoplasmic reticulum and membranous structures in the
  promastigote cytoplasm by immunoelectron microscopy.
- UniProtKB records P14700 as a 53-residue fragment of clone 39 with five
  complete 10-amino-acid repeats plus a partial sixth repeat. The record has no
  InterPro or PANTHER assignment; its eggNOG `ENOG502S61F` line is not enough
  to support a curatable family, a molecular function, or a candidate PAINT
  request.

## Annotation conclusions

The sole existing GOA row maps the UniProt generic `Membrane` subcellular
location to `GO:0016020`. The later Lm39 immunoelectron microscopy paper makes
the broad membrane localization plausible and adds direct support for an
endoplasmic reticulum annotation, but the abstract does not distinguish ER
membrane from lumen and does not identify a specific cytoplasmic membrane
organelle for the non-ER signal.

No molecular-function or biological-process annotation is warranted. The
original membrane-antiserum screen was a discovery assay for repeat-antigen
clones, and the two cached Lm39 papers did not identify a direct activity,
binding partner, loss-of-function phenotype, or pathway for the Lm39-repeat
protein.
