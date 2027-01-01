# ASPFU pptB manual deep research

## 2026-12-03

Provider deep research could not be generated in this checkout because `templates/gene_research_go_focused.md` is absent. The cached primary record for Allen et al. is abstract-only, so the review is limited to the PubMed abstract, the fetched Q4W9R0 UniProt flat file, and the GOA rows.

Allen et al. 2011 identify `pptB` as the mitochondrial phosphopantetheinyl transferase in *Aspergillus fumigatus*. The abstract distinguishes `pptB` from `pptA`: `pptA` is required for lysine biosynthesis, secondary metabolism, and iron assimilation, whereas `pptB` is essential for viability [source: PMID:21195204 "Unlike pptA, which is required for lysine biosynthesis, secondary metabolism, and iron assimilation, pptB is essential for viability."]. The same abstract directly states both mitochondrial localization and AcpA specificity [source: PMID:21195204 "PptB is located in the mitochondria. In vitro expression of pptA and pptB has shown that PptB is specific for the mitochondrial acyl carrier protein AcpA."].

The Q4W9R0 Swiss-Prot record maps PptB to EC 2.7.8.7/RHEA:12068, the apo-ACP plus CoA reaction that forms holo-ACP and adenosine 3',5'-bisphosphate. That reaction and the Allen et al. AcpA-specificity result support keeping both `GO:0008897 holo-[acyl-carrier-protein] synthase activity` rows and adding the direct `GO:0018070 peptidyl-serine phosphopantetheinylation` process that PptB itself catalyzes. The direct and UniProt-SubCell mitochondrial rows should be accepted at the root organelle level; the accessible evidence does not resolve the matrix or an inner-membrane face.

InterPro:IPR002582 is the ACPS-family signature on PptB and drives the `GO:0006633 fatty acid biosynthetic process` mapping. That process is correct for an enzyme that activates mitochondrial AcpA, but it is pathway context downstream of the phosphopantetheinylation step rather than the direct process that PptB performs. The InterPro `GO:0000287 magnesium ion binding` row is also domain-level: it should be kept as a non-core AcpS/type-I cofactor projection rather than as a direct A. fumigatus metal-binding result.
