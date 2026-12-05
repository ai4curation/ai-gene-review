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

- PMID:33744953 directly names Tb927.3.3060 as PuREBP2: "Protein bands were
  subjected to mass spectrometry and identified as Tb927.4.4550 and
  Tb927.3.3060." The paper goes on to show that PuREBP2 binds the PuRE RNA bait
  in vitro, forms a stable PuREBP1/PuREBP2 complex, binds RNA in vivo by OOPS,
  co-precipitates NT8 mRNA by RIP-qPCR, and contributes to repression of a
  PuRE-bearing luciferase reporter.
- PMID:24945722 Supplementary Table S3, sheet Decrease expression, listed
  Tb927.3.3060 as a conserved, kinetoplastid-specific hypothetical protein
  recovered among tethered factors that decreased reporter expression in the
  PGKB selection.
- PMID:26784394 cached only an abstract locally, so I inspected the Wiley full
  text manually. Table 2, Proteins that decrease PGKB expression, lists
  Tb927.3.3060 as a hypothetical protein of unknown function.
- TrypTag live JSON for Tb927.3.3060 lists UniProt Q57ZK6, product PuREBP2,
  N-terminal tagging with three fields annotated as cytoplasm or weak flagellar
  cytoplasm, and C-terminal tagging with five fields annotated as patchy/points
  cytoplasm.

## Annotation decisions

- Modify `GO:0003729` mRNA binding to `GO:0003730` mRNA 3'-UTR
  binding. Rico-Jimenez et al. first purified PuREBP2 on a PuRE RNA affinity
  bait from the NT8 3-prime UTR and then showed RNA association in vivo by both
  OOPS and RIP-qPCR. PuREBP1 may make part of the element contact, but the
  locus-specific UniProt FUNCTION curates Q57ZK6 as binding the PuRE 3-prime
  UTR stem-loop.
- Keep `GO:0005737` cytoplasm as non-core. The TrypTag HTP row is supported by
  a successful N-terminal line and a successful C-terminal line, but the term is
  too broad to be a core eukaryotic location and the live record does not
  resolve the signal to a defensible child of cytoplasm.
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
- No existing GO complex term cleanly names the PuREBP1/PuREBP2 complex, whose
  stoichiometry and RNA-contact geometry are still unresolved, so this review
  records no `in_complex` term and proposes no new complex term.

## PANTHER

- Q57ZK6 has no Pfam or PANTHER line in the UniProt record, and
  `just fetch-gene` reported no PANTHER family. No candidate PAINT propagation
  request is recorded because there is no current PANTHER family or PTN node to
  correct.
