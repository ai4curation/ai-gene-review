# AKT2 review notes

## Initial notes, superseded by the 2026-12-29 reassessment

The following initial judgments are retained as historical notes. The later reassessment supersedes the blanket binding removals and the unresolved lipid/activator decisions.

Deep research via falcon/perplexity-lite failed (no provider keys); research from cached publications and UniProt.

- Ser/Thr kinase, kinetics [source: PMID:16540465 "AKT/PKB is a phosphoinositide-dependent serine/threonine protein kinase"]
- Insulin-specific role in human muscle [source: PMID:16814735 "IRS-1 and Akt2 were required for myoblast differentiation and glucose metabolism, whereas IRS-2 and Akt1 were dispensable."]; lipid metabolism attributed to Akt1 in abstract [source: PMID:16814735 "A key role of IRS-2 and Akt1 in lipid metabolism was revealed"] -> lipid IMP rows UNDECIDED.
- Substrate PKP1 [source: PMID:23444369 "Phosphorylation was mediated by Akt2 at four motifs within the plakophilin 1 N-terminal domain."]
- Localization: cytosolic soluble kinase; PH domain recruits to PM inner leaflet (UniProt, by similarity: "Through binding of the N-terminal PH domain to phosphatidylinositol (3,4,5)-trisphosphate ... recruited to the plasma membrane."); nuclear pool in myoblasts [PMID:17565718]; nuclear degradation via TTC3 [PMID:20059950]. Not a cell-surface (extracellular-exposed) protein.
- Protein binding rows (24) removed per policy.
- "molecular function activator activity" EXP from crystal structure paper PMID:12517337: UNDECIDED (no supporting content in abstract).

## 2026-12-29: complete native-context reassessment

All 92 native annotation contexts and both human alternative products are preserved. Two independent annotation audits and a subsequent core synthesis replace blanket binding removals with source-specific judgments. The original PKP1 localization quote is no longer used to localize AKT2; all three cytoplasm contexts consistently retain the broader supported compartment. See [manual research](AKT2-deep-research-manual.md) for primary links, model boundaries, provider failures, and cache limitations.

The protein-binding decisions distinguish true but uninformative associations from demonstrated kinase-substrate or HSP90-client functions. The PLOS Hem-1 Figure 3A contains an AKT2 mass-spectrometry identification; the refreshed TRAF6 primary text explicitly includes AKT2. Proteome-scale edges and inaccessible partner-level experiments remain UNDECIDED, without alleging curator misattribution. The EF2 interaction is not upgraded to an unproven AKT2 phosphorylation reaction.

Full primary research resolves human myotube lipid effects, kinase-versus-noncovalent-activator activity, adipogenesis, PERK regulation and the mouse stromal mammary-differentiation context. Native experimental and transfer evidence identifiers are unchanged. The short uncached quotes in the lipid and structural-paper rows use supporting_text_fulltext and are manually checked; they are not represented as canonical-cache-verified quotes.

- PMID:16814735: Results p92: Palmitate uptake and beta oxidation; Figure 3C-D. Web text lines44-47. Sources: https://www.academia.edu/13455713/siRNA_based_gene_silencing_reveals_specialized_roles_of_IRS_1_Akt2_and_IRS_2_Akt1_in_glucose_and_lipid_metabolism_in_human_skeletal_muscle. Reviewed full article transcription. Short quotations reconstruct ordinary PDF line-wrapped words after removing discretionary hyphens; scientific prose is extracted from interleaved two-column OCR. Parent independently confirmed the same passage.
- PMID:12517337: Results and Discussion: Structure Determination and Overall Fold, p22. Full structural/kinetic paper and Methods read. Sources: https://www.sciencedirect.com/science/article/pii/S0969212602009371; https://www.academia.edu/129286374/Crystal_Structure_of_an_Inactive_Akt2_Kinase_Domain. Short exact assay passages inspected in publisher text and full article transcription. Canonical cache is abstract-only; use supporting_text_fulltext.

The kinase core is a single ATP-dependent serine/threonine phosphorylation activity directly participating in insulin receptor signaling. The broad PANTHER family label is retained exactly, PAINT donor self-seeding is not circular, and no NEW annotation is proposed. The pinned GO-CAM index has no P31751 match; this is not treated as a pathway-completeness gap.

