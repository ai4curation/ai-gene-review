# HLA-DMA (P28067) — curation notes

Reviewer journal for the GO annotation review of human HLA-DMA, the alpha chain of HLA-DM.
Companion gene: `genes/human/HLA-DMB/` (P28068). The two chains form one obligate heterodimer and
share most of their annotation rows, so the two reviews were written together and agree row by row
except where the underlying evidence genuinely differs (see "The DMA/DMB asymmetry" below).

## On deep research

**Provider deep research was unavailable in this container.** No deep-research provider could be
reached — no API key is configured and attempted runs timed out — so there is no
`HLA-DMA-deep-research-*.md` file and none was fabricated. Writing one by hand under a provider name
is forbidden by `CLAUDE.md`, so the literature synthesis lives here instead. The sources used are the
ten cached publications and two cached Reactome entries cited by GOA, the UniProt flat file, the
PANTHER phylogenetic extract, and the PTHR19944 family review already in this repository. Full text
is cached for PMID:21131964, PMID:22247549, PMID:23222639, PMID:23260142, PMID:28514442 and
PMID:33961781; PMID:7606781, PMID:9075930, PMID:8139689, PMID:22733780 and PMID:19946888 are
abstract-only (checked via `full_text_available:` in each `publications/PMID_*.md`).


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

## What HLA-DM is, and what it is not

HLA-DM is a **peptide-exchange catalyst**, not a peptide-presenting molecule. Everything in this
review turns on that distinction, and the literature states it directly:

- [source: PMID:23222639 "The mammalian class II major histocompatibility (MHCII) locus includes genes for classical MHCII proteins that bind peptide antigens and present them to T cells, interspersed with genes for non-classical MHCII proteins that play accessory roles in the antigen loading process."]
- [source: PMID:23222639 "The non-classical MHCII protein DM (HLA-DM in humans, H-2M or H2-DM in mice) has a well-understood function in catalyzing peptide exchange on MHCII proteins"]
- [source: PMID:22247549 "DM is a nonclassical MHC-II dimer that acts as a catalyst for CLIP exchange, edits the peptide-repertoire bound to MHC-II at acidic pH, and contributes to MHC-II stability (8–13)."]

The catalysis itself was established in vitro: [source: PMID:7606781 "Here we show that HLA-DM catalyzes the dissociation of CLIP from MHC class II-CLIP complexes in vitro and facilitates the binding of antigenic peptides."] with [source: PMID:7606781 "The reaction has an acidic pH optimum, consistent with its occurrence in a lysosome-like compartment in vivo."] and a transient DM/class II contact
[source: PMID:7606781 "Antibody blocking experiments suggest that a transient interaction between HLA-DM and the MHC class II-CLIP complex is required."].

The chaperone face of the same activity: [source: PMID:9075930 "Here we provide evidence that in lysosomal compartments of B cells a considerable fraction of DM is stably associated with empty DR alphabeta dimers, thereby preventing their functional inactivation and aggregation."] and [source: PMID:9075930 "Upon encounter with cognate peptide, the DM-associated DR molecules can be rapidly loaded and no longer bind to DM."], concluding [source: PMID:9075930 "Thus, DM seems to act as a dedicated class II-specific chaperone."]. Reactome says the same: [source: Reactome:R-HSA-2213244 "DM acts as a peptide editor, favouring the formation and presentation of long-lived MHC II peptide complexes on the surface of APCs."] and
[source: Reactome:R-HSA-2213246 "In addition to peptide release, DM also acts as a chaperone for MHC class II molecules in endosomal/lysosomal compartments."].

UniProt's curated FUNCTION, tagged to four publications, phrases it in a way that matters for the
peptide-binding question: HLA-DM frees *the class II molecule's* site, for acquisition by *that*
molecule — [source: file:human/HLA-DMA/HLA-DMA-uniprot.txt "Plays a critical role in catalyzing the release of class II-associated invariant chain peptide (CLIP) from newly synthesized MHC class II molecules and freeing the peptide binding site for acquisition of antigenic peptides."] (CC FUNCTION). Its SUBUNIT
section names the ligand: [source: file:human/HLA-DMA/HLA-DMA-uniprot.txt "Interacts with MHCII; this interaction mediates rapid selection of high-affinity peptides in a pH-dependent manner, with an optimum at pH 5.5"] (CC SUBUNIT).

## The central issue: GO:0042605 peptide antigen binding

