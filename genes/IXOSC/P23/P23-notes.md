# P23 notes

## Review notes 2026-12-06

- UniProt resolution: `just fetch-gene IXOSC P23` could not resolve `P23`
  because the reviewed entry `F6KSY2`/`SP23_IXOSC` has no `GN` line. The
  review was seeded with `just fetch-gene IXOSC P23 --uniprot-id F6KSY2`.

- Deep research: `just deep-research-falcon IXOSC P23 --fallback
  perplexity-lite` failed because this runtime exposed only the `claude_code`
  deep-research provider to `deep-research-client`. No provider file was
  produced.

- Primary characterization: Schuijt et al. identified P23 as one of five
  salivary antigens from an *Ixodes scapularis* nymphal salivary-gland yeast
  display library, found a predicted signal peptide, and expressed recombinant
  P23 in *Drosophila* S2 cells for functional assays [source: PMID:21246036 "Four of these proteins, designated P8, P19, P23 and P32, had a predicted signal sequence"] (Identification and characterization of Ixodes scapularis antigens that elicit tick immunity using yeast surface display).

- Localization and stage evidence: P23 mRNA was detected in larvae, nymphs and
  adults, including feeding-induced expression in tick salivary glands and
  additional adult midgut expression [source: PMID:21246036 "As expected all 4 genes were expressed in tick salivary glands and significantly induced upon feeding"].

- Core function: in a calibrated automated thrombography assay of tissue
  factor-initiated human plasma coagulation, recombinant P23 delayed thrombin
  generation, prolonged lag time and time to peak in a dose-dependent manner,
  and reduced endogenous thrombin potential by 18% [source: PMID:21246036 "rP23 significantly reduced thrombin generation by 18% compared to ETP in the absence of rP23"].

- GO scope: the plasma thrombin-generation assay supports direct annotation to
  `GO:0030195` negative regulation of blood coagulation. The molecular target
  of P23 remains unidentified, so the review should not assert serine-type
  endopeptidase inhibitor activity or a more specific coagulation-factor binding
  activity.