### Project-specific binding policy and advisory warnings

The standing instruction in [CLINGEN_MENDELIAN](../../../projects/CLINGEN_MENDELIAN.md#curation-instructions) overrides the generic annotation-reviewer informational-exclusion policy: seven supported bare protein-binding contexts remain KEEP_AS_NON_CORE, four have evidence-backed specific replacements, and thirteen inaccessible partner-level contexts remain UNDECIDED. The generic binding-policy warnings are expected. Broad cytoplasm is consistently TOO_GENERAL under the [cytoplasm policy](../../../projects/CYTOPLASM.md): the retained located_in cytosol claim entails all three unqualified located_in cytoplasm contexts. This does not narrow their original source evidence or label the compartment biologically peripheral. The core retains cytosol and the cytoplasmic side of the plasma membrane. The manual research document is a source-navigation and synthesis guide; the review cites the primary evidence directly, so the uncited-research-file advisory is also expected. DRAFT is the native computed status and does not imply unreviewed PENDING rows.

### Final source-scope check

The IBA intracellular-signaling assertion remains ACCEPT at its PAINT ancestral-node scope; independent PI3K-pathway evidence is not substituted into that source. All three plasma-membrane contexts remain ACCEPT at their original scope, while the core independently describes cytoplasmic-side recruitment. The broad kinase refinement is grounded in native InterPro IPR008271 and mouse Akt2; the protein-phosphorylation refinement is the chemical interpretation of the original kinase-family assertion. The HSP90 refinement identifies the native P08238 partner rather than assigning a new activity from association.

The [author-uploaded Akt overview](https://www.researchgate.net/profile/Anne-Fernandez-2/publication/50834071_Akt1_and_Akt2_Differentiating_the_action/links/0912f503f9e6502865000000/Akt1-and-Akt2-Differentiating-the-action.pdf) was accessed during final QA: p652 lines99-103 describe PH-dependent membrane recruitment, p653 lines162-180 discuss nuclear AKT2, and p654 lines232-237 discuss mammary differentiation. This web access is distinct from the correctly abstract-only canonical cache; no full PDF is committed.


### 2026-12-29: PR10811 evidence follow-up

This follow-up supersedes the earlier ACCEPT decision for broad intracellular signal transduction. GO:0035556 is TOO_GENERAL because the retained GO:0043491 replacement already entails it; the valid PAINT assertion and SUPPORTS_TRANSFER judgment are preserved. Term granularity does not establish an erroneous ancestral node.

The five Reactome cytosol contexts now cite the retained Human Protein Atlas IDA localization (GO_REF:0000052). Cached reaction prose does not specify a cytosol compartment and is no longer presented as localization evidence. The ruffle-membrane reasons no longer contain the unrelated cell-cortex sentence.

The live [PLOS Figure 3A](https://journals.plos.org/plosbiology/article/figure/image?id=10.1371%2Fjournal.pbio.0040038.g003&size=inline) was visually rechecked: the AKT2 mass-spectrometry identification is a label in the Hem-1(1114) immunoprecipitate lane. This label is absent from the cached body text. The review now quotes the cached description of the panel and explicitly requests figure-aware evidence capture; it does not confuse Figure 5 phospho-Akt readouts with the Figure 3A identification.

The clean publisher full texts were rechecked for [PMID:16814735](https://www.sciencedirect.com/science/article/pii/S1550413106001276), Results p92/Figure 3C-D p93, and [PMID:12517337](https://www.sciencedirect.com/science/article/pii/S0969212602009371), Results p22. Uptake is a verified paraphrase with an explicit source-location request, replacing the orphan quotation. The oxidation excerpt names basal oxidation; the kinase excerpt is a complete sentence, with the following crosstide assay identified in the request. These uncached passages remain separate from canonical quote-validation totals. The requests make their source locations and measured conditions explicit and do not change the three actions.

PMID:21979934 now has a finding connecting the p.Glu17Lys description to constitutive membrane recruitment and insulin-independent signaling. The independent core inner-plasma-membrane location remains documented without a NEW annotation solely to remove an advisory. Machine-fetched publication files are unchanged in this follow-up; their full-text provenance-field limitation remains a tooling concern.
