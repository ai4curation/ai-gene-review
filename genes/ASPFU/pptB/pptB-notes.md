# ASPFU pptB notes

## 2026-12-03 manual review

- Provider deep research was not regenerated because this sparse checkout is missing `templates/gene_research_go_focused.md`; manual notes are recorded in `pptB-deep-research-manual.md`.
- The only cached primary publication for the existing GOA rows is PMID:21195204, and its cache is abstract-only. The abstract is still enough to verify the AspGD IDA rows because it states that PptB is mitochondrial and that in vitro expression of `pptA` and `pptB` showed PptB specificity for mitochondrial AcpA.
- The UniProt EC/Rhea reaction is exactly `apo-[ACP] + CoA = holo-[ACP] + adenosine 3',5'-bisphosphate + H(+)`, EC 2.7.8.7/RHEA:12068. That corroborates the GO:0008897 rows from the direct paper and UniProt's combined electronic inference.
- The two mitochondrion rows should stay at GO:0005739. PptB probably acts where mitochondrial AcpA is available, but the abstract-only cache and UniProt record do not provide two independent subcompartment lines that would justify adding mitochondrial matrix or inner membrane.
- InterPro2GO's `GO:0006633 fatty acid biosynthetic process` projection from IPR002582 is broadly correct for an acyl-carrier-protein synthase that activates mitochondrial AcpA. I did not refine it because that InterPro evidence is ACPS-wide rather than a mitochondrial-FAS-specific placement.
