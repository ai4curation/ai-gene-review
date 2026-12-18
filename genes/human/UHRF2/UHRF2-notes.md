# UHRF2 curation notes

## Manual literature pass

Deep-research providers were unavailable for this pass, so the review was built from the seeded GOA rows, the UniProt record, and cached primary papers.

## Core biology

- UHRF2/NIRF is the human paralog of UHRF1 and has a nuclear UHRF domain architecture plus a RING E3 activity. Mori et al. showed that "NIRF has auto-ubiquitination activity" and ubiquitinated PCNP both in vitro and in cells [PMID:14741369].
- UHRF2 can regulate cell-cycle substrates. The NIRF G1-arrest paper reports that NIRF overexpression increased the G1-phase fraction and that NIRF bound the inactive CDK2-cyclin E complex [PMID:15178429]; a later abstract-only paper reported p21 binding and degradation by UHRF2 in the nucleus [PMID:29923055]. These support UHRF2 E3 activity toward nuclear substrates but not a direct core cell-cycle process term.
- UHRF2 also has a separable SUMO E3 activity toward ZNF131. PMID:23404503 states that UHRF2 enhances ZNF131 SUMOylation, not ZNF131 ubiquitination, and that this SUMO E3 activity uses domains distinct from the ubiquitin-ligase RING [PMID:23404503]. That activity was kept as a real secondary molecular function rather than as the defining UHRF2 core.
- UHRF2 is a 5hmC-associated chromatin reader whose localization is regulated by ZNF618. The cached PMID:27129234 abstract shows that ZNF618 specifically interacts with UHRF2 and that ZNF618 colocalizes with UHRF2 at genomic loci enriched for 5hmC, but the cache is abstract-only, so rows requiring precise pericentric heterochromatin or RNA-polymerase-II transcriptional output were left unresolved [PMID:27129234].
- UHRF2 is an ICL sensor that cooperates with UHRF1 in early Fanconi-pathway repair. Motnenko et al. showed preferential binding of recombinant UHRF2 to ICL-containing DNA, rapid UHRF2 recruitment to psoralen/UVA-induced ICLs in HeLa cells, reduced survival of UHRF2-null cells after MMC and TMP/UVA, and reduced FANCD2 recruitment/monoubiquitination when UHRF1 or UHRF2 were depleted [PMID:30335751].

## Annotation decisions

- Bare `GO:0005515` protein-binding IPI rows were removed under the protein-binding policy; row-specific `WITH/FROM` partners were preserved on every existing row.
- The ZNF131 SUMOylation rows were kept as non-core despite the PMID:22467880 row pointing to the hPc2/CBX4 ZNF131 study, because the same ZNF131 reaction is supported for UHRF2 by PMID:23404503 and by the cached Reactome event.
- The PMID:30335751 ICL paper explicitly shows that UHRF1 and UHRF2 are not the direct FANCD2 E3 ligases in vitro, so the ICL rows are about sensor/recruitment functions and interstrand cross-link repair, not direct FANCD2 monoubiquitination by UHRF2.
