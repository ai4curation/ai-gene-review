# CIITA review notes

## Biological synthesis

CIITA supplies transcriptional coactivation rather than sequence-specific promoter recognition. Its interactions with RFX and the basal factor TAF9 link promoter-bound regulatory machinery to MHC transcription. Human complementation, promoter assays and interaction experiments support MHC class II biosynthesis as the dominant role, with positive MHC class I regulation also directly tested in the NLRC5 study. A single organizing coactivator core retains both contexts ([PMID:8402893](https://pubmed.ncbi.nlm.nih.gov/8402893/), [PMID:9171108](https://pubmed.ncbi.nlm.nih.gov/9171108/), [PMID:10938133](https://pubmed.ncbi.nlm.nih.gov/10938133/), [PMID:20639463](https://pubmed.ncbi.nlm.nih.gov/20639463/)).

CIITA also has directly measured biochemical capacities. The 2013 study tests phosphorylation of H2B Ser36, TAF7 and RAP74, with matched extract controls, in-gel denaturation/renaturation, a human-cell preparation, contaminant assessment and a TAF1-negative immunoblot. Its Methods, Results and supplementary legends also describe acetyl-CoA-dependent H3/H4 acetylation. These observations support the existing kinase annotations and one new histone acetyltransferase annotation. They do not demonstrate the complete proposed sequence of TAF7 release and transcription initiation in living cells. The original 2001 acetyltransferase article remains abstract-only in available access; the later actual assay supplies independent support ([PMID:24036077](https://pubmed.ncbi.nlm.nih.gov/24036077/), [PMID:11172716](https://pubmed.ncbi.nlm.nih.gov/11172716/)).

The original GTP-binding study was recovered only as journal page 1402 after three pages of an unrelated article. The page has the matching title, authors and complete Figure 1 legend. In-vitro-translated and immunoprecipitated CIITA is tested for GTP binding with RasQ61L, NF-YA, motif-mutant and protein-expression controls; COS7 nucleotide labeling is a separate assay. Independent review inspected the actual figure pixels. This supports one new GTP-binding MF, without claiming that the uninspected Methods footnotes or later nuclear-import Results were read. Nucleotide labeling alone does not establish GTP-versus-GDP selectivity, and no GTPase or new import-process annotation is proposed ([PMID:10464099](https://pubmed.ncbi.nlm.nih.gov/10464099/)).

Both new molecular functions were compared with the original terms using typed ontology ancestry. Neither adds an ancestor or descendant of existing coverage, and the two proposed MFs are not ancestors of one another. No new process is proposed. The exact selected GO-CAM index has no CIITA activity hit; absence is not used as a reason to manufacture process coverage.

## Source and product boundaries

All 47 original source objects, including the NOT DNA-binding assertion, qualifiers, evidence codes and supporting entities, are preserved. The four fetched products retain their exact identities and sequence notes. Full-length 1130-residue constructs and tested fragments are described at the source’s scope; they are not silently mapped to every current product. The 2013 source inconsistently calls Sf9 cells Drosophila in its Results, while its Methods identify Spodoptera. The latter is the correct host identity, and no source typo is propagated.

Supported generic binding is retained as non-core under the campaign policy. More precise classes are used when the demonstrated partner and actual term definition support them: RFX5 binding is regulatory Pol II transcription-factor binding, SIRT1 binding is histone deacetylase binding, and the TAFII32/TAF9 assay is basal Pol II initiation-factor binding. The TAF9 refinement does not assert that TAF9 can never contact DNA. ZXDA–ZXDC experiments include complex-dependent association rather than uniformly purified binary affinity, and their zinc fingers or promoter occupancy do not by themselves establish sequence-specific DNA recognition ([PMID:16600381](https://pubmed.ncbi.nlm.nih.gov/16600381/), [PMID:17493635](https://pubmed.ncbi.nlm.nih.gov/17493635/), [PMID:21890893](https://pubmed.ncbi.nlm.nih.gov/21890893/)).

The collagen/HDAC2 study is available as a complete authentic abstract and a publisher culture-system preview, but full Results and panels were not recovered. The abstract positively reports CIITA–HDAC2 co-immunoprecipitation, deacetylation, altered promoter recruitment, reporter activity, quantitative PCR and RFX5 association. Those observations support the retained context-dependent repression and binding annotations, with exact product-to-cell assignments left unspecified. HDAC2 antagonizes CIITA; it is not demonstrated to be a recruited enzyme executing CIITA-mediated collagen repression ([PMID:19041327](https://pubmed.ncbi.nlm.nih.gov/19041327/)).

PML-body localization is retained as a contextual pool alongside diffuse nuclear CIITA. The PML partner isoform II remains explicit. Selected HPA HEL and U251MG images independently support nuclear enrichment, with an additional HEL cytosolic pool. Reactome explicitly places its human CIITA output entity in nucleoplasm; the event does not make CIITA a catalyst of its own production ([PMID:23007646](https://pubmed.ncbi.nlm.nih.gov/23007646/), [Reactome:R-HSA-1031716](https://reactome.org/content/detail/R-HSA-1031716)).

The antiviral study distinguishes CIITA-dependent transcription from downstream CD74 p41 protease-related effects. The newer HCMV study independently corroborates CIITA-dependent HLA-II expression and shows viral pUS28 antagonism, including reciprocal association after lysate mixing; neither source makes CIITA a direct antiviral protease inhibitor ([PMID:32855215](https://pubmed.ncbi.nlm.nih.gov/32855215/), [PMID:40608405](https://pubmed.ncbi.nlm.nih.gov/40608405/)).

## Identifier correction and antibiotic-response scope

The original PMID:107465 is preserved exactly, but official MGI reference J:107465 resolves to PMID:16280321. The exact MGI Ciita GO:0046677 ISO record uses that MGI reference and human P33076. This is an authenticated namespace correction, not a guess from a paper title. The original PMID itself concerns cerebellar glia.

Selected actual Methods, Results and the Figure 2 legend of the corrected source show that Hsp90 inhibition suppresses IFN-induced CIITA transcripts and promoter activity through upstream signaling. The GO response-to-antibiotic definition explicitly includes changes in gene expression. The curation concern is therefore participation by the regulated CIITA protein, not exclusion of transcriptional responses from the term. Expression of CIITA is the response readout in this experiment; it does not alone establish that CIITA performs the antibiotic-response step. The source-specific assertion is marked over-annotated without claiming a universal negative biological capability ([PMID:16280321](https://pubmed.ncbi.nlm.nih.gov/16280321/)).

## Provenance and review process

The genuine normal intake and publication retrievals are preserved. Falcon timed out after 90 seconds, and the configured Perplexity fallback returned HTTP 401 for insufficient quota. No provider output was fabricated. Manual primary research and two bounded independent consultations supplied the source assessment.

Current donor records and matching ARBA conditions are authenticated. The curated PAINT node is supported by actual target biology, while its historical tree, MSA and IBD placement remain uninspected. Neither donor count nor target self-inclusion is treated as a propagation failure. The compact source-evidence file holds record identifiers, URLs, hashes, definitions and scoped provenance; complete primary responses and literal donor records remain in the temporary audit packet. File citations contain no self-quoted authored claims. Primary quote strings are allocated only in the review YAML and are not repeated in this notes file or artifact metadata.

Normal validation, calculated status and rendering are run in the isolated genuine tooling workspace before the packet is sealed. Publication and history creation remain separate from this temporary review packet; campaign completion requires the qualifying review and merge.

## Session 2026-12-24: completing the draft (antigen-presentation batch)

Picked up as part of the ADAPTIVE_IMMUNITY antigen-presentation slice, where CIITA
was the one MHC class II anchor gene that already had a review. The draft was found
to be substantially complete — all rows actioned, description written, 27 references
reviewed — so this session only closed the gaps rather than re-reviewing it.

**One GOA row was unreviewed.** `GO:0005515` protein binding, IPI, PMID:16600381,
partner `UniProtKB:Q2QGD7` (ZXDC) appears **twice** in `CIITA-goa.tsv`: once assigned
by UniProt (2009-07-03) and once by IntAct (2026-07-25). The review carried only one
of the two. A row was added for the second so that every line in the GOA file has an
entry, as `CLAUDE.md` requires. Per the action-consistency rule, rows sharing a term
reinforce each other and a duplicate is never removed *as* a duplicate, so the new row
takes the same action and the same reasoning as its counterpart. After the addition the
review and the GOA file agree exactly in both directions (no row in one and not the
other).

**The bare protein-binding rows were deliberately left as `KEEP_AS_NON_CORE`.**
`just validate human CIITA` emits five `protein_binding_policy` warnings for them. These
are expected and must not be "fixed": CIITA is a ClinGen Mendelian gene (listed in
`projects/CLINGEN_MENDELIAN.md`, HGNC:7067, MHC class II deficiency, AR, Definitive),
and `CLAUDE.md` records that project's standing instruction that supported generic
binding may remain `KEEP_AS_NON_CORE` when no evidence-backed specific function is
available, that the generic validator still warns, and that the computed status is to be
retained and reported. The computed status is therefore reported as-is, with the
warnings present.

**The two `NEW` rows were re-checked rather than taken on trust**, because their stated
rationales hedge about which pages were inspected. Both hold:
- `GO:0004402` histone acetyltransferase activity — its quote is verbatim in
  PMID:24036077, which **does** have full text cached
  [source: PMID:24036077 "Purified CIITA retains its HAT activity"].
- `GO:0005525` GTP binding — its quote is verbatim in PMID:10464099, which is
  abstract-only, but the paper's own title asserts the finding
  "GTP binding by class II transactivator: role in nuclear import." (PMID:10464099),
  and a cached title is checkable text for quote validation.

**`CIITA-phylo.yaml` was generated** (`just phylo human CIITA`); it was absent before.
No IBA row in this review is overruled, so no tree citation was required, but the
extract is now on disk for anyone revisiting those rows.

**Provider deep research remains unavailable.** The earlier session recorded Falcon
timing out and the Perplexity fallback returning HTTP 401 for insufficient quota. The
same holds in this container: there is no `PERPLEXITY_API_KEY`, `FUTUREHOUSE_API_KEY` or
`OPENAI_API_KEY`, and an OpenScientist run was attempted and died on timeout without
producing output. No provider file was fabricated, here or previously.


> **Correction (2026-12-31): provider deep research was not run, not unavailable.**
>
> The statement above is wrong on its central point and is corrected here rather than quietly
> rewritten, because it is a claim about how this review was produced. A working deep-research
> provider **does** exist in this repository and needs no additional API key:
> `just deep-research-claude-code <organism> <GENE>` (the `deep-research-claude-code` recipe in
> `project.justfile`, which runs `scripts/deep_research_wrapper.py` with the `claude-code` provider
> against the local Claude Code login). The provider is demonstrated by artifact rather than by
> assertion, and by merged artifacts rather than by an unmerged sibling pull request: `main` already
> carries 80 `*-deep-research-claude-code.md` files.
>
> **The accurate statement is that provider deep research was never run for this gene — not that it
> was unavailable.** The distinction matters: as written, the note tells a later curator that the
> tooling was broken, when in fact a documented step of the review workflow was skipped.
>
> **Why it was skipped.** The reviewing session confirmed that no `PERPLEXITY_API_KEY`,
> `FUTUREHOUSE_API_KEY` or `OPENAI_API_KEY` was set and concluded from those absences that no
> provider worked, without ever enumerating the available `just` recipes. That is a clean negative
> obtained from the wrong query — which reads like a finding and is not one, and is the specific
> failure this project's own guidance warns about.
>
> **What is unchanged.** No file was ever fabricated under a `-deep-research-*` provider name, which
> `CLAUDE.md` forbids and which remains correct here. The synthesis in this file is genuinely the
> reviewer's own, assembled from the sources it lists (cached publications, the UniProt flat file, the
> PANTHER extract and, where applicable, cached Reactome entries and live ontology queries), and no
> curation verdict in the review rests on the mistaken availability claim.
>
> **Current state.** The research gap is still open: a later attempt to run the provider for this gene
> was refused by the permission classifier of the session doing the curation, so it has not been
> filled. Backfilling it is a maintainer follow-up, and `CLAUDE.md` asks that missing research be
> generated rather than regenerated over existing output.
>
> **Specific to CIITA.** This gene's earlier curation session recorded a *genuine* failed attempt — a
> Falcon timeout and a Perplexity `HTTP 401` for insufficient quota — and that record is accurate and
> is not withdrawn. What is corrected is only the later generalisation that provider research
> "remains unavailable": those two providers did fail, but the `claude-code` provider above was never
> tried.

`status` is left at `DRAFT` for the maintainer to promote.
