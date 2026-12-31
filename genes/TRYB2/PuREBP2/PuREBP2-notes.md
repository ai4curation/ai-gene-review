# PuREBP2 - Trypanosoma brucei TREU927 - curation notes

## Scope

- UniProt Q57ZK6 is reviewed as PRBP2_TRYB2. The current TREU927 locus is
  Tb927.3.3060, with older alias Tb03.27C5.610.
- `just deep-research-falcon TRYB2 Q57ZK6 --alias PuREBP2 --fallback
  perplexity-lite` could not run in this environment on 2026-12-05 because the
  deep-research client exposed only `claude_code`; both the Falcon and
  Perplexity steps were unavailable. The manual fallback is in
  `PuREBP2-deep-research-manual.md`.

## Evidence

- Figure 1 identifies the two proteins recovered from extract on the NT8 RNA
  bait. “We named Tb927.4.4550 and Tb927.3.3060 PuREBP1 and PuREBP2,
  respectively (for Purine Responsive Element Binding Proteins).” [PMID:33744953](https://pubmed.ncbi.nlm.nih.gov/33744953/)
- Figure 3A establishes that each tagged protein contacts RNA in living cells.
  “As seen in Figure 3A, both PuREBP1 and PuREBP2 were detected in the
  interphase of UV-treated cells, but not in non-irradiated controls.” [PMID:33744953](https://pubmed.ncbi.nlm.nih.gov/33744953/)
- The authors assign NT8 association to the assembly. “Using tandem-affinity
  purification, size-exclusion chromatography and RNA immunoprecipitation we
  have shown that both proteins form a stable complex that binds NT8 mRNA in
  vivo.” [PMID:33744953](https://pubmed.ncbi.nlm.nih.gov/33744953/)
- The 2014 reporter screen lists “Tb927.3.3060” and “hypothetical protein,
  conserved, kinetoplastid-specific” on the **Decrease expression** sheet,
  cells A13 and B13. [PMID:24945722, Table S3](https://doi.org/10.1371/journal.ppat.1004178.s009)
- The independent ORFeome screen lists “Tb927.3.3060” in Table 2, “Proteins
  that decrease PGKB expression.” [PMID:26784394, Table 2](https://doi.org/10.1111/mmi.13328)
- In the SmOxP9 localization atlas, TableS3 identifies the gene in A7645
  (“Tb927.3.3060”). N7645, **C localisation**, reads “cytoplasm[patchy,points]”;
  Y7645, **N localisation**, reads “cytoplasm,flagellar cytoplasm[weak]”.
  [PMID:36804636, Supplementary Tables](https://pubmed.ncbi.nlm.nih.gov/36804636/)

## Annotation decisions

- Accept the imported `enables GO:0003729` mRNA-binding annotation. Figure
  3A establishes RNA contact by tagged PuREBP2, and Figure 3B recovers NT8
  mRNA with TAP-PuREBP2. “These results indicate that both PuREBP1 and PuREBP2
  are able to bind RNA.” [PMID:33744953](https://pubmed.ncbi.nlm.nih.gov/33744953/)
- Add `contributes_to GO:0003730` for sequence-specific binding by the
  assembled complex. “We succeeded in identifying two RBPs, PuREBP1 and
  PuREBP2, that bind in vitro to NT8 PuRE but not to a mutated, non-functional
  version of the element.” The [complex module](../../../modules/tryb2_purine_responsive_element_binding_complex.yaml)
  lists PuREBP2 as an active unit. [PMID:33744953](https://pubmed.ncbi.nlm.nih.gov/33744953/)
- Keep cytoplasm as a non-core location on the two TableS3 calls above. The
  authors qualify the additional flagellar call. “The ‘weak’ modifier was
  reserved for localizations with signal comparable to background
  auto-fluorescence (Supplementary Table 2).” [PMID:36804636, Supplementary Data 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC9981465.1/41564_2022_1295_MOESM2_ESM.xlsx)
- Modify `GO:0010468` regulation of gene expression to `GO:0010608`
  post-transcriptional regulation of gene expression. The 2021 RNAi reporter
  evidence acts through a 3-prime UTR RNA element, so the existing
  post-transcriptional term is more precise.
- Accept both `GO:0010608` screen rows. The 2014 genome-wide tethering screen
  and the 2016 ORFeome tethering study independently recovered Tb927.3.3060
  among factors whose artificial recruitment to a reporter 3-prime UTR
  decreased reporter expression.
- Add `GO:0010629` negative regulation of gene expression for the same two
  tethering rows. The post-transcriptional term captures the mechanism while
  the sibling negative-regulation term captures the reporter-expression
  direction.
- Propose a cellular component term for the stable PuREBP1–PuREBP2 complex.
  QuickGO returned no term named for PuREBP. The biochemical evidence for
  membership is the complex purification quoted above. [PMID:33744953](https://pubmed.ncbi.nlm.nih.gov/33744953/)

## PANTHER

- Q57ZK6 has no Pfam or PANTHER line in the UniProt record, and
  `just fetch-gene` reported no PANTHER family. No candidate PAINT propagation
  request is recorded because there is no current PANTHER family or PTN node to
  correct.
