# Fur / PP_4730 evidence review

## 2026-12-23

Identity: UniProt Q88DT9, PP_4730, KT2440 (NCBITaxon:160488). This is distinct from Q88RL0/PP_0119, which also has a `fur` alias in the retained metadata and is assigned to Zur by RegPrecise. An alias alone cannot transfer metal specificity or targets between these loci.

The original UniProt record, GOA, Falcon report and artifacts are preserved. The original ten annotation payloads are retained. This pass changes their review decisions and supporting evidence, and proposes ferrous-ion binding separately from the unresolved zinc-binding assertion.

### Target evidence and strain limits

- [PMID:19047392](https://doi.org/10.1128/AEM.01823-08), full text cached with repository tooling: the section headed “fepA-fes promoter from Escherichia coli was regulated by Fur in P. putida KT2440 in vivo” compares wild-type and fur-deletion backgrounds. This is a KT2440 Fur-dependent reporter result on an introduced **E. coli** promoter. It does not identify a native KT2440 siderophore-promoter binding site.
- [PMID:8522528](https://doi.org/10.1128/jb.177.24.7194-7201.1995), retained abstract: purified **P. aeruginosa** Fur recognizes pchR and pvdS promoters. This supports conserved pseudomonad function by inference; it is not a KT2440 binding experiment.
- [PMID:20562273](https://doi.org/10.1128/AEM.00215-10), retained abstract: “Both bfralpha and bfrbeta were positively regulated by Fur”. The same abstract reports absence of Fur boxes. Positive bacterioferritin regulation is distinct from siderophore repression; the former reference was previously attached to the wrong core-function claim. Full-text interpretation reviewed in the annotation-reviewer consultation supports likely indirect control in KT2440R-derived strains. No specific small-RNA intermediary is established here.

### Metals and uncertainty

The former zinc-to-iron MODIFY treated two metal-binding claims as mutually exclusive. It is withdrawn. The retained UniProt cofactor statement supports inferred Mn(II)/Fe(II) binding; it does not prove that zinc cannot bind. [PMID:12177338](https://doi.org/10.1099/00221287-148-8-2449) describes chelatable/reconstitutable zinc in P. aeruginosa Fur, while [PMID:12581348](https://doi.org/10.1046/j.1365-2958.2003.03337.x) describes zinc-complex structural and spectroscopic work on that homolog. Site occupancy, physiological relevance and exact stoichiometry in KT2440 Fur remain unresolved. The zinc row is conservatively UNDECIDED and ferrous-ion binding is a separate inferred proposal.

The shared PTHR33202 family name and its Fur/Zur seeds are not proof of a wrong-gene transfer. The available family evidence does not establish a PP_0119-to-PP_4730 propagation error. No source-defect accusation is filed on that basis.

### Acquisition and validation log

An independent, read-only annotation-reviewer consultation examined all ten rows and the accessible primary literature. New publication caches were fetched through repository commands; existing caches were not refreshed. FEBA lookup for Putida/PP_4730 failed because no source was reachable and wrote no fitness artifact. Validation and final batch review are pending; the review remains DRAFT.

### Scoped review completion

The review is COMPLETE, with zinc binding explicitly UNDECIDED rather than silently resolved. The native bfralpha (PP_0482) and bfrbeta (PP_1082) expression effects are recorded in a LinkML sidecar with directness unresolved. All sixteen quotations across the review and sidecar matched local sources; the sidecar passed identity, reference and structure checks. These checks certify local consistency, not the biological inference itself.

The retained Falcon synthesis was read as a literature map. Its cross-bacterial multi-site models and oxidative-stress discussion are not taken as KT2440-specific biochemical measurements. Corrections and scope limits are recorded here and in the review; the report and its artifact remain byte-identical to their initial hashes.

An additional cached lead, [PMID:19508285](https://pubmed.ncbi.nlm.nih.gov/19508285/), concerns PerR and its retained abstract does not establish the detailed Fur site assignments discussed in secondary sources. It is retained as an inspected lead but is not used to assign KT2440 Fur metal sites.

### Regulatory-level correction during final review

The final independent review distinguished reporter output from mechanism: chromosomal bfr::rluc expression reporters establish positive Fur-dependent expression but do not resolve transcriptional versus post-transcriptional regulation. The sidecar now uses the explicit LinkML `gene_expression` level and `gene` targets, with `directness: unresolved`. The initial transcription-level draft is superseded before publication. Absence of a binding assay and absence of a resolved regulatory level are separate limitations.

## 2026-12-23 — full-text adjudication of PR review

### Zinc binding

Q88DT9 has zero cysteines, excluding a tetracysteine site but not histidine/carboxylate zinc coordination. Lewin 2002 (PMID:12177338) reports chelatable/reconstituted zinc and argues against a tightly bound structural zinc ion. Pohl 2003 [PMID:12581348, Results: X-ray absorption spectroscopy and MicroPIXE analysis](https://onlinelibrary.wiley.com/doi/full/10.1046/j.1365-2958.2003.03337.x) instead reports retained zinc after iron exchange, describing a site that “cannot be exchanged by Fe(II)”. Jacquamet 2009 [PMID:19508285, Discussion: Assignment of the structural and regulatory sites in Fur and Fur-like proteins](https://onlinelibrary.wiley.com/doi/full/10.1111/j.1365-2958.2009.06753.x) revises the original site assignments while retaining two distinct sites. The primary full texts were independently checked by the annotation reviewer and coordinator. These conflicting homolog results leave KT2440 physiological zinc occupancy unresolved; UNDECIDED records that uncertainty, not merely lack of access. Neither a surrogate-only conclusion nor physiological zinc binding is asserted.

### Bacterioferritin reporter provenance

[PMID:20562273 publisher full text](https://journals.asm.org/doi/10.1128/aem.00215-10), Methods/Mutant construction and Table 1, explicitly describes “Renilla luciferase (rluc)” reporters. It identifies SCH99/SCH109 as Fur-positive and SCH140/SCH144 as fur-deleted KT2440R derivatives. Results/Fig. 4 compares their expression. PMID:19047392 supplies earlier construction-method provenance, but the 2010 paper itself describes and uses these reporters. The unchanged local cache is abstract-only; assay details were verified against the accessible full text. Gene-expression level and binding directness remain unresolved.

### Sequence and transfer checks

The protected PTHR33202 entries/PAINT tables retained at the batch base revision support the distinct PTN002431809 (Fur) and PTN002431807 (PP_0119) grafts and the Q03456/Q9HT74 secondary-metabolite donor context. These source tables are read-only. Original annotation payloads are preserved rather than manually backfilling missing WITH/FROM into the older Fur seed.
