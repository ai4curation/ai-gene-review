# PLPP1 manual review notes

Falcon and Perplexity Lite deep research were unavailable in this checkout, so this review used the seeded GOA rows, the PLPP1 UniProt record, the PTHR10165 PAINT slice, cached publication abstracts, Reactome entries, and comparison with the PLPP paralogs.

PLPP1/LPP1 is the best-characterized plasma-membrane member of the PLPP1-3 LPP group. UniProt curates PLPP1 as a magnesium-independent phospholipid phosphatase of the plasma membrane that hydrolyzes PA, LPA, DGPP, S1P and C1P, with the legacy enzymology papers PMID:9305923, PMID:9607309, PMID:9705349 and the extracellular lipid-phosphate uptake paper PMID:10962286 underlying the old PA/LPA assays. The local PMID caches for those papers are mostly abstract-only, so the per-row receipts cite UniProt's curated catalytic statements rather than unsupported method/table details from the inaccessible full texts.

The androgen-regulated LNCaP annotations from PMID:9468526 are downstream or expression-regulation claims. They were retained as over-annotation rather than being treated as direct evidence that PLPP1 executes androgen or nuclear-receptor signaling.

The BioPlex and neurodegeneration interactome rows to bare GO:0005515 were handled one row at a time but all receive the same policy decision: bare protein binding is too uninformative to keep when no specific binding function is asserted.

In Figure 1E, recombinant human PAP2a (PLPP1) released phosphate from PA, farnesyl diphosphate (FDP) and DGPP at 1.91, 2.72 and 3.17 nmol/min/mg, respectively. The experiment establishes FDP as an in vitro substrate alongside PA and DGPP. It does not establish how much endogenous FDP PLPP1 hydrolyzes. GO:0120557 names the FDP activity. The accepted PA phosphatase activity, GO:0008195, is a strict descendant of GO:0042577. This ontology relationship justifies the consistent broad-term verdict without treating FDP as a phospholipid. [Assay and Figure 1E](https://www.jbc.org/article/S0021925819564845/pdf) · [Farnesyl diphosphatase activity](https://amigo.geneontology.org/amigo/term/GO%3A0120557)
