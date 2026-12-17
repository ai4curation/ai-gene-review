# MX2 / PTHR11566 review notes

Deep research through an external provider was unavailable in this lane, so this
review was built from the seeded UniProt and GOA records, the existing PTHR11566
family review, Reactome, and the primary papers cached by `just fetch-gene`.

MX2/MxB shares the dynamin-like GTPase fold with MxA but has a distinct
nuclear-pore antiviral role. PMID:8798556 established MxB as a functional
GTPase with cytoplasmic and nuclear pools, PMID:15184662 placed MxB at the
cytoplasmic face of nuclear pores and showed that GTPase-defective mutants
block nuclear import, and PMID:24048477 plus PMID:24121441 identified MX2 as an
interferon-induced HIV-1 restriction factor that blocks a late post-entry,
capsid-dependent step before normal nuclear accumulation and integration of
viral DNA.

PMID:24121441 found that the K131A and T151A mutations, which inhibit GTP
binding and hydrolysis, did not block anti-HIV-1 activity. I therefore retained
GTPase activity as a core conserved molecular function of MX2/MxB, but did not
make that enzymatic activity the molecular function directly carrying
`GO:0051607 defense response to virus`.

The regulation of nucleocytoplasmic transport and cell-cycle rows both come
from PMID:15184662. I retained the cell-cycle row as non-core because MX2 RNAi
delayed G1/S progression, but marked the nucleocytoplasmic-transport row
over-annotated because the nuclear-import block was observed with
GTPase-defective mutants and MxB depletion did not block nuclear import.

The PTHR11566 family review supports the root `GO:0003924 GTPase activity` and
`GO:0005737 cytoplasm` IBDs for MX1 and MX2. It already marks the root
microtubule and microtubule-binding placements as needing pruning for the
intramitochondrial OPA1 clade and leaves the rest of the superfamily's scope
unresolved. I treated the MX1/MX2 microtubule rows as
`MARK_AS_OVER_ANNOTATED` rather than confident errors because there is no direct
Mx-clade evidence in the cached literature, but the current family review has
not scoped an Mx-specific PAINT loss. Plasma membrane, synapse, presynapse and
synaptic vesicle budding are classical-dynamin projections and were not kept as
Mx functions.

All bare `GO:0005515 protein binding` rows were removed under the repository's
generic protein-binding policy.
