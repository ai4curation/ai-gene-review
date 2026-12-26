# Aromatic-pathway regulator evidence: batch 10

Date: 2026-12-21. Reference organism: Pseudomonas putida KT2440.

| Regulator | Annotation outcome | Target and pathway evidence |
| --- | --- | --- |
| CatR / PP_3716 / Q88GK5 | Complete 13 original rows. Retain activator function; accept four protein-DNA complex rows for the functional DNA-containing promoter assembly. Correct source attributions and the 1997 footprinting assay. | One catBCA promoter relationship, directness unresolved for KT2440. PRS2000 binding/transcription experiments are separated from KT2442 cat-gene expression context. Catechol catabolism is regulated context, not catalytic participation. |
| TtgR / PP_1387 / Q88N29 | Complete five original rows. Refine DNA binding through its own HTH plus multidrug-repressor family source. Retain generic TF activity at source-supported granularity. Add composite repressor activity as IC from existing binding and negative-regulation annotations. | DOT-T1E operator/repression evidence supports a conserved molecular role. No native KT2440 binding-plus-function edge is asserted. The KT2440-like R176G substitution alters phloretin high-affinity binding and weakens phloretin-triggered operator release; naringenin binding and chloramphenicol/naringenin operator release are retained. |

No new CatR autorepression or dimerization annotation is made. The classic papers do not establish a separate native catA promoter or native pheBA target. TtgB pump phenotypes and ECF-10 perturbation do not become TtgR ligand or direct-target claims. A KT2440 ttgR-deletion thesis abstract is recorded as a lead, avoiding an absolute claim that the protein has never been perturbed.

## Validation and evidence limits

Both scoped gene validations and the CatR LinkML sidecar pass. **70 cached quotations verify**, with no failed or missing-source quotations. Four GO:0032993 excerpts across annotation reviews are directly attributed to the ontology and reported unchecked by the cached-source validator; the current QuickGO comment was manually checked. The CatR Figure 4 caption excerpt is attributed to PMID:9079907 using supporting_text_fulltext, whose uncached status is explicit. Automatic quote matching does not certify these external excerpts.

All **18 original annotation payloads** and **19 protected source/artifact files** match the baseline. Existing provider research, UniProt/GOA and publication files were not edited or regenerated. The existing abstract-only cached record for PMID:18156252 was restored from existing Git history, not rewritten. Eleven history records accompany this batch, including review follow-up. Independent annotation-reviewer consultation found no biological blocker and strengthened the primary Figure 4 quotation.

The retained Python 3.12 runtime produces compatibility advisories against the project's 3.13 request. Validators also note that annotation rows now cite primary sources rather than the available provider report; the report remains referenced and assessed with explicit limits. FEBA was unavailable and no fitness artifact or negative phenotype was inferred. No full-corpus validation is claimed. Shared cache/project-status updates are separate from this content PR.

## Capacity

Before intake, measured campaign allocation was **23.45 GB** across three unfinished workstreams. This Orca-managed sparse checkout adds a fourth, based on `1afd7b370f9394de2f80460fd894e387afe29311`. At delivery the measured allocation is **24,507,276 KiB (25.10 GB)**, counting shared Git/runtime once and including the research-client checkout and retained client environments. This is file allocation, not APFS physical free-space recovery.

## PR review follow-up

Narrowed the ligand caveat to the experimentally supported phloretin high-affinity/stoichiometry effect and added exact residue and retained-response quotations. This supersedes the earlier blanket affinity caution without relabelling engineered DOT-T1E measurements as assays of native KT2440 protein.

The first follow-up recorded the CatR CC issue as exportable, unreported PROBABLE/CHECK source queries (withdrawn by the scope correction below): three CollecTF rows and one PANTHER/TreeGrafter row. The dated full GO comment is reproduced in gene notes while evidence still cites the ontology directly. This is a cross-corpus issue for [COLLECTF_EVALUATION](../../COLLECTF_EVALUATION.md), not a claim of an isolated wrong-gene slip. Sibling decisions (including CERSP/dorR, ECOLI/narL and PSEAE/brlR) should be assessed consistently when revisited; no bulk change is included here.

A second review follow-up corrects the CollecTF export resource to the existing COLLECTF enum value (three reviewed assertions covering four source rows) and explicitly records the impaired phloretin-triggered operator release of R176G. The PANTHER propagation query was separate at that stage.

## 2026-12-22 ontology-scope correction

The four CC rows are now ACCEPT: primary promoter-binding evidence supports functional assemblies containing both CatR and DNA. The GO comment excludes protein-only TF complexes classified solely by DNA-binding activity; it does not exclude DNA-containing regulatory assemblies. GO:0034206 enhanceosome, an is_a child of GO:0032993, explicitly contains TFs and enhancer DNA and confirms that distinction. This is an ontology-scope example, not a proposed bacterial enhanceosome annotation.

The three CollecTF and one PANTHER source queries are withdrawn; no upstream report was sent. This supersedes the earlier follow-up decisions above and is consistent with the concurrent PcaR, NtrC and RpoN corrections. PRS2000/KT2440 evidence boundaries and the TtgR review are unchanged. Scoped validation and independent annotation-reviewer consultation pass; the current quote count is 70 cached matches and four external ontology excerpts unchecked.
