# PFS230 curation notes

This review covers *P. falciparum* 3D7 `PFS230` / `PF3D7_0209000`, the large
P230 gamete-surface 6-cysteine protein (`UniProtKB:P68874`). `just fetch-gene
PLAF7 PFS230` seeded four existing GO rows: EXP and IEA rows for `GO:0005886`
plasma membrane, and EXP and IEA rows for `GO:0009986` cell surface.

## Evidence summary

Williamson et al. 1996 is abstract-only in the cache. Its abstract is enough to
support all four existing component rows: it says Pfs230 is made as a 360 kDa
protein at the parasitophorous vacuole/parasite plasma membrane and that
emergent gametocytes process it to a 310 kDa form on the exterior gamete
surface. The abstract does not by itself establish membrane sidedness beyond
`GO:0009986` cell surface, so the review does not add `GO:0009897` external
side of plasma membrane.

Kumar and Wizel 1992 is also abstract-only. The abstract supports Pfs230
membership in the disulfide-sensitive 230/48/45 kDa gamete-surface complex, but
not a direct binding function for Pfs230.

Eksi et al. 2006 is the key phenotype paper and is abstract-only locally. Its
abstract reports that two independent Pfs230 disruption clones still emerge from
RBCs and exflagellate to produce microgametes, but that exflagellating
Pfs230-minus males cannot interact with uninfected RBCs or form exflagellation
centres. I therefore added `GO:0044650` adhesion of symbiont to host cell and
did not add male gamete generation or downstream mosquito/oocyst development
terms.

UniProt's `CC:FUNCTION` sentence on `P68874` cites Eksi et al. for all of RBC
binding, male gamete exflagellation and male/female gamete fusion. That overstates
the locally visible abstract, which says Pfs230 disruptants exflagellate and
produce microgametes and does not directly discuss gamete fusion, so the review
records a `PROBABLE` `source_defects` query against the UniProt FUNCTION text.

The 2020 and 2021 Pfs230D1 papers establish domain 1 as a surface-exposed,
6-cysteine, structurally tractable transmission-blocking antibody target. The
2020 paper still says the biological role of Pfs230 or the Pfs230-Pfs48/45
complex is poorly understood, so neither a direct erythrocyte-receptor binding
MF nor protein-complex scaffold activity is justified yet.

## Candidate PAINT request

PFS230 is another `PTHR38796:SF1` six-cysteine protein, like PFS230P, P47 and
PF12. Current QuickGO has no IBA row for this PLAF7 entry, consistent with the
PLAF7 export gap identified in `projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md`.

The candidate PAINT request matches the PFS230P review: inspect PANTHER family
`PTHR38796`, split the coarse 6-cysteine clade enough to distinguish P230/P230p
from P36/P36p and P12/P41-like merozoite proteins, and decide whether the
experimentally supported P. falciparum P230/P230p branch warrants inherited
gamete surface localization. The erythrocyte-attachment phenotype should not be
placed above the human-malaria P230/P230p branch unless the tree separates
rodent P230/P230p descendants where the same activity was not observed.
