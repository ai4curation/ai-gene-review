# cheA Notes

- Q88EW4 is the KT2440 chemotaxis histidine kinase locus `PP_4338`; the KT2440
  literature calls this paralog `cheA2` [source: file:PSEPK/cheA/cheA-uniprot.txt "OrderedLocusNames=PP_4338"]
  [DOI:10.3389/fmicb.2019.00078; quoted from the paper, not in our copy: PP_4338 (cheA2)].
- UniProt gives the canonical CheA mechanism: transmission of receptor input to
  the flagellar pathway through autophosphorylation and phosphotransfer to CheB
  or CheY [source: file:PSEPK/cheA/cheA-uniprot.txt "CheA is autophosphorylated; it can transfer its phosphate group to either CheB or CheY."].
- The conserved phosphohistidine is His49 in the HPt domain, consistent with a
  phosphorelay histidine kinase [source: file:PSEPK/cheA/cheA-uniprot.txt "MOD_RES 49 /note= ... Phosphohistidine"]
  [source: file:PSEPK/cheA/cheA-uniprot.txt "DOMAIN 2..106 /note= ... HPt"].
- The strongest KT2440 phenotype is in chemotaxis rather than generic signaling:
  Lopez-Farfan et al. report that `a cheA2 mutant was entirely deficient in MRE
  chemotaxis` [source: PMID:30761113 "a cheA2 mutant was entirely deficient in MRE chemotaxis"] (cited before as DOI:10.3389/fmicb.2019.00078).
- The same paper separates paralog function: `cheA1` affected c-di-GMP and
  biofilm formation, whereas `cheA2` mapped to the classical chemotaxis pathway
  [source: PMID:30761113 "a mutant in cheA1 showed reduced c-di-GMP levels and impaired biofilm formation"] (cited before as DOI:10.3389/fmicb.2019.00078)
  [source: PMID:30761113 "indicating the existence of homologs of the P. aeruginosa wsp and che (chemotaxis) pathways"] (cited before as DOI:10.3389/fmicb.2019.00078).
- Annotation consequences:
  keep `protein histidine kinase activity`, `phosphorelay signal transduction
  system`, and `chemotaxis`; demote or remove broader parent terms like
  `phosphorelay sensor kinase activity`, `transferase activity, transferring
  phosphorus-containing groups`, and `signal transduction`.

## 2026-11-03 re-review
- Deep research: `just deep-research PSEPK cheA --provider perplexity` failed (provider 'perplexity' not available); `just mod-description-deep-research` skipped (no MOD provider configured for PSEPK). Existing falcon report used; every falcon quote was checked as a verbatim substring.
- UniProt quotes now cite the local flat file (file:PSEPK/cheA/cheA-uniprot.txt). ARBA-only, imported (ECO:0000313), DE-name and DR GO lines are not used as support.
- Literature added: PMID:30761113 (Lopez-Farfan 2019, full text; was cited by DOI only) [source: PMID:30761113 "mutation of cheA2 abolished chemotaxis, which is consistent with the notion the CheA2 forms part of the che chemotaxis pathway"]; PMID:40197389 (He 2025, full text) [source: PMID:40197389 "The results showed that CheA exhibited a strong autophosphorylation signal after incubation with [32P]ATP[γP] for 45 min"] [source: PMID:40197389 "The addition of CheY to phosphorylated CheA led to a labeling of CheY and a reduction in the phospholabeling of CheA"]. PMIDs found via Europe PMC search (DOI and title queries). The He 2025 text does not give the CheA locus tag; its chemotaxis-null cheA deletion matches PP_4338.
- The UniProt CC FUNCTION/CATALYTIC ACTIVITY lines are ARBA-only; replaced as support by the papers above and by PROSITE FT DOMAIN / MOD_RES lines.
- GO:0000155 phosphorelay sensor kinase activity is an is_a CHILD of GO:0004673 (earlier note had this backwards). Its definition puts signal detection on the kinase; CheA is receptor-controlled [source: PMID:40197389 "methylated MCPs and the coupling protein CheW activate CheA autophosphorylation"]. MODIFY -> GO:0004673 (same as E. coli CheA).
- GO:0016772 MODIFY -> GO:0004673; GO:0007165 TOO_GENERAL (ancestor of accepted GO:0000160); GO:0005737 ACCEPT (no KT2440 localization data for a more specific term).
- Removed six non-verbatim falcon quotes (baseline-listed) and the DE-name quote. Status COMPLETE.


## Taxon/module audit, 2026-11-06

The official supplement explicitly maps the cheA deletion to PP_4338 and lists cheA constructs/primers. This agrees with the CheA2 chemotaxis mutant in PMID:30761113 and separates this kinase from CheA1/Wsp-like output. Current QuickGO GO:0000155 describes histidine phosphorylation in response to signal detection; it does not demand direct ligand binding by CheA. ACCEPT GO:0000155, refine the broad kinase/transferase rows to it, and align the core. MCP sensing and CheW coupling remain distinct activities. CheY construct identity remains unresolved in the supplement.

Source anchor: [source: file:PSEPK/cheA/cheA-source-analysis/PMID40197389-supp1.txt "Unmarked cheA (PP_4338) deletion mutant"]

All existing annotations were reassessed. Machine annotation fields, inherited NEW rows, UniProt/GOA files and provider reports were preserved. No new annotation rows were added; unchanged actions reflect retained biological judgments, not skipped review. Existing provider/manual research was consulted; this focused audit creates no provider-authored report. Current ontology definitions and primary literature take precedence over module completeness.


## 2026-11-06 — PR #6100 review follow-up

QuickGO checked 2026-11-06 confirms GO:0000155 is_a GO:0140299 molecular sensor activity, as well as GO:0004673. The sensor parent describes ligand binding with an activity change in response to intracellular ligand level. Receptor-controlled histidine phosphorylation is established, but the experiments do not establish that sensor activity on CheA itself: chemoreceptors detect the stimulus and control CheA through the coupling complex. The child definition alone had obscured this inherited requirement. Retain the demonstrated kinase chemistry as GO:0004673 and the receptor-controlled phosphorelay in the process/core description; ask GO to resolve the term-scope mismatch rather than asserting an experimentally disproven kinase or a wrong PAINT node.

PMID:40197389 demonstrates CheA autophosphorylation and CheY phosphotransfer; its supplement identifies PP_4338. PMID:30761113 places this paralog in KT2440 flagellar chemotaxis.

This supersedes the earlier direct-binding-only rationale. Exact QuickGO endpoints and is_a results are preserved in analysis/module_audits/bacterial_chemotaxis_signal_transduction/chea-ontology-check.yaml. Original annotation IDs, evidence codes and source entities remain unchanged.
