# HLA-DMB (P28068) — curation notes

Reviewer journal for the GO annotation review of human HLA-DMB, the beta chain of HLA-DM.
Companion gene: `genes/human/HLA-DMA/` (P28067). The two chains form one obligate heterodimer and
share most of their annotation rows, so the two reviews were written together and agree row by row.
The general argument about HLA-DM's biology is set out in `HLA-DMA-notes.md`; this file concentrates
on what is specific to the beta chain, chiefly the four IMP rows from a single 1994 paper and the
AP3M1 interaction rows.

## On deep research

**Provider deep research was unavailable in this container.** No deep-research provider could be
reached — no API key is configured and attempted runs timed out — so there is no
`HLA-DMB-deep-research-*.md` file and none was fabricated (writing one by hand under a provider name
is forbidden by `CLAUDE.md`). The synthesis lives here, built from the ten cached publications and two
cached Reactome entries cited by GOA, the UniProt flat file, the PANTHER phylogenetic extract and the
PTHR19944 family review. Full text is cached for PMID:21131964, PMID:22247549, PMID:23222639,
PMID:23260142, PMID:28514442 and PMID:33961781; PMID:7606781, PMID:9075930, PMID:8139689,
PMID:22733780 and PMID:19946888 are abstract-only (checked via `full_text_available:`).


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

## What HLA-DM is, and the beta chain's part in it

A peptide-exchange catalyst, not a peptide-presenting molecule:
[source: PMID:23222639 "The non-classical MHCII protein DM (HLA-DM in humans, H-2M or H2-DM in mice) has a well-understood function in catalyzing peptide exchange on MHCII proteins"] and
[source: PMID:23222639 "DM acts to catalyze exchange of CLIP for endosomal peptides derived from endogenous proteins or endocytosed material"]. The catalysis:
[source: PMID:7606781 "Here we show that HLA-DM catalyzes the dissociation of CLIP from MHC class II-CLIP complexes in vitro and facilitates the binding of antigenic peptides."]. The chaperone face:
[source: PMID:9075930 "Thus, DM seems to act as a dedicated class II-specific chaperone."].

Two things are specifically the beta chain's:

1. **The sorting motif that gets HLA-DM to its compartment.**
   [source: file:human/HLA-DMB/HLA-DMB-uniprot.txt "The YXXZ (Tyr-Xaa-Xaa-Zaa, where Zaa is a hydrophobic residue) motif mediates the targeting to the lysosomal compartments."] (CC DOMAIN), annotated as
   `FT MOTIF 248..251`, and in the literature
   [source: PMID:22247549 "DM is subject to rapid endocytosis via a tyrosine-based targeting motif YTPL present in the cytoplasmic tail of DMβ (14, 15)."].
2. **Interface residues with the class II substrate.** The DM–DR1 structure work mutated DMB Glu-26,
   Asp-49, Glu-65 and Leu-69, each changing binding and exchange together —
   [source: file:human/HLA-DMB/HLA-DMB-uniprot.txt "E->K: Decreases the interaction with MHCII and peptide exchange."] (FT MUTAGEN) and, in the activating direction,
   [source: file:human/HLA-DMB/HLA-DMB-uniprot.txt "E->Q: Increases the interaction with MHCII and peptide exchange; when associated with N-49."] (FT MUTAGEN).

## GO:0042605 peptide antigen binding — the clearest case of the two

Same verdict as on HLA-DMA (`MARK_AS_OVER_ANNOTATED`), and on HLA-DMB the tree evidence is even
cleaner. From `HLA-DMB-phylo.yaml`:

- IBD at **PTN000460629**, the PTHR19944 family root (duplication node before Euteleostomi, 293
  leaves, 22 subfamilies). HLA-DMB is **11 steps below it across 1 duplication**, path length 2.261.
- All **7 seeds are paralogs**: HLA-DRA, HLA-DRB1, HLA-DPB1, HLA-DPA1, the DR beta 3 chain-related
  protein and two mouse H2 class II genes — every one a *classical* chain.
- **This is the only one of the nine IBA rows where HLA-DMB is not itself a seed**, and the only one
  where **no seed at all shares its branch below the node**: "none of them shares HLA-DMB's own branch
  below it (PTN009041005)". The nearest seed, HLA-DRB1, joins HLA-DMB only at the family root itself,
  at tree distance 4.418 and 24% identity.

The one sentence that stands against the verdict is quoted in the review:

