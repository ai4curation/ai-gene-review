# WASH2P manual review notes

Falcon and the configured Perplexity fallback were unavailable in this sparse checkout on
2026-12-04, so this review used the cached WASH primary literature directly rather than a
provider deep-research file.

- WASH2P is a reviewed, transcript-supported human WASH duplicate in PTHR23331:SF5. UniProt
  treats WASH2P as a WASH-core-complex subunit by similarity to human WASHC1, human WASH3P,
  and mouse Washc1, and explicitly lists WASHC1, WASH2P, or WASH3P as interchangeable WASH
  subunits of the WASH regulatory complex.
- The gene has no WASH2P-specific primary-paper rows. The GOA file is dominated by PAINT,
  ISS, InterPro2GO, UniProt-SubCell, and ComplexPortal/Derivery transfers from the WASHC1,
  WASH3P, mouse Washc1, and non-mammalian WASH evidence. Because WASH2P retains the WASH1
  family, WAHD1, and WH2/VCA signatures and its reviewed record states the same endosomal
  nucleation-promoting role, those core WASH-complex transfers are kept.
- UniProt warns that human WASH genes duplicated to multiple chromosome ends during primate
  evolution and that WASH repertoires probably vary among individuals, making functionality of
  each copy hard to determine from locus identity alone. That makes the WASH2P review more
  conservative about peripheral UniProt-SubCell transfers such as autophagosome and centriole,
  but it does not by itself overturn the PTHR23331 WASH-complex IBAs.
- The two abstract-only WASH-complex papers in the local cache, PMID:19922875 and PMID:20498093,
  support the existence and Arp2/3-actin-nucleating activity of the WASH core complex at the
  abstract level; WASH2P rows that go beyond core WASH complex membership and endosomal
  sorting are therefore kept non-core or marked as too broad rather than upgraded to new
  WASH2P-specific experimental assertions.
