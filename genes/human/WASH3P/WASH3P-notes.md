# WASH3P manual review notes

Falcon and the configured Perplexity fallback were unavailable in this sparse checkout on
2026-12-04, so this review used the cached WASH primary literature directly rather than a
provider deep-research file.

- WASH3P is a reviewed WASH duplicate with protein-level evidence in PTHR23331:SF5. Like
  WASHC1 and WASH2P, its reviewed UniProt record describes an endosomal WASH regulatory
  complex role and a VCA/WH2 domain that activates the Arp2/3 complex.
- PMID:18159949 is the founding human-subtelomeric WASH paper. It shows that human WASH
  proteins define a conserved WASP-family subclass and that a human WASH VCA domain promotes
  Arp2/3-dependent actin polymerization in vitro. The lamellipodium and filopodium rows seeded
  from this paper are weaker: later endogenous WASH imaging in PMID:19922874 and PMID:20175130
  established punctate early/recycling-endosomal localization rather than a core lamellipodial
  or filopodial pool.
- PMID:20175130 is the strongest WASH3P-specific endosomal paper in the local cache. It reports
  WASH localization to Rab5-positive early endosomes and Rab11-positive recycling endosomes
  and shows that WASH/Arp2/3 actin polymerization controls endosome shape and EGF trafficking
  toward LAMP1-positive late endosomes.
- WASH3P shares the main PAINT WASH-complex node with WASHC1 and WASH2P, with no PAINT losses
  on its lineage. The SF5 split therefore keeps the same WASH-complex, early/recycling
  endosome, Arp2/3-mediated actin-nucleation, endosome-to-Golgi retrieval, and
  endocytic-recycling core assertions across the three paralogs while treating pseudopod, lamellipodium, filopodium,
  autophagosome, and centriole rows as peripheral or over-annotated.
