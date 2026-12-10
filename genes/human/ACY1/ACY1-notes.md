# ACY1 curation notes

## 2026-12-08 — primary-source review

The native fetch seeded 34 annotation contexts for human ACY1 (UniProt Q03154), with four alternative products and no NOT annotations. The source identities, partners, evidence codes and reference identifiers are preserved. Eleven existing publication caches were materialized from the current main revision and verified unchanged before research. Missing papers and the three Reactome records were fetched through the native helpers.

The requested Falcon research attempt failed authentication; its Perplexity-lite fallback reported insufficient quota. No provider report was produced. These notes record manual primary-source research and distinguish the local abstract-only caches from full text inspected separately online.

### Catalysis and the functional dimer

ACY1 hydrolyzes free N-alpha-acyl-L-amino acids, releasing the amino acid and a carboxylate. This is distinct from removal of an N-terminal residue from a peptide, deacetylation of an intact protein, or deacetylation of a lysine side chain. The upstream release of an N-acyl amino acid by APEH does not make ACY1 a protein deacetylase.

[PMID:12933810, Essential roles of zinc ligation and enzyme dimerization for catalysis in the aminoacylase-1/M20 family](https://pubmed.ncbi.nlm.nih.gov/12933810/) examines human ACY1 with crystallography and mutagenesis. Its abstract states that catalysis “occurs at the dimer interface.” The primary full text was inspected separately through the author-uploaded paper: the structural preparation contains a degraded T347G zinc-binding domain, so it should not be described as a crystal structure of the intact wild-type dimer. The functional complementation experiments supply the evidence that the active site receives a contribution from the partner subunit. The native publication cache remains abstract-only.

[PMID:18222180, N-acetylamino acid utilization by kidney aminoacylase-1](https://pubmed.ncbi.nlm.nih.gov/18222180/) measures human and porcine enzyme substrate kinetics and tests cellular utilization in porcine LLC-PK1 renal epithelial cells. The latter experiments demonstrate use of N-acetylmethionine and N-acetylleucine in place of the corresponding free amino acids. They support a renal salvage interpretation together with human enzyme and deficiency evidence, but do not identify an ACY1 transport activity or constitute experiments in human renal cells. Table 1 and Figures 1–4 were inspected in an indexed copy of the primary paper; the native cache contains only the abstract.

[PMID:18341290, Probing the acyl-binding pocket of aminoacylase-1](https://pubmed.ncbi.nlm.nih.gov/18341290/) supports substrate discrimination by the acyl-binding pocket. The enhanced N-benzoylamino-acid activity of the engineered T347S variant is not a physiological substrate preference established for wild-type human ACY1. Access was limited to the abstract.

The specific free-formylmethionine annotations require their own reaction and ortholog evidence. UniProt records RHEA:17781 as hydrolysis of free N(alpha)-formyl-L-methionine, with rat Q6AYS7 as the source. The formyl-norleucine analogue mentioned in PMID:12933810 does not by itself verify that precise substrate, and neither reaction is peptide deformylation.

### Localization and organismal context

[PMID:8394326, Human aminoacylase-1. Cloning, sequence, and expression analysis of a chromosome 3p21 gene inactivated in small cell lung cancer](https://pubmed.ncbi.nlm.nih.gov/8394326/) explicitly reports cytosolic localization by flow cytometry. The native abstract is sufficient to identify the stated result, although the detailed localization protocol was not inspected. Cytosol is the core location; this does not assert that ACY1 is never detected outside cells.

[PMID:16465618, Mutations in ACY1, the gene encoding aminoacylase 1, cause a novel inborn error of metabolism](https://pmc.ncbi.nlm.nih.gov/articles/PMC1380284/) and [PMID:16274666, Aminoacylase I deficiency: a novel inborn error of metabolism](https://pubmed.ncbi.nlm.nih.gov/16274666/) link loss of enzyme activity to increased urinary N-acetyl amino acids. The first study's primary Methods and Results were inspected online; both native caches are abstract-only. Heterogeneous clinical findings do not establish a specific neuronal developmental mechanism or warrant additional developmental-process annotations.

[PMID:33591955, Proteomic profiling reveals biomarkers and pathways in type 2 diabetes risk](https://doi.org/10.1172/jci.insight.144392) includes functional work in addition to association analyses. Cached full text and Figure 5 show that added purified ACY1 can deacetylate endogenous substrates in isolated human plasma, and mouse gain-of-function experiments affect circulating metabolites. These experiments do not establish the normal secretion route or whether physiological catalysis occurs primarily in plasma versus tissues. The disease association is not used to assign a diabetes-related process to ACY1.

### Annotation boundaries and source records

The GO-CAM index at the intake revision contained no Q03154 entries. The one core function can use the existing aminoacylase activity, amino acid metabolic process and cytosol terms. No additional annotation is needed merely to repeat these functions or to enumerate zinc binding as a separate core activity.

The native Reactome citations are [R-HSA-5433074](https://reactome.org/content/detail/R-HSA-5433074), [R-HSA-5579081](https://reactome.org/content/detail/R-HSA-5579081), and [R-HSA-9753944](https://reactome.org/content/detail/R-HSA-9753944). They describe a cytosolic ACY1 dimer. The last summary calls NAC deacetylation a proposed mechanism. These records support the location assertions being reviewed; their pathway titles are not used to manufacture new xenobiotic-detoxification or drug-response annotations. The defective-ACY1 reaction is interpreted as disease context, not as a normal loss of catalytic function.

Interaction-screen observations and extracellular-vesicle detections require source-specific assessment. Physical association alone does not establish an adapter, regulator, transporter or telomere function. Supported generic binding may be retained as non-core under the standing campaign exception; an inaccessible original assay remains explicitly uncertain. Functional homodimerization has independent biochemical support, but that support does not mean every original interaction-screen experiment was reconstructed.

The existing PAINT annotation is a phylogenetic inference. Human ACY1 appearing among its descendant evidence sources is legitimate experimental grounding, not circularity. The number of listed donors is not used as a quality measure.

## Completed annotation assessment

All 34 native contexts are reviewed: 16 ACCEPT, 13 KEEP_AS_NON_CORE, 2 MODIFY and 3 UNDECIDED. No NEW annotations are proposed. The two refinements are cytoplasm to cytosol and generic hydrolase to aminoacylase activity, supported by independent human experiments. All native fields and alternative-product records are preserved.

[PMID:15938642, Purification and characterization of enzymes involved in the degradation of chemotactic N-formyl peptides](https://doi.org/10.1021/bi050191o) explicitly distinguishes rat APEH, which releases free N-formylmethionine from the peptide, from aminoacylase IA, which hydrolyzes that free substrate. Reviewed rat UniProt Q6AYS7 ties this experiment to RHEA:17781; the human source records explicitly make the ortholog transfer. GO:0008463 describes the free-amino-acid reaction, whereas GO:0042586 describes peptide deformylase activity. The native rat-study cache is abstract-only; no direct human assay is claimed.

Source-specific IntAct records verify 12 heteromeric associations and four self-association studies; BioGRID interaction 1439213 supplies the fifth self-association study. The relevant interaction identifiers and original PMIDs are recorded in the individual review reasons. These database experiments support the reported pairs, not the partner proteins' biological roles in ACY1. The TERF1 pair remains UNDECIDED because its original supplementary result and assay provenance were not resolved.

An indexed primary protein table for PMID:19056867 explicitly identifies ACY1 in a urinary-exosome preparation; it is retained as a non-core detection. No table-number or peptide-count interpretation is asserted because the column headers were not recovered. The ACY1 entries in the supplementary material of PMID:23533145 and PMID:21082674 remain inaccessible. Those source-specific annotations remain UNDECIDED; this does not deny the independently observed vesicle association or assert that the original curators erred.

Source access: [IntAct Q03154 query](https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/id:Q03154?format=tab27); [BioGRID ACY1 self-interaction](https://thebiogrid.org/interaction/1439213/acy1-acy1.html); [rat UniProt Q6AYS7](https://www.uniprot.org/uniprotkb/Q6AYS7/entry). API records were inspected in memory; only compact identifiers and provenance notes were retained. Native PANTHER family metadata and seven reviewed-member entries were fetched once as the shared PTHR45892 cache. The PAINT node placement was not independently reconstructed, and no node-placement error is asserted.

## Hosted-review follow-up — 2026-12-08

The current user-supplied AGENTS instruction says: "if the term is too general, then MODIFY should be used, with a proposed replacement term for the correct specific function." The cytoplasm-to-cytosol and hydrolase-to-aminoacylase decisions follow that explicit task instruction and the independent human evidence already cited. This is a scoped exception to the stricter own-row-evidence rule in CLAUDE.md and projects/CYTOPLASM.md; it does not amend repository-wide policy or claim a new maintainer ruling. The original electronic mappings support only their broad source terms. They are preserved as source identities, while the review's independent evidence supports each refinement.

The RHEA:17781 review entries now quote the native human UniProt CATALYTIC ACTIVITY block, including its Q6AYS7 ortholog evidence tag. The section locator is derived by the native record-section helper. This makes the rat-to-human transfer inspectable without presenting it as direct human substrate evidence.

PMID:15938642 remains abstract-only in the immutable native cache, and the full original paper was not retrieved. Its reference-level full_text_unavailable flag therefore remains true. Matching an abstract quotation does not establish full-text access; the excerpts are nevertheless verified against the cache.

The extracellular-exosome action split is retained: one source-specific detection is verified and two original supplementary results remain inaccessible. This follows the user's instruction to retain uncertainty when relevant evidence cannot be accessed. The existing warning is reported rather than suppressed. Homodimerization remains part of the single catalytic core mechanism, with the dimer-interface evidence in its description and supporting text. A separate generic complex term would add little specificity, and no specific ACY1 complex term was established.

A targeted QuickGO check found the narrower candidate [GO:0043102 amino acid salvage](https://www.ebi.ac.uk/QuickGO/term/GO:0043102), defined as producing an amino acid from its derivatives without de novo synthesis; GO:0006520 is an ancestor. The chemistry is compatible with ACY1, but the current human/porcine study establishes enzyme specificity and confines cellular uptake/utilization experiments to porcine LLC-PK1 cells. Its salvage interpretation is supportive rather than a demonstration of the normal human physiological setting. Comparator queries found no salvage or descendant annotation for human ACY1, ASPA or ACY3. This absence is not treated as a curation oversight. The broad native amino-acid metabolic-process assertion is retained, and the candidate is recorded for further assessment rather than asserting a new specific process on chemistry alone. No exhaustive absence of a more specific term is claimed.

The shared PTHR45892 metadata and seven-member cache are retained as a small reproducible record of the family lookup used during the IBA assessment. They identify the retrieved family context and are not cited as proof of the PAINT ancestral-node placement, which was not independently reconstructed.


## ACY1 PR 7968 scoped action provenance — 2026-12-08

This entry clarifies the source of the instructions described in the preceding hosted-review note. During this curation session, the user supplied a complete instruction block directly in the conversation, headed `# AGENTS.md instructions for /Users/cjm/orca/workspaces/ai-gene-review/aigr-mendelian`. The governing source was that user message, not a filesystem read or dereferencing of the repository's `AGENTS.md` symlink. The supplied text included:

> if the term is too general, then MODIFY should be used, with a proposed replacement term for the correct specific function.

It also directed the review to:

> always use a holistic synthesized picture of the gene function that you have obtained from your research.

That supplied instruction block did not contain the later 2026-11-14 own-row-evidence restriction or the propagated-cytoplasm-row prohibition present in the checked-in policy. The repository default is acknowledged: `CLAUDE.md` requires the original row's own evidence for refinement, and `projects/CYTOPLASM.md` assigns a propagated cytoplasm row to `TOO_GENERAL` when a narrower location is already asserted. Under those defaults alone, the reviewer's requested actions would follow. The filesystem symlink establishes what a repository file contains; it does not determine what the user separately supplied in the curation conversation.

For this ACY1 review, the supplied instructions are applied to two native assertions: zero-based row17, GO:0005737 -> GO:0005829, and row25, GO:0016787 -> GO:0004046. Each remains MODIFY on independent, explicitly cited human evidence: PMID:8394326 for cytosolic localization; PMID:12933810 and PMID:1707030 for aminoacylase activity. Both replacements already occur among the native annotations and in the accepted core description. The electronic sources retain their original identities and support only their broad terms; this does not reinterpret the InterPro or UniProt mappings as more specific than they are.

This documents the curator's application of the direct user instructions to these two rows only. It neither changes the repository-wide default nor claims a newly issued general maintainer ruling. The action choices do not depend on a validator pass: a propagated-row cytoplasm-policy diagnostic can still describe the default-policy deviation. The row reasons state the biological argument; this note records the instruction provenance. No NEW annotation, evidence-code change, source reassignment or publication-cache edit is involved.
