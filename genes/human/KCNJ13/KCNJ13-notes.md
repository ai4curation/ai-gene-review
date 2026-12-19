# KCNJ13 notes

Reviewed 2026-12-19 as part of the melanocortin GO-CAM batch (projects/GOCAM_MODULE_ALIGNMENT).

## Sources and limits

- Every GOA row was reviewed against `KCNJ13-uniprot.txt` and the publications cached under
  `publications/` for the PMIDs in `KCNJ13-goa.tsv`. Full text is cached only for PMID:39951488 (OPN3
  and MC4R in hypothalamic neurons); PMID:9620703, PMID:9738472 and PMID:18179896 are abstract-only.
- Provider deep research was not available for this review, so there is no `KCNJ13-deep-research-*.md`.
- The PANTHER release could not be fetched (PANTHER data hosts are blocked here), so `just phylo` was
  not run and there is no `KCNJ13-phylo.yaml`. The two IBA rows (plasma membrane, potassium ion import
  across plasma membrane) were accepted on gene-specific evidence.

## Open questions kept in review reasons

- No row is UNDECIDED.
- Voltage-gated potassium channel activity (IEA) is marked too general rather than wrong: GO places
  inward rectifier activity under it, but it adds nothing and could suggest a Kv-type voltage sensor,
  which Kir7.1 lacks.
- Intracellular potassium ion homeostasis (IDA, PMID:18179896) is kept as non-core. The cached abstract
  does not measure intracellular K+; the paper's finding is about the disease variant's selectivity and
  membrane potential, and in the retinal pigment epithelium the channel probably matters more for K+ in
  the subretinal space. The full text would show whether intracellular K+ was measured.
- The melanocortin link comes from PMID:39951488: activated MC4R closes Kir7.1 independently of G
  proteins, and OPN3 potentiates the current. The review records this in the description and core
  function; no GO term was added for the MC4R or OPN3 interaction.