This is the one row where PANTHER propagates a classical class II function onto the non-classical
catalyst. Reading from `HLA-DMA-phylo.yaml`:

- The IBD sits at **PTN000460629**, the PTHR19944 family root — a duplication node before
  Euteleostomi with 293 leaves in 20 species and 22 subfamilies. HLA-DMA is **11 steps below it
  across 1 duplication**, path length 2.69.
- All **7 seeds are paralogs** by the tree: HLA-DRA (P01903, SF86), HLA-DRB1 (P01911, SF99),
  HLA-DPB1 (P04440, SF46), HLA-DPA1 (P20036, SF64), the DR beta 3 chain-related protein (P79483,
  SF84) and two mouse H2 class II genes. Every one is a *classical* chain. Subfamily names were read
  from `interpro/panther/panther.obo`, not from memory.
- **HLA-DMA is not itself a seed.** It is a seed of the other eight IBA rows, which is the contrast
  that makes this one stand out.

Two sentences in the extract stand against overruling it, and both are quoted in the review rather
than stepped around:

> "They sit in 2 of the 3 branches below the node, so the node is their common ancestor; 3 of them
> share HLA-DMA's own branch below it (PTN008572149)."

Answers: PTN008572149 is the Euteleostomi-level branch immediately below the family root and carries
**138 of the 293 leaves**, so a seed "sharing" it is no nearer to HLA-DM than the root is — those
seeds join HLA-DMA only at PTN009040948, a duplication node, at tree distances 3.5–4.0 and 26–31%
identity. And when the seeds bracket the root of the whole family, being inside the clade they span
is a statement about the node, not about HLA-DM; it is equally true of beta-2-microglobulin, which
the family review excludes from this term.

Against that, direct evidence on the molecule. The DM–DR1 co-crystal is decisive:
[source: PMID:23260142 "DM binds to a lateral surface of the DRα1 domain, close to the peptide-binding groove, without contacting the DRβ1 domain or obstructing the open end of the groove where peptide N-termini can exit (Figure 1B, E, F)."] — the groove is DR's, DM contacts it laterally and does not
enter it. Everything the structures resolve is about the substrate's peptide, not DM's:
[source: PMID:23260142 "The two structures provide mechanistic insights into three central aspects of DM function: DM-catalyzed peptide dissociation, DM-dependent stabilization of empty DR and rapid selection of high-affinity peptides by the DM-DR complex."].

PAINT's own seed sets corroborate the reading. For **GO:0023026 MHC class II protein complex
binding** the seeds are the two *non-classical* pairs — HLA-DOA (P06340), HLA-DOB (P13765), HLA-DMA,
HLA-DMB — while for GO:0042605 they are only the classical chains. PAINT has effectively already
separated the two roles; the family-root placement is what lets the classical one leak downward.

The **PTHR19944 family review** (`interpro/panther/PTHR19944/PTHR19944-review.yaml`) reaches the same
conclusion independently: its GO:0042605 term assessment is `scope: SUBFAMILY_ONLY` with
`applicable_subfamilies` listing only SF64, SF86, SF59, SF46, SF99 and SF101 — the six classical
alpha and beta chains. **SF50 (DM alpha) and SF65 (DM beta) are not among them.** A gene-level
overrule therefore agrees with the family's own judgement rather than contradicting it.

**Verdict: `MARK_AS_OVER_ANNOTATED`**, not `REMOVE`. The node placement is defensible for the family
as a whole, and the cached full texts contain no statement that the DM groove is closed (the Mosyak
1998 structure paper, PMID:9768757, is not cached), so a flat "this is false" would outrun what was
actually read. A `source_defect` is filed as `WRONG_TERM` / `OVER_PROPAGATION` / `confidence:
PROBABLE` / `requested_change: CHECK` against GO_CENTRAL, asking whether the IBD should be scoped to
the classical subfamilies or a loss placed on the DM/DO branch. No PAINT loss exists on the path
(`paint_losses_on_path: []` on all nine rows; `PTHR19944-paint.tsv` contains no IRD or IKR rows), so
this is a disagreement with a live placement, not a note about a stale one.

## GO:0042613 MHC class II protein complex — the row that must not be lumped with it

Opposite verdict, `ACCEPT`, and the reason is the term definition, checked before judging:

> GO:0042613 — "A transmembrane protein complex composed of an MHC class II alpha and MHC class II
> beta chain, and with or without a bound peptide or polysaccharide antigen."

