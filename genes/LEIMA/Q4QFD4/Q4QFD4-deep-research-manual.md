# Manual deep research: LmjF15.0510 / ISP2 (Q4QFD4), Leishmania major

Automated deep research with the configured Perplexity provider was unavailable in this
workspace, so this file records a manual GO-focused literature pass over the cached
publications and current database records.

## Summary

Q4QFD4 encodes L. major ecotin-like protein 2, the protein called ISP2 in the
Leishmania virulence literature. It is a small ecotin/I11-family inhibitor of
trypsin-fold serine endopeptidases. Functional work links it to two host-protease
systems. In macrophage infection, ISP2 restrains neutrophil elastase during early
parasite-cell contact, preventing NE-dependent TLR4 activation and subsequent
ROS-mediated parasite killing. In serum-complement biochemistry, recombinant L. major
ISP2 inhibits MASP-1, MASP-2 and MASP-3 and blocks lectin-pathway activation in normal
human serum; a native L. major complement-evasion role still needs localization and
intact-parasite evidence.

## Key evidence

- **PMID:21098233 - Faria et al. 2011, J Immunol.** L. major parasites lacking both
  ISP2 and ISP3 were over-internalized and then killed by murine macrophages; the
  early-death phenotype was rescued when recombinant ISP2 or a neutrophil elastase
  inhibitor was present during the first 3 h of macrophage contact. TLR4 blockade or
  TLR4-defective macrophages likewise reversed the phenotype, and catalase/EUK134
  implicated ROS downstream. This is direct evidence that ISP2 modulates a host
  neutrophil-elastase/TLR4 pathway, but it is not direct evidence for complement
  inhibition.

- **PMID:31860690 - Nagy et al. 2019, PLoS Pathog.** Purified L. major ISP2 was tested
  alongside E. coli, Yersinia pestis and Pseudomonas aeruginosa ecotins. The L. major
  protein inhibited the catalytic fragments of MASP-1, MASP-2 and MASP-3, with MASP-2
  and MASP-3 Ki values in the nanomolar range, and all four ecotin orthologs blocked
  lectin-pathway activation in normal human serum with similar potency. At higher
  inhibitor concentrations, all four orthologs also inhibited alternative-pathway
  activation in normal human serum, with L. major ISP2 as the strongest in that assay.
  This paper is direct in vitro evidence for complement-protease inhibition by purified
  Q4QFD4, but not by intact L. major parasites.

## Curation implications

- The InterPro `GO_REF:0000002` row to `GO:0004867 serine-type endopeptidase inhibitor
  activity` is correct for ISP2 and supported by direct L. major evidence.
- The GeneDB row to `GO:0042784 symbiont-mediated suppression of host complement
  activation` overstates the existing organism-level evidence. The 2011 PMID:21098233
  paper tested neutrophil elastase, TLR4, ROS and macrophage survival, so it supports a
  new `GO:0039722 symbiont-mediated suppression of host toll-like receptor signaling
  pathway` row for ISP2 and upstream re-pointing of the GeneDB term. The 2019 complement
  assays are purified ISP2 and diluted-serum experiments that do not show where native
  ISP2 sits or whether intact L. major uses ISP2 to suppress host complement.
- PANTHER `PTHR35890` has a PAINT IBD to `GO:0004867` only within Gammaproteobacteria,
  so the lack of a Q4QFD4 IBA row is not a missing propagation from a family-wide
  ecotin node.