> "They sit in 2 of the 3 branches below the node, so the node is their common ancestor; none of them
> shares HLA-DMB's own branch below it (PTN009041005)."

Being inside the clade the seeds span is unavoidable when the seeds bracket the root of a 293-leaf
family: it says the gene is in the family, not that it does the job. Beta-2-microglobulin is equally
inside it, and the family review excludes B2M from this term for exactly that kind of reason.

Against it: [source: PMID:23260142 "DM binds to a lateral surface of the DRα1 domain, close to the peptide-binding groove, without contacting the DRβ1 domain or obstructing the open end of the groove where peptide N-termini can exit (Figure 1B, E, F)."]; UniProt's FUNCTION locating the peptide
binding site on the *substrate* [source: file:human/HLA-DMB/HLA-DMB-uniprot.txt "...freeing the peptide binding site for acquisition of antigenic peptides."] (CC FUNCTION); and the classical/non-classical
division stated outright [source: PMID:23222639 "The mammalian class II major histocompatibility (MHCII) locus includes genes for classical MHCII proteins that bind peptide antigens and present them to T cells, interspersed with genes for non-classical MHCII proteins that play accessory roles in the antigen loading process."].

PAINT's own seed sets separate the roles: GO:0023026 is seeded by the non-classical pairs (HLA-DOA,
HLA-DOB, HLA-DMA, HLA-DMB), GO:0042605 only by classical chains. The **PTHR19944 family review**
scopes GO:0042605 `SUBFAMILY_ONLY` to the six classical alpha and beta subfamilies, with **SF65 (DM
beta) and SF50 (DM alpha) excluded**. `source_defect` filed against GO_CENTRAL as `WRONG_TERM` /
`OVER_PROPAGATION` / `PROBABLE` / `CHECK`. No PAINT loss on the path (`paint_losses_on_path: []` on
all nine rows; `PTHR19944-paint.tsv` has no IRD or IKR rows).

## GO:0042613 MHC class II protein complex — why the verdict differs

`ACCEPT`, on the definition checked before judging: "A transmembrane protein complex composed of an
MHC class II alpha and MHC class II beta chain, and with or without a bound peptide or polysaccharide
antigen." HLA-DMB *is* an MHC class II beta chain (UniProt annotates `FT REGION 19..112 Beta-1` and
`113..207 Beta-2`, with a Pfam `PF00969 MHC_II_beta` match) paired with the alpha chain
[source: file:human/HLA-DMB/HLA-DMB-uniprot.txt "Heterodimer of an alpha chain (DMA) and a beta chain (DMB)"] (CC SUBUNIT). The clause "with or without a bound peptide" is what makes the term indifferent to
whether the groove is functional. GO:0042605 asserts an **activity** DM lacks and that reached it by
descent; GO:0042613 asserts a **structural composition** DM has, HLA-DMB is itself a seed of its PAINT
node, and three IDA rows support it. The complex named is the gene product's own dimer, not one it
merely binds — the complex it binds is GO:0023026.

## The four single-paper IMP rows (PMID:8139689)

All four come from one 1994 study of DM-deficient B-lymphoblastoid mutants:
[source: PMID:8139689 "In certain B-lymphoblastoid cell mutants, MHC class II molecule-peptide complex formation is impaired, resulting in deficient antigen-presenting function."],
[source: PMID:8139689 "Here we report that multiple independent mutants with the class II presentation defect harbour lesions in HLA-DMB, an MHC-linked gene encoding a class II-like beta-chain."],
[source: PMID:8139689 "Expression of DMB complementary DNA in mutants lacking DMB messenger RNA restores the wild-type phenotype."], concluding
[source: PMID:8139689 "These results establish HLA-DM as a critical regulatory molecule in class II-restricted antigen presentation and suggest that it functions at an intracellular site to promote class II molecule-peptide association."].

This is **mutant-and-rescue evidence: it shows HLA-DMB is required**, which is what being upstream
means. Graded by asking which entity performs each step:

| row | action | which entity performs the step |
|---|---|---|
| `GO:0002399` MHC class II protein complex assembly | `TOO_GENERAL` | DM performs only the peptide-loading part; ER nonamer assembly is not its doing |
| `GO:0019886` antigen processing and presentation of exogenous peptide antigen via MHC class II | `KEEP_AS_NON_CORE` | the APC as a whole; DM does one internal step, which GO:0002503 names |
| `GO:0042102` positive regulation of T cell proliferation | `MARK_AS_OVER_ANNOTATED` | **a T cell proliferates; HLA-DM does not** |
| `GO:2001190` positive regulation of T cell activation via TCR contact with antigen bound to MHC on APC | `MARK_AS_OVER_ANNOTATED` | **the T cell receptor makes the contact; the classical class II molecule presents; HLA-DM is at neither** |

