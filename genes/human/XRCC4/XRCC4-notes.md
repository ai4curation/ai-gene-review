# XRCC4 notes

- 2026-11-29 setup: `just fetch-gene human XRCC4` seeded 146 GOA rows and
  fetched `PTHR28559`, the PANTHER "DNA REPAIR PROTEIN XRCC4" family. Reviewed
  InterPro members show a single human Swiss-Prot entry, Q13426 / XRCC4.
- `just fetch-panther-paint PTHR28559` fetched 5 PAINT node rows. `just
  paint-losses human XRCC4` found no IRD or IKR loss on the human XRCC4 lineage.
- Falcon and Perplexity deep research both failed immediately because their
  providers were not available; see `XRCC4-deep-research-manual.md` for the
  primary-paper synthesis used in this review.
- XRCC4's core role is the non-catalytic NHEJ scaffold/adaptor arm of the
  LIG4-XRCC4 complex: it stabilizes LIG4, stimulates the final ligation step,
  bridges the ligase to Ku-bound DNA ends and XLF/NHEJ1, and recruits PNKP,
  APTX, and APLF through its phosphorylated C-terminal tail.
- PMID:10202163 showed that full-length Xrcc4 binds nicked and broken DNA and
  used that assay to resolve the legacy NOT DNA-binding interpretation of
  PMID:9259561.
- The GOA file carries many bare `GO:0005515` rows from interactome screens.
  Keep each row separate, but only the LIG4, PNKP, APTX/APLF, NHEJ1, and XRCC4
  self-interaction receipts have enough XRCC4-specific mechanistic support to
  refine to an informative molecular-function term.
- PMID:33725486 describes a caspase-generated XRCC4/C fragment that activates
  XKR4 phospholipid scrambling in apoptosis. Treat the cytoplasmic location and
  XKR4 interaction as non-core rather than as part of the canonical nuclear NHEJ
  role of full-length XRCC4.
- Reactome ContentService checks on 2026-11-29 found that R-HSA-175177,
  R-HSA-175258, R-HSA-4568848, R-HSA-5687360, R-HSA-5693574, and
  R-HSA-5693604 each have `compartment.displayName = nucleoplasm`.
- A 2026-11-29 Human Protein Atlas spot check of the XRCC4 subcellular page
  found "Localized to the Nucleoplasm (enhanced)" for the HPA immunofluorescence
  source.
- A 2026-11-29 PMC full-text check of PMID:23178593 found that the authors'
  full-length APLF yeast two-hybrid screen recovered clones encoding "XRCC1 and
  XRCC4, both of which interact with the amino-terminal FHA domain of APLF",
  supporting FHA-domain binding for the APLF/XRCC4 contact asserted by that
  paper.