HLA-DMA *is* an MHC class II alpha chain and HLA-DMB *is* an MHC class II beta chain
[source: file:human/HLA-DMA/HLA-DMA-uniprot.txt "Heterodimer of an alpha chain (DMA) and a beta chain (DMB)"] (CC SUBUNIT), both single-pass type I membrane proteins, so the DM dimer satisfies the definition
literally — and the clause **"with or without a bound peptide"** is exactly what makes the term
indifferent to whether the groove is occupied or even functional. The literature treats DM as a
class II dimer throughout: [source: PMID:7606781 "Human leukocyte antigen DM (HLA-DM) molecules are structurally related to classical MHC class II molecules and reside in the lysosome-like compartment where class II-restricted antigen processing is thought to occur."] and
[source: PMID:23222639 "The structure of HLA-DO provides insight into the nature of αβ subunit association for both classical and non-classical MHCII proteins"].

So the two verdicts differ on what kind of claim each term makes. GO:0042605 asserts an **activity**
HLA-DM does not have and reached it by descent; GO:0042613 asserts a **structural composition** HLA-DM
does have, HLA-DMA is itself a seed of its PAINT node, and three independent IDA rows support it. The
project's general wariness about complex-level annotations does not settle it either way here,
because the complex named is the gene product's *own* dimer, not one it merely binds — the complex it
binds is recorded separately and correctly as GO:0023026.

## Location rows

Correct and core. [source: file:human/HLA-DMA/HLA-DMA-uniprot.txt "Late endosome membrane; Single-pass type I membrane protein. Lysosome membrane; Single-pass type I membrane protein."] (CC SUBCELLULAR LOCATION) with [source: file:human/HLA-DMA/HLA-DMA-uniprot.txt "Localizes to late endocytic compartment. Associates with lysosome membranes."] (CC SUBCELLULAR LOCATION). Both GO:0005765 and GO:0031902 are
`ACCEPT`.

`GO:0016020 membrane` (HDA PMID:19946888 + InterPro IEA) is `TOO_GENERAL`: ancestry was verified
against the GO snapshot rather than assumed — GO:0005765 and GO:0031902 are both `is_a`/`part_of`
descendants of GO:0016020, and both are accepted here. GO:0016020 is not one of the five root
organelle terms, so the organelle-policy exception does not apply. The HDA row is a membrane-proteome
survey that cannot resolve which membrane: [source: PMID:19946888 "Mass spectrometric analysis identified 1843 proteins with high confidence scores."].

`GO:0009986 cell surface` (IDA PMID:22247549) is `KEEP_AS_NON_CORE`. The surface pool is real —
[source: PMID:22247549 "HLA-DM plays an essential role in the peptide loading of classical class II molecules and is present both at the cell surface and in late endosomal peptide-loading compartments."] and
[source: PMID:22247549 "In the case of MARCH1 and MARCH9, lysine 230 and the YTPL endocytic motif acted cumulatively to induce loss of surface DM expression."] — but it is a trafficking intermediate
[source: PMID:22247549 "During biosynthesis DM traffics from the ER to the cell surface and is then targeted into the late endocytic pathway by a tyrosine-based endocytic motif, YTPL."], the measurements are on
over-expressed DM [source: PMID:22247549 "Expression of DM in 293T cells allowed us to examine the influence of MARCH E3 ligases on surface DM levels."], and peptide exchange needs acidic pH, so nothing
catalytic happens there.

## Broad process rows

- `GO:0019882 antigen processing and presentation` (InterPro IEA) → `ACCEPT`. Verified: GO:0019886
  is a subclass of GO:0019882 by two paths, and GO:0019886 is kept, but the term names a definite pathway,
  so the 2026-11-14 ruling keeps it. Revised to agree with HLA-A, HLA-B, HLA-DRA and HLA-DRB1.
- `GO:0006955 immune response` (InterPro IEA) → `KEEP_AS_NON_CORE`, **not** TOO_GENERAL. Checked the
  ancestry: GO:0006955 is *not* an ancestor of GO:0019886, GO:0019882 or GO:0002503 — immune response
  and antigen processing and presentation are sibling children of GO:0002376 immune system process —
  so nothing kept here entails it. True and broad, so kept.