- `GO:0002399` is `TOO_GENERAL` on verified ancestry, not on a hunch: GO:0002503 is `part_of`
  GO:0002399 in the ontology, and GO:0002503 is accepted here on five rows (four of them IDA), so the
  broader assembly term adds nothing. It is the one row of the four whose term is entailed by
  something kept.
- `GO:0019886` is the one row whose term matches what the experiment measured, so it is kept
  (non-core); participation is independently established by the in vitro catalysis and the structures,
  so it does not rest on necessity alone.
- `GO:2001190` is a **precomposed term**. It is *not* `MODIFY`: the only honest replacement would be
  GO:0002503, which is already asserted on five rows here, so a MODIFY would restate an existing
  annotation while discarding the regulatory genus rather than decomposing it — and
  `decomposed_into` is only meaningful when the replacement is a claim one would ACCEPT and does not
  already sit elsewhere. The pathway-level regulatory claim is already kept as non-core on GO:0050870,
  of which GO:2001190 is a subclass (verified). `MARK_AS_OVER_ANNOTATED` therefore, with no
  `decomposed_into`. The verdict rests on no claim that the term is obsolete; it is live.

## The DMA/DMB asymmetry — stated, not papered over

HLA-DMA carries **none** of these four rows. That asymmetry is **a single-paper artefact, not
biology**: the 1994 lesions mapped to the beta chain and were rescued with DMB cDNA, so all four rows
landed on HLA-DMB. HLA-DM is an obligate alpha-beta heterodimer — neither chain has any activity
without the other — so a DMA-null cell would show the same presentation defect.

The review does neither of the two easy things. It does **not silently mirror** the rows onto
HLA-DMA, which would manufacture annotations this review grades as over-annotations anyway; and it
does **not silently diverge**, leaving a reader to wonder why one chain of a dimer regulates T cells
and the other does not. Instead both reviews say so in `reason`, a `suggested_questions` entry asks
how GOA should represent single-chain genetic evidence for an obligate dimer, and a
`suggested_experiments` entry proposes matched CRISPR knockouts of each chain in one B-cell line with
a side-by-side readout. (A smaller mirror-image asymmetry runs the other way: HLA-DMA has a
`GO:0009986 cell surface` IDA from PMID:22247549 and HLA-DMB does not, although that paper assays the
dimer. It is left as GOA has it, because the surface measurements are on over-expressed DM and
CD8-DMalpha reporters and the HLA-DMA row is graded non-core on that basis; proposing a matching row
here on weak evidence would be the wrong fix.)

## Protein binding: two different cases, two different actions

**HLA-DMA partner (P28067), PMID:21131964 and PMID:23222639 → `MODIFY` to GO:0046982 protein
heterodimerization activity.** The informative content is the obligate heterodimer, not that DMB binds
something. GO:0046982 is "Binding to a nonidentical protein to form a heterodimer"; the id was checked
against QuickGO (`isObsolete: false`, `molecular_function`) as well as the offline snapshot. The row's
own paper co-expressed and purified the two chains as one species
[source: PMID:23222639 "To understand the mechanism by which DO inhibits DM, we determined the 3.2 Å crystal structure of the DO–DM complex, using DMα, DMβ, DOα-Fc, and DOβ-Fc subunits co-expressed in insect cells, with the Fc portions removed before crystallization (see Online Methods) and Table 1."]. The
PTHR19944 family review independently scopes GO:0046982 to a subfamily set that includes SF50.

**AP3M1 partner (Q9Y2T2), PMID:28514442 and PMID:33961781 → `REMOVE` as uninformative.** Both are
proteome-scale affinity-purification mass-spectrometry interactome maps
[source: PMID:28514442 "To address challenges of scale in high-throughput AP-MS, we have established a robust AP-MS pipeline capable of targeting up to 500 human open reading frames (ORF's) per month4, leveraging the human ORFEOME"] and
[source: PMID:33961781 "In contrast, affinity-purification mass spectrometry (AP-MS) enables enrichment and detection of even low-abundance proteins, though exogenous expression of tagged baits is required, and extensive sample preparation has limited scalability while precluding recovery of transient interactions (Gingras et al., 2007)."]. **Neither article's text mentions HLA-DMB or AP3M1 at all**
(checked: zero occurrences in both cached full texts) — the interaction lives in supplementary tables.

