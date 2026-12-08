# DHPS notes

## Scope

Human DHPS is the only human Swiss-Prot member of `PANTHER:PTHR11703` in the
local PANTHER entry index. The fetched QuickGO file has 58 GOA rows, not a
header-only failed fetch:

- 39 bare `GO:0005515` protein-binding IPI rows from large interactome studies
  or from the EIF5A/EIF5A2 substrate paper
- 3 `GO:0042802` identical protein-binding rows for the DHPS homotetramer
- 3 cytosol rows, 1 PAINT cytoplasm row
- DHPS catalytic and process rows for deoxyhypusine synthesis, spermidine
  metabolism, peptidyl-hypusine biosynthesis, translation, protein maturation,
  and proliferation

`just deep-research-falcon human DHPS --fallback perplexity-lite` was attempted
for literature retrieval, but Falcon failed before writing a provider file
because the prompt template `templates/gene_research_go_focused.md` was absent
and the fallback provider was unavailable in this environment. The review was
therefore written from the fetched GOA/UniProt records, cached publications,
Reactome entries, and the local PANTHER/PAINT slices.

## Direct function

DHPS is the first enzyme of eIF5A hypusination. Its UniProt FUNCTION and
CATALYTIC ACTIVITY records describe NAD-dependent oxidative cleavage of
spermidine followed by transfer of the butylamine group to a critical eIF5A
lysine, yielding deoxyhypusyl-eIF5A. Reactome's human forward reaction
`R-HSA-204647` places the DHPS tetramer in cytosol and gives the same
eIF5A+spermidine+NAD+ reaction. Abstract-only PMID:7673224 and PMID:8549832
both report active recombinant human DHPS; abstract-only PMID:30661771 reports
that disease-associated DHPS missense/deletion variants reduce or abolish
in-vitro activity and reduce eIF5A hypusination in cells.

The broad `GO:0051604` protein-maturation row and `GO:0008216` spermidine
metabolic process row are not wrong, but are best refined to
`GO:0008612` peptidyl-hypusine biosynthetic process and `GO:0046203`
spermidine catabolic process, respectively. The old `GO:0006412` translation
and `GO:0008284` positive regulation of cell population proliferation TAS rows
describe downstream consequences of hypusinated eIF5A, not direct DHPS work, so
they are over-annotations.

## PAINT

PAINT currently places `GO:0005737`, `GO:0008216`, and `GO:0034038` IBD rows at
the PTHR11703 family root `PTN000193988`. The human DHPS IBA rows are safe
because P49366 is an experimental seed for the spermidine and DHPS-activity rows, the nearest
mammalian cytoplasm seed is the mouse ortholog, and the nearest mammalian seed for spermidine
metabolism and DHPS activity is the rat ortholog. The root node is broader than the
experimental seed distribution, though: every seed for all three root rows sits
inside the eukaryotic branch (`PTN000193990` in PANTHER 19), and the root also
covers bacterial deoxyhypusine-synthase-like proteins outside hypusine biology.

UniProt lists the Short splice isoform `P49366-2` as inactive, so the review records that
isoform-specific catalytic distinction separately from the generated `alternative_products`
list.

`PTHR11703:SF0` has the official label `DEOXYHYPUSINE SYNTHASE` and contains
human DHPS. Its PANTHER entry list also contains diverged plant
homospermidine-synthase paralogs and the Trypanosoma brucei regulatory DHSp
subunit, so the family review records the root IBDs as too deep rather than
claiming that the whole subfamily is uniformly active DHPS.

## Module

Human hypusine biosynthesis is a two-step module. DHPS transfers spermidine's
butylamine moiety onto eIF5A to make deoxyhypusyl-eIF5A, and DOHH hydroxylates
that intermediate to mature hypusyl-eIF5A. The existing fly
`dmel_hypusine_biosynthesis` module uses the same two-step boundary, with eIF5A
as the substrate rather than as a module part. No human production GO-CAM covers
the full DHPS/DOHH process in `gocams/index.tsv`; the production models that
hit this process are mouse and fly models.
