# Manual deep research for Leishmania donovani A4ZZ93

`just deep-research-falcon LEIDO A4ZZ93 --fallback perplexity-lite` could not
run in this checkout because the local tool listed only the `claude_code`
provider and then failed to import `agentapi`. I therefore reviewed the fetched
UniProtKB record, the cached PMID:19880510 abstract, the cached full text for
PMID:23525104, the completed L. donovani B5APK2/DHS34 review, and the cached
PTHR11703 family snapshots manually.

PMID:19880510 is the key primary paper. Chawla et al. identified two DHS-family
proteins in the L. donovani genome: inactive chromosome-20 DHSL20 and active
chromosome-34 DHS34. The abstract reports that DHSL20 lacks a critical lysine
and recombinant DHSL20 had no DHS activity in vitro, whereas recombinant DHS34
effectively catalyzed deoxyhypusine synthesis. UniProtKB A4ZZ93 further curates
Leu-344 as the missing active-site residue and records that an L344K mutant
remained catalytically inactive.

Nguyen et al. then showed that the orthologous T. brucei catalytically dead
DHSp subunit is not a dead-end paralog: it co-purifies with the active DHSc
subunit as a 2:2 heterotetramer and activates the purified enzyme complex by
about 3000-fold. Their paper separated two trypanosomatid DHS groups on
different chromosomes, one retaining the catalytic Lys and one lacking it; the
combination of that two-chromosome Leishmania pattern with Chawla et al.'s
chromosome-20 inactivity result makes A4ZZ93/DHSL20 the likely L. donovani
ortholog of the T. brucei DHSp prozyme branch.

A4ZZ93 is a reviewed Swiss-Prot protein and is assigned to PANTHER
`PTHR11703:SF0`, the same broad subfamily that contains human DHPS and the
T. brucei catalytically dead DHSp regulatory subunit. The active L. donovani
DHS34 paralog B5APK2 is in the small trypanosomatid active-enzyme subfamily
`PTHR11703:SF1`. PTHR11703 has root PAINT IBDs for cytoplasm, deoxyhypusine
synthase activity, and spermidine metabolic process, but the A4ZZ93 GOA
snapshot contains no GO-Central IBA rows because L. donovani is currently a
zero-IBA taxon.

The GOA rows on A4ZZ93 are therefore mixed. The generic cytoplasm row is
plausible for a soluble DHS-like fold, but no paper has localized endogenous
DHSL20 or shown where it acts. The peptidyl-hypusine biosynthetic-process row
should be kept as the likely process context for an activating prozyme subunit,
whereas the deoxyhypusine synthase activity row overstates the evidence by
using `enables` for a paralog that the L. donovani paper assayed directly and
found inactive in isolation.

Candidate PAINT request: once PTHR11703 activity and process IBDs are moved off
the LUCA root, PAINT should still prevent an `enables GO:0034038` annotation
from propagating to A4ZZ93/DHSL20 unless the family split already separates the
inactive trypanosomatid branches. The direct L. donovani inactivity assay makes
A4ZZ93 a good member-exception or loss candidate for the standalone activity
row, while the Nguyen et al. prozyme paper argues against pruning
peptidyl-hypusine biosynthetic process from the DHSL20-like branch.
