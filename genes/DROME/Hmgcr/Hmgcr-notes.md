# Review notes: *Drosophila melanogaster* Hmgcr (CG10367, columbus, UniProtKB:P14773)

## What the gene is

`Hmgcr` (FBgn0263782, CG10367, also known as *columbus*) encodes the single *Drosophila*
3-hydroxy-3-methylglutaryl-CoA reductase, a 920-residue Swiss-Prot entry in PANTHER
PTHR10572:SF24. It has the canonical class I architecture: seven predicted transmembrane
helices in the N-terminal half, a PROSITE sterol-sensing domain at 106-263, a linker at
385-498 and a catalytic region at 499-829 with the four active-site residues
[source: file:DROME/Hmgcr/Hmgcr-uniprot.txt "SUBCELLULAR LOCATION: Endoplasmic reticulum membrane; Multi-pass membrane protein."].
Four predicted N-glycosylation sites (N37, N342, N346, N443) place the corresponding loops
in the ER lumen. Gertler et al. showed the enzyme is feedback-regulated
[source: file:DROME/Hmgcr/Hmgcr-uniprot.txt "The activity of HMG-CoA-reductase is suppressed by exogenous mevalonate."].
GOA carries 29 rows, which is unusually rich for an invertebrate metabolic enzyme because
of the germ-cell literature.

## No sterol branch in insects

The key taxonomic fact for this batch: flies cannot make sterols
[source: PMID:20940226 "Drosophila cannot synthesize sterols, but do require them for development."],
the genome lacks the sterol-branch enzymes
[source: PMID:14960281 "we found that the fly genome lacks several enzymes required for cholesterol biosynthesis"],
and the insect pathway's distinctive output is juvenile hormone
[source: PMID:15355237 "The mevalonate pathway in insects has two important peculiarities, the absence of the sterol branch and the synthesis of juvenile hormone (JH)"].
The juvenile-hormone paper on this very gene says the same
[source: PMID:17264888 "In insects, which can not synthesize cholesterol de novo, the HMGCR is implicated in the biosynthesis of juvenile hormone (JH)."].
UniProt's own FUNCTION line already frames the fly enzyme correctly
[source: file:DROME/Hmgcr/Hmgcr-uniprot.txt "Synthesis of mevalonate for the production of non-sterol isoprenoids, which are essential for growth differentiation."].
So `GO:0016126 sterol biosynthetic process`, inherited by IBA from the Archaea-Eukaryota
node PTN000060346, is removed, exactly as the fly `Pmvk` review removed `GO:0006695` on the
same grounds. `GO:0008299 isoprenoid biosynthetic process` is the positive claim that
replaces it, and the fly already carries it from three independent rows.

Note that `GO:0016126` is **not** an ancestor of `GO:0008299` (its ancestors run through
steroid and lipid biosynthesis, checked in QuickGO), so removing the sterol row while
accepting the isoprenoid rows is not a REMOVE-on-ancestor conflict.

## The germ-cell story, and what the 2009 paper settles

This is the gene's best-known biology and it has a contested middle.

- **Van Doren et al. 1998** identified *columbus* as Hmgcr and showed both necessity and
  sufficiency
  [source: PMID:9853754 "We show that in Drosophila this enzyme is highly expressed in the somatic gonad and that it is necessary for primordial germ cells to migrate to this tissue."],
  [source: PMID:9853754 "Misexpression of HMG-CoA reductase is sufficient to attract primordial germ cells to tissues other than the gonadal mesoderm."].
  The screen that isolated the alleles is Moore et al.
  [source: PMID:9435287 "In order to identify genes that are required for these processes, we have conducted an extensive mutagenesis of the third chromosome and screened for mutations disrupting germ cell migration at any point in embryonic development."].
- **Deshpande & Schedl 2005** proposed a mechanism: that Hmgcr works by promoting Hedgehog
  release from the somatic gonadal precursors
  [source: PMID:16256738 "These findings suggest that Hmgcr might orchestrate germ cell migration by promoting the release and/or transport of Hh from the SGPs."],
  with trans-heterozygote genetics
  [source: PMID:16256738 "Consistent with this model, there are substantial germ cell migration defects in trans combinations between hmgcr and mutations in different components of the hh pathway."].
  GOA's two IGI rows for `GO:0008354` come from this paper, with `hh` (FBgn0004644) and
  `disp` (FBgn0029088) as the partners.
- **Renault et al. 2009** repeated the critical experiments and could not support the
  Hedgehog mechanism
  [source: PMID:19389345 "In contrast to previously reported findings and consistent with findings in zebrafish our data do not support the notion that Hh has a direct role in the guidance of migrating germ cells in flies."],
  while confirming that Hmgcr itself attracts germ cells
  [source: PMID:19389345 "In addition we find that the ability of hmgcr to attract germ cells does not act through Hh."],
  and reinterpreting the cue
  [source: PMID:19389345 "These data suggest that the germ cell attractant in flies is a geranylgeranyl modified protein or that a geranylgeranyl modified protein promotes the secretion or synthesis of a germ cell attractant."].

