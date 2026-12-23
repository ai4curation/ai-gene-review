# MRTFA curation notes

## 2026-12-05

- `just deep-research-falcon human MRTFA` failed before producing provider output:
  `Provider 'falcon' not available. Available: claude_code`. No provider file was
  created; this review used the GOA-cited papers, the cached Reactome event
  summaries, UniProt's curated comment sections, and manual primary-paper checks.
- A follow-up `just deep-research human MRTFA --provider perplexity` attempt failed
  with `Provider 'perplexity' not available. Available: claude_code`, and
  `just deep-research human MRTFA --provider claude-code` failed because that provider
  was not logged in for this runtime. The review was therefore strengthened manually
  with primary-paper abstracts/full text for the core Rho-actin/MAL mechanism:
  Miralles 2003 (PMID:12732141), Vartiainen 2007 (PMID:17588931), Mouilleron
  2008 (PMID:19008859), and Record 2015 (PMID:26224645).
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