The hit is mechanistically plausible and was not dismissed: AP3M1 is the mu subunit of the AP-3
adaptor complex, which reads tyrosine-based sorting signals, and the HLA-DMB tail carries exactly such
a motif [source: file:human/HLA-DMB/HLA-DMB-uniprot.txt "The YXXZ (Tyr-Xaa-Xaa-Zaa, where Zaa is a hydrophobic residue) motif mediates the targeting to the lysosomal compartments."] (CC DOMAIN). But plausibility
is not evidence: writing a sorting-signal binding function from an AP-MS hit would be inventing a
function from interaction data, which the policy forbids. So the rows are removed (removal does not
say the interaction is false), and the ITC / two-hybrid / AP-3-null-cell experiment that would settle
it is written up under `suggested_experiments`, with a matching `suggested_questions` entry. Note the
published trafficking model invokes AP-2-dependent endocytosis rather than AP-3, which is part of why
this is a real open question rather than a foregone conclusion.

Never `MARK_AS_OVER_ANNOTATED` on a bare protein-binding row, per the policy.

## Locations and broad terms

`GO:0005765` and `GO:0031902` → `ACCEPT`.
[source: file:human/HLA-DMB/HLA-DMB-uniprot.txt "Late endosome membrane; Single-pass type I membrane protein. Lysosome membrane; Single-pass type I membrane protein."] (CC SUBCELLULAR LOCATION) — and on P28068
these carry experimental evidence (PubMed:8757605), unlike on P28067. Reactome agrees
[source: Reactome:R-HSA-2213244 "In the acidic compartments of MIICs the empty MHC II molecules are protected from unfolding and degradation by HLA-DM (DM)."]; the Reactome summaries name the compartment but not
the membrane, so the membrane granularity of the TAS rows rests jointly on the UniProt topology. Both
Reactome entries were confirmed cached (`reactome/R-HSA-2213244.md`, `reactome/R-HSA-2213246.md`)
before being cited.

`GO:0016020 membrane` (InterPro IEA) → `TOO_GENERAL`, ancestry verified: both specific membrane terms
are descendants and both are accepted. `GO:0019882` → `ACCEPT`: an ancestor of kept
GO:0019886, but it names a definite pathway, so the 2026-11-14 ruling keeps it (as on HLA-DRB1).
`GO:0006955 immune response` → `KEEP_AS_NON_CORE`, **not** TOO_GENERAL: checked, and it is not an
ancestor of any term kept here (it is a sibling of GO:0019882 under GO:0002376).
`GO:0050778` and `GO:0050870` → `KEEP_AS_NON_CORE`; not `MODIFY`, since a propagated row stopping at
a general term carries no evidence for a deeper one.

## ARBA row

`GO:0019886` also arrives by ARBA (`GO_REF:0000117`, ARBA00026454). Graded identically to the IBA and
IMP rows on the same term, since it makes the same claim. **No ARBA text is cited in its support** —
quoting an ARBA statement as evidence for an ARBA annotation is circular; the row is supported from
the curated UniProt FUNCTION and from PMID:8139689 instead. The reference is marked `UNVERIFIED` in
`reference_review` because nothing about the rule itself was checked, not because anything is known to
be wrong with it.

## Polymorphism check

HLA-DMB is modestly polymorphic (DMB*01:01 to DMB*01:07), with variants at positions 28, 45, 49, 71,
162 and 197. Position 49 is in the substrate interface, so the point was checked: the mutagenesis
relied on here (D49K decreasing, D49N+E65Q increasing binding and exchange) was done deliberately on
DM itself and is not an allele-frequency observation, and no result used in this review was obtained
on the classical complex and read onto DM.

## Ontology gap

As for HLA-DMA: HLA-DM's defining molecular activity has no GO MF term. A `proposed_new_terms` entry
asks for "MHC class II peptide exchange catalyst activity" under GO:0023026, on the model of
GO:0140713 histone chaperone activity under GO:0042393 histone binding.

## Action histogram (38 rows)

| action | n |
|---|---|
| ACCEPT | 23 |
| KEEP_AS_NON_CORE | 6 |
| TOO_GENERAL | 2 |
| MARK_AS_OVER_ANNOTATED | 3 |
| MODIFY | 2 |
| REMOVE | 2 |
