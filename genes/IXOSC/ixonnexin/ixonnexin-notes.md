# ixonnexin notes

## 2026-12-06 de novo review

- Fetched the reviewed I. scapularis UniProtKB entry `Q4PMS3` explicitly with
  `just fetch-gene IXOSC ixonnexin --uniprot-id Q4PMS3` because the record has
  no `GN` line for the symbol-based resolver. The resulting GOA seed has one
  UniProtKB-SubCell row for `GO:0005576` extracellular region, and UniProt does
  not assign this entry to a PANTHER family
  [file:genes/IXOSC/ixonnexin/ixonnexin-uniprot.txt, "DR   InterPro; IPR011694; Ixonnexin-like."].

- The Falcon/perplexity deep-research recipe did not emit a provider research
  file in this environment, so this pass used manual primary-literature review
  of the two UniProt-cited publications. PMID:16431279 is the abstract-only
  salivary gland transcript catalog that reported the original Q4PMS3 cDNA;
  the abstract describes "Over 8000 expressed sequence tags from six different
  salivary gland cDNA libraries from the tick Ixodes scapularis"
  [PMID:16431279].

- The central functional evidence is PMID:29555911. Assumpcao et al. detected
  ixonnexin-family peptides in gel-filtered saliva by tandem MS/MS, showed that
  immobilized ixonnexin promotes t-PA-dependent plasmin generation from
  plasminogen but does not itself activate plasminogen, measured low-nanomolar
  SPR binding to plasminogen and t-PA, and concluded that "Ixonnexin promotes
  fibrinolysis by supporting the interaction of plasminogen with t-PA through
  formation of an enzymatically productive ternary complex" [PMID:29555911].

- GO has `GO:0010756` positive regulation of plasminogen activation, which is a
  direct fit for the in vitro t-PA/plasminogen assay and the ternary-complex
  model. I did not add a separate broader positive-regulation-of-fibrinolysis
  process row because the plasminogen-activation term captures ixonnexin's
  direct contribution.

- The same 2018 paper showed that high-dose intravenous ixonnexin prevented
  FeCl3-induced arterial occlusion in most mice, and that ixonnexin modestly
  enhanced factor Xa amidolytic activity, but those observations are kept as
  context rather than separate GO rows until the tick-bite mechanism and the
  factor Xa relevance are pinned down.
