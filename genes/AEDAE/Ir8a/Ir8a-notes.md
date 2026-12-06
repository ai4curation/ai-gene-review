# Ir8a review notes

## 2026-12-05 VectorBase review

- Reviewed `Ir8a` as a mosquito vector gene in the VectorBase slice of
  EUKARYOTIC_PATHOGENS.
- `just fetch-gene AEDAE Ir8a` created the UniProt/GOA/review files and cached
  PMID:36261039. UniProt also cites PMID:30930038 and PMID:31700566 for direct
  Ir8a phenotypes; both were absent on this branch and were cached without
  refreshing any existing publication file.
- `just deep-research-falcon AEDAE Ir8a --fallback perplexity-lite` could not
  generate provider research because neither Falcon nor Perplexity was available
  in this runtime. This notes file records the manual literature synthesis used
  for the review.
- `just phylo AEDAE Ir8a` could not run because `.cache/panther_release/PANTHER19.0.sqlite`
  is absent. Ir8a belongs to PTHR18966, the broad ionotropic glutamate receptor
  PANTHER family; the GOA file contains no IBA rows, so this review records a
  candidate PAINT question rather than a row-level IBA diagnosis.

## Direct Aedes evidence

- PMID:30930038 generated two independent CRISPR/Cas9 null alleles in the Aedes
  Ir8a locus, `Ir8adsRED` and `Ir8aattP`. The paper detected Ir8a transcript
  primarily in antennae and found that Ir8a mutant females had reduced attraction
  to lactic acid, lacked antennal electroantennogram responses to acidic human-odor
  volatiles, and were less attracted to humans and human odor. This is the main
  support for the olfactory smell-detection rows and for treating Ir8a as an
  antennal chemosensory co-receptor.
- PMID:36261039 confirmed a reduced human-scent attraction phenotype for Aedes
  Ir8a and showed that Ir8a, Ir76b and Ir25a mutants retain the ability to
  distinguish highly from weakly attractive people despite reduced overall
  attraction. This supports the existing signal-transduction and olfactory BP
  rows but argues against over-specifying one unique human-skin ligand as the
  only Ir8a-dependent input.
- PMID:31700566 showed that Ir8a mutant females still discriminate a standing-water
  trap from a blank trap and are more strongly drawn to standing water than
  controls. This looks like a behavioral modulation rather than a separable core
  hygrosensory function, so no water-detection GO term was added.

## Annotation decisions

- Accepted `coreceptor activity`, the ligand-gated channel family assignment,
  `monoatomic ion transmembrane transport` and the olfactory detection/smell rows,
  kept the signal-transduction rows as non-core, and recorded a source defect for
  the copied Ir76b subject in the Ir8a UniProt FUNCTION text.
- Refined the generic `monoatomic ion channel activity` to
  `ligand-gated monoatomic ion channel activity`, and generic `monoatomic ion
  transport` to `monoatomic ion transmembrane transport`.
- Refined `signaling receptor activity` to ligand-gated channel activity. The
  ionotropic IR complex transduces odorant detection through channel opening
  rather than through a generic receptor signaling activity.
- Marked generic `membrane` TOO_GENERAL once the UniProt plasma-membrane row was
  accepted.
- The channel activity belongs to a heteromeric IR complex with ligand-selective
  subunits. A `contributes_to` qualifier would be cleaner for Ir8a and Ir76b
  channel rows, but this review leaves the original qualifier intact and records
  that scope in the reasons and core function.
