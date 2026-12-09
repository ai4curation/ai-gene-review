# ADAMTS18 curation notes

## 2026-12-09: evidence and scope

Human ADAMTS18 (Q8TE60; HGNC:17110) was fetched with the native pipeline. All 11 GOA contexts and both alternative products are preserved. The review retains seven annotations as core, keeps eye development and both platelet-regulation contexts as non-core, and refines broad metallopeptidase activity to metalloendopeptidase activity. No new annotation or removal is proposed.

ClinGen classifies the autosomal recessive microcornea-myopic chorioretinal atrophy association as Definitive (Retina panel, 2022-03-02; [CCID:004057](https://search.clinicalgenome.org/CCID:004057)). This disease association motivates the review; it does not by itself identify a molecular substrate.

## Extracellular matrix protease core

[PMID:41135673](https://pubmed.ncbi.nlm.nih.gov/41135673/) provides current target-specific evidence that supersedes older descriptions of ADAMTS18 as a protease without an identified substrate. Human endothelial cultures expressing ADAMTS18 produce fibronectin fragments, and mass spectrometry identifies internal cuts at A292–V293 and G2288–L2289. The A292–V293 peptide is markedly enriched relative to vector and E437A controls. Removing the N-terminal fibronectin assembly region accompanies impaired matrix fibrillogenesis in endothelial cultures and endothelial/fibroblast cocultures. The paper states: “We confirmed FN as a substrate of ADAMTS18”.

These are conditioned-media and cell-expression experiments, not purified-enzyme kinetics or an in vivo cleavage-site rescue. E437A retains some effects, including enrichment of the second-site fragment; it must not be described as completely inactive. Gene-expression enrichment and reduced proliferation are downstream observations, not evidence of transcription-factor activity. The extracellular matrix is the supported site of substrate action, without a claim of permanent matrix residence.

[PMID:16507336](https://pubmed.ncbi.nlm.nih.gov/16507336/) examined truncated trADAMTS-18F650, which showed negligible glycosaminoglycan affinity and low aggrecanase activity. Its abstract was available. This limited construct result establishes neither zero catalytic activity nor efficient physiological aggrecan turnover by the intact protein. Strong aggrecanase, procollagen-processing or VWF-cleavage functions of other ADAMTS family members are not imported into ADAMTS18.

## Ocular development and the corrected Knobloch attribution

[PMID:23818446](https://pubmed.ncbi.nlm.nih.gov/23818446/) reports homozygous ADAMTS18 variants, including nonsense alleles, in families with microcornea/myopic chorioretinal atrophy. Its abstract and human genetic findings support the existing eye-development annotation. The original full text was unavailable; no uninspected variant assay or ocular substrate is inferred. [PMID:24874986](https://pubmed.ncbi.nlm.nih.gov/24874986/) expands the ocular phenotype, including lens abnormalities and cone-rod dystrophy; its native cache is abstract-only. The published erratum corrects an author's name, not these biological findings.

Independent full-text mouse evidence, [PMID:27638769](https://pubmed.ncbi.nlm.nih.gov/27638769/), shows lens-capsule disruption and lens-material leakage developing between embryonic days 13.5 and 14.5; the Results and Figure 4 report intact capsules through E13.5. The knockout is a disruptive allele, not a clean catalytic-site substitution. This supports developmental involvement but does not establish that fibronectin cleavage explains the lens phenotype or every human retinal finding.

The original Knobloch attribution was corrected by the original authors in [PMID:23667181](https://doi.org/10.1136/jmedgenet-2013-101755). The publisher's opening states: “we wish to correct the record by reporting that the case was, indeed, due to a mutation in COL18A1.” This quotation comes from the [publisher letter opening](https://jmg.bmj.com/content/50/8/565), not the native cache, which contains bibliographic metadata without an abstract. The complete letter was not obtained. The correction concerns that earlier case and does not invalidate the independent ADAMTS18 MMCAT families; it is not a retraction.

## Platelet activity is fragment-specific

[PMID:19218546](https://pubmed.ncbi.nlm.nih.gov/19218546/) tests a C-terminal 385-amino-acid fragment that induces integrin-beta3-dependent oxidative platelet fragmentation and disrupts experimentally formed platelet aggregates. The native cache contains the abstract; indexed original Methods, Results and figure legends were also inspected online. Fragment administration and activated endothelial conditioned medium are distinct from an obligatory function of intact endogenous ADAMTS18.

[PMID:22386991](https://pubmed.ncbi.nlm.nih.gov/22386991/) maps thrombin cleavage of an ADAMTS18 peptide between Arg775 and Ser776. Thrombin is the protease in this conversion; the platelet-active fragment lacks ADAMTS18's catalytic region. A separate short form detected in embryonic tissue should not automatically be equated with this fragment or either annotated splice product.

The independent knockout study [PMID:27638769](https://pubmed.ncbi.nlm.nih.gov/27638769/) found no significant tail-bleeding-time association with genotype in 22 mice. That limits broad physiological claims without refuting the direct fragment assay. Compensation is a hypothesis, not an established explanation. Accordingly, both platelet-regulation rows remain supported but non-core. Neither study is marked as superseding the other because their interventions and readouts differ.

## Newer latent TGF-beta activation evidence

[PMID:40483302](https://pubmed.ncbi.nlm.nih.gov/40483302/), inspected in full text, reports tagged ADAMTS18/LAP–TGF-beta association in HEK293T cells, loss of activity with a KPFR-to-IIFI substitution, and activity of an isolated KPFR peptide relative to scrambled KRPF. The causal renal-fibrosis experiments largely use mice; human CKD observations concern expression. The wet-lab construct methods do not clearly establish accession/species merely by using a human cell host.

This supports motif-dependent release of active TGF-beta, not a mapped LAP cleavage site or catalytic-domain requirement. Docking energies are predictions, not measured affinities. The finding is retained in references and follow-up questions; it is not expanded into speculative signaling, EMT or fibrosis annotations.

## Phylogenetic evidence and reproducibility

The native `ADAMTS18-phylo.yaml` places Q8TE60 at PTN002492456, subfamily PTHR13723:SF167, in the descendant clade of the four PAINT assertions at PTN000347317. The target-specific path and retained PAINT slice were inspected independently. This is an ancestral-node argument corroborated by target experiments, not a donor-count or pairwise-similarity argument.

The report was generated with the checkout's `ai_gene_review.etl.gene_phylo` module, a shared immutable PANTHER 19.0 tree-only SQLite cache (SHA256 `73d5880ed50ffba6c4013e174d13e807b46c67cdc062bc49a1d0fdf75903cbf5`), and the exact base-revision `PTHR13723-paint.tsv` (SHA256 `fedd9b6cc46925fa7ce3ad658822159b1c275b0a1e49a567d4897b43ecf2b692`). The initial sparse checkout omitted that tracked PAINT file; it was materialized byte-for-byte and the report regenerated before use. No alignment was obtained (`alignment_columns: 0`); no residue conservation, sequence identity or coverage conclusion is made. A missing loss assertion is not experimental proof that a function could never have diverged.

## Research provenance

Native `fetch-gene` and publication caching succeeded. Falcon authentication failed, and the Perplexity fallback reported exhausted quota. No provider-named deep-research content was fabricated. This record documents manual primary-source research, with abstract-only and online-only evidence distinguished above. Source files were not edited. Incidental family refresh bytes and the untouched native seed were retained in recoverable Git objects; shared family files were restored exactly to the base revision.

The work reused one registered Orca checkout and its retained runtime. Read-only helpers assessed annotations, primary evidence and phylogenetic fidelity; the coordinator is the only writer. No repository copy, new worktree or new environment was created.

The equivalent native phylogeny invocation from that checkout is:

```sh
python -B -m ai_gene_review.etl.gene_phylo human ADAMTS18 --root . --db ../aigr-mendelian/tmp/clingen-adamts13-20261209/PANTHER19.0-PTHR13723-tree-only-73d5880ed50ffba6c4013e174d13e807b46c67cdc062bc49a1d0fdf75903cbf5.sqlite
```

## Validation

Native schema, strict authored-term validation, reference-title/text validation, GOA coverage, best-practice checks and history validation passed. The target-specific canonical quote walker verified all 27 supporting-text occurrences with no baseline, unchecked quote or failure. The online-only Knobloch correction excerpt in these notes is separate from that count. All nine PMIDs in the notes have native cache files; the repository's pathway-only markdown helper did not inspect these notes. Rendering succeeded in memory. These are target-scoped checks, not a claim that the full corpus ran locally.

The native status calculator returns `COMPLETE` with zero domain errors or warnings; this describes local curation completeness, not PR approval or merge. The first term-wrapper invocation encountered inherited `CDPATH` output in shell path resolution; clearing `CDPATH` for the validation process resolved it without a repository code change. Source bytes, `uv.lock` and the retained runtime were preserved.

## PR7992 follow-up, 2026-12-09

The broad GO:0008237 IEA/InterPro:IPR024079 row is now TOO_GENERAL, with no proposed replacement. Its own evidence supports the broad superfamily claim; the separately ACCEPTed GO:0004222 rows already entail it. Fibronectin cleavage does not justify requesting a superfamily-wide mapping change. Current actions: 7 ACCEPT, 3 KEEP_AS_NON_CORE and 1 TOO_GENERAL across the same 11 native contexts.

The optional suggestion to add negative regulation of extracellular matrix assembly is held for a dedicated participation, comparator and GO-CAM assessment; the existing extracellular matrix organization and enzyme annotations already cover demonstrated matrix remodeling. The eye-development annotation remains at its native granularity. The fibronectin substrate claim stays explicitly limited to the 2025 conditioned-medium experiments, including residual cleavage by the catalytic mutant at the secondary site.
