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
location to `GO:0016020`. The later Lm39 immunoelectron microscopy paper adds
direct support for an endoplasmic reticulum annotation, but the abstract does
not distinguish ER membrane from lumen and the report of other "membraneous
structures" should be read as membrane-bounded cytoplasmic structures, not as
proof that the Lm39-repeat proteins are embedded in or attached to a bilayer.
The current P14700 sequence is only a 53-aa fragment of a product represented by
a 7.5-kb transcript, so the absence of TM or signal features on the fragment
also does not rule out membrane association by the full-length protein.

The 1994 localization rests on antibodies raised against a synthetic Lm39
repeat peptide. Because the abstract reports antibody reactivity with
"proteins" in the plural, the ER signal is best attributed to the class of
Lm39-repeat-bearing proteins rather than uniquely to a single current Friedlin
locus until the full text and the contemporary gene model are resolved.

No molecular-function or biological-process annotation is warranted. The
original membrane-antiserum screen was a discovery assay for repeat-antigen
clones, and the two cached Lm39 papers did not identify a direct activity,
binding partner, loss-of-function phenotype, or pathway for the Lm39-repeat
protein.
