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

## Matrix stiffness and the lung fibroblast response

Huang et al. used substrates of adjustable stiffness. In normal human lung fibroblasts, matrix stiffening favored filamentous actin and drove MKL1 into the nucleus. [source: PMID:22461426 "Normal human lung fibroblasts responded to matrix stiffening with changes in actin dynamics that favor filamentous actin polymerization."] [source: PMID:22461426 "Actin polymerization resulted in nuclear translocation of MKL1, a serum response factor coactivator that plays a central role in regulating the expression of fibrotic genes, including α-SMA, a marker for myofibroblast differentiation."]

The functional rescue used human MKL1 cDNA in mouse Mkl1-null lung fibroblasts. The measured output was alpha-smooth muscle actin expression. This places MRTFA downstream of actin remodeling in this fibroblast response. [source: PMID:22461426 "Mouse lung fibroblasts deficient in Mkl1 did not respond to matrix stiffening with increased α-SMA expression, whereas ectopic expression of human MKL1 cDNA restored the ability of Mkl1 null lung fibroblasts to express α-SMA."]

## 2026-12-28 annotation decisions

GO:0071260 includes changes in cellular activity elicited by a mechanical stimulus. MRTFA participates by coactivating transcription after it accumulates in the nucleus. IDA records the human fibroblast observation above. The human-cDNA rescue in mouse cells provides separate functional support. The rescue readout is α-SMA expression. It supports that transcriptional output, but on its own cannot establish all the features of myofibroblast differentiation (GO:0036446) or the rate of differentiation (GO:1904762). [source: PMID:22461426 "Mouse lung fibroblasts deficient in Mkl1 did not respond to matrix stiffening with increased α-SMA expression, whereas ectopic expression of human MKL1 cDNA restored the ability of Mkl1 null lung fibroblasts to express α-SMA."]

The human YAP1 and LATS2 reviews propose GO:0071260 for force-dependent coactivator entry and stiffness-dependent kinase activation, respectively. Exact-term QuickGO queries on December 28 returned zero imported rows for MRTFA (Q969V6), YAP1 (P46937) and LATS2 (Q9NRM7). PTPN11 (Q06124) returned one IMP row with the qualifier `acts_upstream_of`. That positive control establishes use of the term for a signaling effector. The `involved_in` proposal for MRTFA rests on its own contribution to transcription.

For the actin organization transfer, mouse Mkl1 and Mkl2 were tested together. Human MKL1 silencing identifies a transcriptional route to filament assembly, supporting GO:0032956. [source: PMID:20534669 "Here, we show that MRTF-A (Mkl1) and MRTF-B (Mkl2) redundantly control neuronal migration and neurite outgrowth during mouse brain development."] [source: PMID:26224645 "Silencing of MKL1 in myeloid cell lines revealed that F-actin assembly was abrogated through reduction of globular actin (G-actin) levels and disturbed expression of multiple actin-regulating genes."]

GO:0003713 covers coactivation through a DNA-binding transcription factor. Reactome R-HSA-5665998 identifies SRF as the partner in the human nucleus. The core function therefore uses the existing term with SRF named in the description. The GO-CAM index has no model for Q969V6. [source: PMID:12397177 "In SRF-deficient embryonic stem cells, myocardin and MRTFs are unable to activate SRF-dependent reporter genes, confirming their dependence on SRF."]
