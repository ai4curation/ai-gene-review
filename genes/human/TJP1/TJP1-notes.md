# TJP1 manual review notes

## 2026-12-12

TJP1/ZO-1 is the long ZO paralog and the best-established cytoplasmic tight-junction
scaffold in the family. UniProt's curated function statement summarizes the conserved
ZO role as "link[ing] tight junction (TJ) transmembrane proteins such as claudins,
junctional adhesion molecules, and occludin to the actin cytoskeleton"; its
subcellular-location comment places TJP1 at the "Cytoplasmic side" of the "Cell
membrane" and "Cell junction, tight junction" [UniProt Q07157].

PMID:25753039 is the major primary paper for the GOA endothelial rows. In primary
human dermal microvascular endothelial cells, ZO-1 depletion disrupts junctional
myosin/actin organization, lowers the tensile force on VE-cadherin, reduces collective
migration and reduces in vitro and in vivo angiogenic behavior. The same paper shows
that "ZO-1 was required for junctional recruitment of JACOP, which, in turn,
recruited p114RhoGEF" and concludes that ZO-1 orchestrates "spatial actomyosin
organization, tuning cell-cell tension, migration, angiogenesis, and barrier
formation" [PMID:25753039].

The large block of PMID:36115835 IPI rows comes from a quantitative PDZ/PBM
fragmentomics screen. Those rows keep their own WITH/FROM partners, but they are all
bare GO:0005515 protein-binding rows and should be removed as uninformative unless a
paper establishes a more specific TJP1 molecular function for that partner.
The cached TJP1 rows from PMID:29771433 and PMID:25468996 are phenotype/proximity
leads rather than direct TJP1 functions: the first reports that "microRNA-23a-3p
expression markedly affects the proliferation and apoptosis of hCMEC/D3 cells" and
that similar results followed ZO-1 perturbation [PMID:29771433], while the second
used E-cadherin-BirA* to biotinylate "neighboring proteins, whether they interact
with it directly or indirectly" [PMID:25468996].

ZO-1 also has a direct actin-filament-binding activity that is not present in the
current GOA file. UniProt maps this to a C-terminal actin-binding region, and the
cached primary abstracts report that a GST fusion of the ABR "can bind directly
to F-actin in vitro" [PMID:12354695] and that "the unique proline-rich C-terminal
half of ZO-1 cosediments with F-actin" [PMID:9792688].

The 2026-12-12 follow-up tried `just deep-research human TJP1 --provider perplexity`,
but the deep-research wrapper reported that the Perplexity provider was unavailable.
PMID:16923393, fetched as abstract-only for this follow-up, supports a ZO-1/ZO-2
role in claudin polymerization during tight-junction strand formation [source: PMID:16923393 "These findings indicate that ZO-1 and ZO-2 can independently determine whether and where claudins are polymerized."]. Because the cached abstract does not identify
the assayed species or constructs, this round did not add a human TJP1 NEW row.
