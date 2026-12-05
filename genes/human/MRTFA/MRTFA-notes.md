# MRTFA curation notes

## 2026-12-05

- `just deep-research-falcon human MRTFA` failed before producing provider output:
  `Provider 'falcon' not available. Available: claude_code`. No provider file was
  created; this review used the GOA-cited papers, the cached Reactome event
  summaries, UniProt's curated comment sections, and manual primary-paper checks.
- `just paint-losses human MRTFA` reported no IRD or IKR loss on the human MRTFA
  lineage.
- Human Protein Atlas MRTFA subcellular record checked on 2026-12-05 at
  `https://www.proteinatlas.org/ENSG00000196588-MRTFA/subcellular`: Mainly
  localized to the nucleoplasm. In addition localized to the nuclear membrane
  and cytosol. Main location: Nucleoplasm (supported). Additional location:
  Nuclear membrane (supported), Cytosol (uncertain).
- Mechanobiology assessment: MRTFA is not a direct mechanosensor. It is a
  RhoA/actin-responsive downstream effector whose G-actin-regulated cytosol to
  nucleus shuttling couples actin polymerization and mechanical inputs to
  SRF-dependent transcription. The review therefore keeps SRF coactivator,
  actin-monomer binding, nucleus/nucleoplasm and cytosol rows as central, while
  treating smooth-muscle and miRNA transcription as supported contextual outputs.