- `GO:0050778` and `GO:0050870` → `KEEP_AS_NON_CORE`. Real downstream consequences of repertoire
  editing [source: PMID:23222639 "In the absence of DM, many MHCII proteins do not exchange peptides and remain bound to CLIP, so that DM-deficient cells are defective in antigen presentation 4,5."], but
  asked which entity performs the step, the answer is the lymphocyte, not this glycoprotein. Neither
  is `MODIFY`: a propagated row stopping at a general term has no evidence of its own for a deeper one.
- `GO:0019886` → `KEEP_AS_NON_CORE`. Genuine participation (DM performs the exchange step), but the
  term names the whole APC-level process, of which DM does one internal step; GO:0002503 states that
  step exactly and is the accepted core process row. Not TOO_GENERAL, because GO:0002503 does not
  entail GO:0019886 (checked: GO:0019886 sits under GO:0002495 and GO:0002478, neither of which is
  above GO:0002503).

## Protein binding

Both bare `GO:0005515` rows name HLA-DMB (P28068) as the partner — i.e. the HLA-DM heterodimer
itself. `MODIFY` → **GO:0046982 protein heterodimerization activity** ("Binding to a nonidentical
protein to form a heterodimer"), which is the informative content. The id was checked against QuickGO
(`isObsolete: false`, aspect `molecular_function`) as well as the offline GO snapshot, because the
project's own guidance is that the offline obsolescence signals are informative when they fire and
prove nothing when they are silent. Interestingly the PTHR19944 family review already scopes
GO:0046982 to a set of subfamilies that **includes SF50 (DM alpha)**, which is independent support for
the replacement. Never `MARK_AS_OVER_ANNOTATED` on a bare protein-binding row, per the policy.

## The DMA/DMB asymmetry

HLA-DMB carries five rows HLA-DMA does not: four IMP rows from PMID:8139689 (GO:0002399, GO:0019886,
GO:0042102, GO:2001190) and two extra protein-binding rows against AP3M1 (and HLA-DMA carries a
cell-surface row HLA-DMB does not). The IMP asymmetry is **a single-paper artefact, not biology**:
[source: PMID:8139689 "Here we report that multiple independent mutants with the class II presentation defect harbour lesions in HLA-DMB, an MHC-linked gene encoding a class II-like beta-chain."] and
[source: PMID:8139689 "Expression of DMB complementary DNA in mutants lacking DMB messenger RNA restores the wild-type phenotype."]. The lesions happened to be in the beta chain, so all four rows landed there.
HLA-DM is an obligate heterodimer, so a DMA-null cell would show the same defect. The review does not
silently mirror the rows onto HLA-DMA (that would propagate judgements this review does not endorse)
and does not silently diverge: the asymmetry is stated in both reviews' `reason` text and raised as a
`suggested_questions` entry on HLA-DMB, with a matched-knockout experiment proposed.

## Polymorphism check

HLA-DMA is only modestly polymorphic — UniProt lists DMA*01:01 to DMA*01:04 — and the variants sit at
positions 162, 163, 166, 181, 210 and 235, i.e. in the alpha-2/connecting region and the
transmembrane segment rather than in the alpha-1 surface that contacts the class II substrate. None
of the results relied on here is allele-specific, and none was obtained on the classical complex and
read onto DM: the mutagenesis cited (DMA Arg-124, Phe-126, Asn-151, Ile-199, Arg-220 —
[source: file:human/HLA-DMA/HLA-DMA-uniprot.txt "N->A,R: Abrogates the interaction with MHCII and peptide exchange."] (FT MUTAGEN)) was done on DM itself.

## Ontology gap

HLA-DM's defining molecular activity has **no GO MF term**. A search of the GO snapshot for
`%peptide exchange%`, `%peptide loading%`, `%antigen loading%`, `%peptide editing%` and
`%chaperone%MHC%` returns nothing applicable (only GO:0042824 MHC class I peptide loading complex, a
complex term). GO:0023026 states the ligand, not the catalysis; GO:0042605 states an activity DM does
not have, which is precisely how the classical function got propagated onto it. A `proposed_new_terms`
entry asks for "MHC class II peptide exchange catalyst activity" under GO:0023026, following the shape
GO already uses for GO:0140713 histone chaperone activity under GO:0042393 histone binding.

## Action histogram (33 rows)

| action | n |
|---|---|
| ACCEPT | 23 |
| KEEP_AS_NON_CORE | 5 |
| TOO_GENERAL | 2 |
| MODIFY | 2 |
| MARK_AS_OVER_ANNOTATED | 1 |
