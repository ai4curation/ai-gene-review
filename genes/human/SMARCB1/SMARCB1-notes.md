# SMARCB1 notes

## Literature and family-review synthesis

Deep research could not be generated in this checkout: `just deep-research-falcon human SMARCB1 --fallback perplexity-lite` exited before writing research because the installed provider set only exposed `claude_code`, not `falcon` or `perplexity`. This review therefore uses the cached PTHR10019 SNF5/SMARCB1 family review, the SMARCB1 Swiss-Prot record, the seeded GOA rows, Reactome events and their cached primary references.

- The PTHR10019 review identifies SMARCB1 as the human member of the bilaterian SMARCB1/Snr1 BAF branch and calls the root nucleus, transcription-coregulator, chromatin-remodeling and Pol II regulation PAINT rows sound for SNF5-family chromatin-remodeling subunits.
- The same family review calls the `PANTHER:PTN000001220` brahma-complex and transcription-coactivator rows sound for the animal SMARCB1/Snr1 branch, but leaves the nBAF and npBAF rows unresolved because those terms name specialized neural BAF assemblies.
- PMID:10078207 reconstitutes ATP-dependent chromatin remodeling from human SWI/SNF core subunits and reports that adding INI1/SMARCB1 with BAF155 and BAF170 to BRG1 raises remodeling activity to that of whole hSWI/SNF.
- PMID:26073604 shows that SMARCB1/INI1 has an N-terminal winged-helix DNA-binding domain; the direct DNA-binding row is real but subordinate to its main role in a multisubunit ATP-dependent chromatin remodeler.
- PMID:31759698 maps a C-terminal SMARCB1 alpha helix that binds the nucleosome acidic patch and shows that Coffin-Siris-associated variants weaken nucleosome remodeling while preserving complex assembly, supporting direct nucleosome engagement as a mechanistic part of SMARCB1-driven mSWI/SNF remodeling.
- SMARCB1 has 49 seeded `GO:0005515` rows. These are reviewed under the protein-binding policy: the rows report real or plausible intra-BAF, histone, transcription-factor, viral-protein or AP-MS interactions, but bare protein binding is uninformative when complex membership and the specific p53/Tat/nucleosome activities are reviewed separately.
- PMID:17340523 is a wrong reference. Its cached title and abstract describe capillary isotachophoresis of alkaloids from *Fumaria parviflora* and cannot support a human SMARCB1 transcription-regulation row.
- The Human Protein Atlas v26 SMARCB1 subcellular page for `ENSG00000099956-SMARCB1` was inspected on 2026-11-30. The page reports "Localized to the Nucleoplasm (supported)" and summarizes SMARCB1 as "Mainly localized to the nucleoplasm. In addition localized to the nucleoli fibrillar center and vesicles."

## Annotation decisions

- Core molecular activity: SMARCB1 is a noncatalytic SWI/SNF-family subunit that contributes to ATP-dependent chromatin remodeling through cBAF, pBAF, esBAF and neural BAF assemblies; its conserved C terminus contacts the nucleosome acidic patch and its N-terminal winged-helix domain binds DNA.
- Core complex and location: SMARCB1 acts in nuclear chromatin as a stable BAF-family chromatin-remodeling subunit. Nucleolus/Pol I, viral-integrase/Tat and pathway-specific transcriptional effects are kept as non-core.
- Propagation pruning: the fungal Sfh1 PAINT IBD row for RSC-type complex membership should not propagate to human SMARCB1, but the ComplexPortal NAS row for the mammalian PBAF/RSC-type complex is valid because GO:0016586 covers human PBAF as well as fungal RSC.


## Human ectoderm commitment — Qu et al., bioRxiv v1 (2026-12-30)

Figure 6b shows SMARCB1 among BAF controls recovered with BRG1 in H1 cells. This co-purification does not establish direct contact with JARID2 or a requirement for SMARCB1 in ectoderm commitment. [source: DOI:10.64898/2026.12.24.776660 "BRG1 physically interacted with BAF subunits and other complexes (e.g., NuRD and spliceosome) identified in past BAF interactome studies"]

The mouse embryo experiment used transient inhibitors of the complexes (Fig. 5) and cannot resolve individual subunits. [source: DOI:10.64898/2026.12.24.776660 "Transient PRC2 or BAF pharmacological inhibition in ex utero mouse embryos disrupts ectoderm commitment."]

Extended Data Fig. 2b labels SMARCB1 in the pooled screen. The independent perturbation series tested other subunits. Co-purification and screen enrichment together do not show how SMARCB1 contributes to commitment. [source: DOI:10.64898/2026.12.24.776660 "we focused on subunits of the PRC2.2 complex (JARID2) and BAF complex (SMARCC1/BAF155 and SMARCE1/BAF57) as candidate ectoderm commitment regulators"]
