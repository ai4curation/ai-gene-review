# Manual deep research for Leishmania donovani A4ZZ93

`just deep-research-falcon LEIDO A4ZZ93 --fallback perplexity-lite` could not
run in this checkout because the local tool listed only the `claude_code`
provider and then failed to import `agentapi`. I therefore reviewed the fetched
UniProtKB record, the cached PMID:19880510 abstract, the completed
L. donovani B5APK2/DHS34 review, and the cached PTHR11703 family snapshots
manually.

PMID:19880510 is the key primary paper. Chawla et al. identified two DHS-family
proteins in the L. donovani genome: inactive chromosome-20 DHSL20 and active
chromosome-34 DHS34. The abstract reports that DHSL20 lacks a critical lysine
and recombinant DHSL20 had no DHS activity in vitro, whereas recombinant DHS34
effectively catalyzed deoxyhypusine synthesis. UniProtKB A4ZZ93 further curates
Leu-344 as the missing active-site residue and records that an L344K mutant
remained catalytically inactive.

A4ZZ93 is a reviewed Swiss-Prot protein and is assigned to PANTHER
`PTHR11703:SF0`, the same broad subfamily that contains human DHPS and the
T. brucei catalytically dead DHSp regulatory subunit. The active L. donovani
DHS34 paralog B5APK2 is in the small trypanosomatid active-enzyme subfamily
`PTHR11703:SF1`. PTHR11703 has root PAINT IBDs for cytoplasm, deoxyhypusine
synthase activity, and spermidine metabolic process, but the A4ZZ93 GOA
snapshot contains no GO-Central IBA rows because L. donovani is currently a
zero-IBA taxon.

The GOA rows on A4ZZ93 are therefore automated family overreach rather than
species-specific evidence. The generic cytoplasm row is plausible for a soluble
DHS-like fold, but no paper has localized endogenous DHSL20 or shown where it
acts. The peptidyl-hypusine biosynthetic-process and deoxyhypusine synthase
activity rows should be removed: they project the active DHS enzyme's eIF5A
modification role onto a paralog that the L. donovani paper assayed directly
and found inactive.

Candidate PAINT request: once PTHR11703 activity and process IBDs are moved off
the LUCA root, PAINT should still prevent those terms from propagating to
A4ZZ93/DHSL20 unless the family split already separates the inactive
trypanosomatid branches. The direct L. donovani inactivity assay makes A4ZZ93 a
good member-exception or loss candidate.
