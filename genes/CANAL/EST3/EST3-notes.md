# EST3 curation notes

## Literature and annotation search

- `just fetch-gene CANAL EST3` on 2026-12-08 returned 14 GOA rows: broad
  ARBA telomere maintenance, UniProtKB-SubCell nucleus and
  chromosome-telomeric-region rows, InterPro2GO rows from `IPR019437`
  (`TPP1/Est3`), and direct CGD rows for telomerase activity, telomerase
  holoenzyme complex, telomere maintenance via telomerase and telomere
  formation via telomerase.
- The Q5A7P3 UniProtKB record is reviewed, has no PANTHER family
  cross-reference and therefore no local PAINT family, and identifies the
  SC5314 protein as EST3 / `CAALFM_C300430WA` / `CaO19.12878` /
  `CaO19.5423`.
- Four GOA-cited EST3 publications are cached. PMID:12477797 and
  PMID:17545315 are abstract-only, while PMID:16714448 and PMID:19172753 have
  full text in `publications/`.

## Interpretation

EST3 is best reviewed as a noncatalytic C. albicans telomerase RNP subunit.
Singh et al. first showed progressive telomere loss in an EST3 disruption, and
Steinberg-Neifach and Lue recapitulated progressive attrition in new est3
double mutants. Hsu et al. then reported that Est3 and Est1 are mutually needed
to assemble the full telomerase complex and that est3-null telomerase has
primer-use and processivity defects. Yu et al. separated Est3 residues needed
for telomere maintenance, Ter1 association and primer-extension activity.

UniProt's inferred `CC   FUNCTION` statement says that Est3 stimulates RNA/DNA
heteroduplex unwinding in telomere replication. That by-similarity,
S. cerevisiae-derived mechanistic statement is not established for C. albicans:
Yu et al. found that W36A, F109A and D169A mutant enzymes were not grossly
defective in the short-primer processivity assay, so the current review keeps
Est3's contribution to telomerase activity without asserting a specific
heteroduplex-unwinding molecular function.

The CGD rows for `telomerase holoenzyme complex`, `telomerase activity` with
`contributes_to`, and `telomere maintenance via telomerase` are therefore kept.
The InterPro2GO rows from the TPP1/Est3 signature are kept where they transfer
telomerase-complex membership and the telomerase-mediated process.

Two rows are too broad for the available C. albicans evidence:

- `GO:0042162` `telomeric repeat DNA binding` appears to over-propagate
  TPP1/shelterin DNA-binding biology to fungal Est3. Yu et al. place the
  important Est3/Tpp1-conserved residues on a protein-binding surface away from
  the canonical nucleic-acid-binding side of the OB-fold and report that they
  could not detect Est3 DNA binding.
- `GO:0032203` `telomere formation via telomerase` is a de novo
  telomere-formation term for non-telomeric double-strand ends. PMID:19172753
  tested maintenance of natural telomeres, Est3 association with telomerase and
  telomerase primer extension, so GO:0007004 is the appropriate replacement.
  A 2026-12-08 QuickGO query found only EST3 rows, and only one GO:0032203 row,
  for the CGD/PMID:19172753/C. albicans batch, so this looks like a single
  term-choice issue rather than a family-wide CGD convention.
