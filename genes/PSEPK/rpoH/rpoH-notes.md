# RpoH: sigma-factor evidence and experimental limits

Q7CCA6 / PP_5108 is the KT2440 heat-shock sigma factor. HAMAP MF_00961 supports the RpoH family, heat-shock function, cytoplasm and the 253–272 HTH feature. The retained UniProt caution says conserved residues needed for feature propagation are missing; it does not establish an inactive sigma factor. Do not transfer every residue-level E. coli mechanism without checking this protein.

[PMID:25303383](https://pubmed.ncbi.nlm.nih.gov/25303383/), full cached text, uses KT2442, a KT2440 derivative, and mutants of chaperone genes. Temperature shifts, immunoblots and heat-shock transcript measurements support sigma-32-associated stress regulation. There is no rpoH deletion or direct promoter-binding assay. The candidate cbpA, hfq and secA promoter matches are explicitly potential sites. No experimental RpoH target edges are extracted from motif prediction, expression correlation or chaperone perturbation.

The description no longer enumerates an experimentally established KT2440 direct regulon. The heat-response IEA is retained using its curated RpoH-family evidence and corroborating KT2442 physiology. Pressure/solvent induction is not automatically a separate direct RpoH function. Earlier review wording alleged an incorrect PMID in Falcon; the preserved report gives the correct Ito DOI, so that unsupported allegation is removed from the reference assessment.

## 2026-12-17 sigma-factor review

Live QuickGO checks establish that GO:0016987 sigma factor activity is an `is_a` descendant of GO:0003700, but not of GO:0003677 or GO:0043565. GO:0043565 is a descendant of GO:0003677. GO:2000142 is a descendant of GO:0006355 and GO:0010468. The binding refinement therefore uses sequence-specific DNA binding; the TF refinement uses sigma activity. Promoter recognition occurs in the RNA-polymerase holoenzyme and does not assert autonomous binding by isolated sigma.

Checked endpoints: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0016987/ancestors?relations=is_a ; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0043565/ancestors?relations=is_a ; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:2000142/ancestors?relations=is_a .

The existing UniProt, GOA and genuine Falcon reports/artifacts were reused verbatim. No provider regeneration was attempted. FEBA was attempted for this gene but neither local nor remote data was reachable, so no artifact was created and no negative phenotype result is inferred. The annotation-reviewer consultant independently checked the biology, ontology relationships and primary evidence. All original GOA row payloads are preserved. Historical authored NEW proposals are assessed separately.