So the *term* on every germ-cell row is right and stays; what is superseded is the
mechanism in the 2005 paper, which is recorded as a `finding_review` with
`finding_status` and `superseded_by` pointing at PMID:19389345, rather than by removing
rows. The IGI rows themselves are kept: a genetic interaction with `hh` and `disp` was
observed, even though the interpretation that Hh is the attractant did not hold.

The `GO:0035232 germ cell attraction` IDA cites PMID:19389345, which looks odd for a paper
titled "Hedgehog does not guide migrating Drosophila germ cells" until one reads the full
text, which is cached: Renault et al. repeated the Hmgcr over-expression experiment
themselves ("Hmgcr over-expression with these drivers caused a significant number of germ
cells to remain outside of the gonads"). The IDA is well founded.

All of the germ-cell and gonad rows are `KEEP_AS_NON_CORE`. The reason is not weak
evidence - it is as strong as fly genetics gets - but that the attractant is a downstream
geranylgeranylated product, not the enzyme: Hmgcr contributes by being expressed in the
somatic gonadal precursors and making mevalonate there. That is a developmental deployment
of the core metabolic function, which is what `KEEP_AS_NON_CORE` is for.

## Juvenile hormone: a comparator check that says do not propose a term

Two papers knock HMGCR down specifically in the corpus allatum, the gland that makes
juvenile hormone:

- [source: PMID:17264888 "Similarly to the InR, HMGCR is expressed in the corpus allatum (ca), which is the gland where JH biosynthesis occurs."] and
  [source: PMID:17264888 "Each RNAi caused disruption of sexual dimorphism and produced dwarf flies at specific rearing temperatures."] - the source of the `GO:0007626 locomotory behavior` IMP.
- [source: PMID:19595690 "In this study, we have used RNAi techniques to inhibit 3-Hydroxy-3-Methylglutaryl CoA Reductase (HMGCR) expression selectively in the corpora allatal cells that produce the circulating farnesoid hormones."],
  with molt failure
  [source: PMID:19595690 "These defects included the exhibition of an ... ultraspiracle ... death phenotype at the 1st to 2nd instar larval molt"]
  rescued by feeding the hormone precursor
  [source: PMID:19595690 "Survival past the ... ultraspiracle ... lethal phenotype could be rescued by dietary provision of an endogenous dedicated precursor to the three naturally secreted methyl farnesoid hormones."].
  This is the source of the `GO:0018990 ecdysis, chitin-based cuticle` IMP.

That looks like a strong case for proposing `GO:0006718 juvenile hormone biosynthetic
process`. The comparator check says no. A QuickGO annotation search for GO:0006718 with
descendants returns 52 rows, every one on a JH-specific enzyme: fly `jhamt` (Q9VJK8, by
IDA and two IMPs), *Bombyx* JHAMT, the methyl farnesoate epoxidases CYP15A1 and CYP15C1,
SDR-1, and the farnesol dehydrogenase CG15739 by TAS. Not one mevalonate-trunk enzyme in
any insect carries it - not Hmgcr, Hmgs, Mvk, Pmvk, Mvd or Fpps. The query returns plenty
of positives, so the absence is a real convention and not a malformed query (the failure
mode CLAUDE.md warns about). The convention also matches the participation test: GO:0006718
names the steps that build JH from farnesyl diphosphate, and the trunk enzymes supply the
precursor. The corpus-allatum RNAi results establish that Hmgcr is *required*, which is
exactly what supplying a precursor means. No JH term is proposed; the biology goes in the
description and in `suggested_questions`.

## Peroxisomal membrane

Two rows, an IBA from PTN000060347 with human HMGCR as the only seed, and a FlyBase ISS
citing the fly peroxisome proteome inventory
[source: PMID:22758915 "We have analyzed the proteome of Drosophila to identify the proteins involved in peroxisomal biogenesis and homeostasis as well as metabolic enzymes that function within the organelle."],
which is a BLAST inventory built from human proteins recorded as peroxisomal and did not
test Hmgcr. The PTHR10572 family review already assesses that node `NEEDS_PRUNING`
("Peroxisomal membrane at a deep node... Human HMGCR keeps it only as non-core, since a
peroxisomal pool in mammals is contested"), and the human review keeps the term only as a
non-core location. The fly protein is a seven-helix ER membrane protein with four predicted
N-glycosylation sites, a modification made in the ER lumen; nothing in *Drosophila*
supports a peroxisomal pool. Both rows are `MARK_AS_OVER_ANNOTATED` rather than removed:
the mammalian pool is contested, not refuted, and the fly protein was simply never tested.
This is the same judgement the Pmvk review reached about the same inventory paper, though
that review removed its row because the donor claim there had been positively refuted.

## Phylogeny (PTHR10572)

`just phylo DROME Hmgcr`: Hmgcr is PTN000060388 in PTHR10572:SF24, 13 steps below
PTN000060346 (Archaea-Eukaryota) and 12 below PTN000060347 (Eukaryota), no duplication and
no PAINT loss on any path. For four of the five IBA rows the seeds bracket or sit below the
node with Hmgcr inside their clade and are called one-to-one orthologs; only the
`GO:0005778` row has a single seed, human HMGCR, 19 steps below its node with Hmgcr outside
the seed's clade. `just paint-losses` cannot check this family in this checkout (the
PANTHER API serves release 20 while the repo is pinned to 19.0), so the extract's
`paint_losses_on_path: []` is the local check used.

## Queries run

- Europe PMC for the germ-cell and juvenile-hormone literature; full texts read from the
  cache for PMID:19389345, PMID:24643257, PMID:17264888 and PMID:19595690.
- QuickGO: ancestors of GO:0004420 (GO:0016616 is an is_a ancestor, so that row is
  TOO_GENERAL), ancestors of GO:0016126 (not under GO:0008299), definitions of GO:0035232,
  GO:0046579 and GO:0018990, and the GO:0006718 comparator search described above.
- FlyBase identifiers resolved through UniProt cross-references: FBgn0004644 = `hh`,
  FBgn0029088 = `disp`, FBgn0003205 = `Ras85D`.

## Decisions

| term | rows | action |
|---|---|---|
| GO:0004420 hydroxymethylglutaryl-CoA reductase (NADPH) activity | IBA, IEA | ACCEPT (core) |
| GO:0005789 endoplasmic reticulum membrane | IBA, IEA | ACCEPT (core location) |
| GO:0008299 isoprenoid biosynthetic process | IBA, IEA, TAS | ACCEPT (core) |
| GO:0016126 sterol biosynthetic process | IBA | REMOVE (insects make no sterols) |
| GO:0005778 peroxisomal membrane | IBA, ISS | MARK_AS_OVER_ANNOTATED |
| GO:0050661 NADP binding | IEA | KEEP_AS_NON_CORE |
| GO:0015936 coenzyme A metabolic process | IEA | MARK_AS_OVER_ANNOTATED |
| GO:0016616 oxidoreductase activity, CH-OH donors, NAD(P) acceptor | IEA | TOO_GENERAL |
| GO:0008354 primordial germ cell migration | 3 IMP, 2 IGI, 2 TAS | KEEP_AS_NON_CORE |
| GO:0035232 germ cell attraction | IDA, 3 TAS | KEEP_AS_NON_CORE |
| GO:0008406 gonad development | TAS | KEEP_AS_NON_CORE |
| GO:0035050 embryonic heart tube development | IMP | KEEP_AS_NON_CORE |
| GO:0018990 ecdysis, chitin-based cuticle | IMP | KEEP_AS_NON_CORE |
| GO:0007626 locomotory behavior | IMP | KEEP_AS_NON_CORE |
| GO:0046579 positive regulation of Ras protein signal transduction | HGI | KEEP_AS_NON_CORE |

No NEW rows. The juvenile-hormone term fails the comparator check, and the mevalonate-step
term GO:0019287 is a descendant of the GO:0008299 rows the review keeps, so proposing it
would be redundancy rather than coverage (noted for the module owner instead).

## For the family and module owner

- PTHR10572 `GO:0016126` at PTN000060346 is assessed SOUND in the family review on the
  strength of human HMGCR alone. The node sits at Archaea-Eukaryota and therefore reaches
  both sterol-auxotrophic clades reviewed in this batch, insects and nematodes. Both
  reviews remove it. The node wants a TOO_DEEP verdict with a MOVE_IBD, or an ADD_IRD at
  the Ecdysozoa node (PTN000060383 on this gene's lineage).
- PTHR10572 `GO:0005778` at PTN000060347 is already NEEDS_PRUNING; fly Hmgcr and worm
  hmgr-1 are two more recipients that decline it, both for the same reason as the fungal
  members plus the fact that neither organism has been tested.
- PTHR10572 `GO:0005789` is FAMILY_WIDE with an exception only for EMENI AN1593. Fly Hmgcr
  keeps it - it is a seven-helix ER protein - but worm hmgr-1 needs a second exception; see
  `genes/worm/hmgr-1/hmgr-1-notes.md`.
- The fly is the family's clearest case of a reductase whose pathway output is entirely
  non-sterol. If `functional_coherence` is revisited, note that the catalytic function and
  the ER membrane location are conserved family-wide while the downstream pathway is not,
  so terms should be scoped at the activity and location rather than the pathway.
