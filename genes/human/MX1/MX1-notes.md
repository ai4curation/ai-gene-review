# MX1 / PTHR11566 review notes

Deep research through an external provider was unavailable in this lane, so this
review was built from the seeded UniProt and GOA records, the existing PTHR11566
family review, the GO-CAM index, Reactome, and the primary papers cached by
`just fetch-gene`.

PTHR11566 is the broader dynamin superfamily. DNM1, DNM2, DNM1L, DNM3 and OPA1
were already reviewed on `main`; this split covers the unreviewed human Mx
antiviral subfamilies, MX1/MxA (`PTHR11566:SF217`) and MX2/MxB
(`PTHR11566:SF46`).

MX1/MxA is an interferon-induced large dynamin-like GTPase whose direct
literature centers on antiviral restriction from cytoplasmic and smooth
ER-associated membranes. PMID:15355513 places MxA on a smooth-ER
subcompartment where La Crosse virus N protein accumulates, while
PMID:11880649 and PMID:15047845 show perinuclear complexes with bunyavirus or
nairovirus nucleocapsid proteins and block of viral genome replication.
PMID:20428112 and PMID:25295396 support the homotypic assembly and GTPase cycle
that make MxA a mechanochemical antiviral effector. The apoptosis row was corrected to
positive regulation because PMID:9389754 reports that "Forced expression of MxA in Hep3B
cells enhances their sensitivity to mitomycin C and induces apoptosis" and the stronger
PMID:21992152 infection/ER-stress study shows that "MxA enhances ER stress signaling in
cells infected with influenza virus" and that "TM-induced cell death was also accelerated
by MxA".

The `GO:0031965 nuclear membrane` and HPA `GO:0005829 cytosol` rows came from
`GO_REF:0000052`. On 2026-12-01, the Human Protein Atlas MX1 subcellular page
reported: Localized to the Nuclear membrane (supported), Cytosol (supported).
I therefore kept the HPA-backed cytosol and nuclear-membrane rows as
experimentally supported but non-core relative to the ER-associated antiviral
pool.

The PTHR11566 family review supports the root `GO:0003924 GTPase activity` and
`GO:0005737 cytoplasm` IBDs for MX1 and MX2. It already marks the root
microtubule and microtubule-binding placements as needing pruning for the
intramitochondrial OPA1 clade and leaves the rest of the superfamily's scope
unresolved. I treated the MX1/MX2 microtubule rows as
`MARK_AS_OVER_ANNOTATED` rather than confident errors because there is no direct
Mx-clade evidence in the cached literature, but the current family review has
not scoped an Mx-specific PAINT loss. Plasma membrane was marked over-annotated
and traced to a classical-dynamin projection. Synapse, presynapse and synaptic
vesicle budding were removed as classical-dynamin projections not kept as Mx
functions.

Most bare `GO:0005515 protein binding` rows were removed under the repository's
generic protein-binding policy. The CCHFV nucleoprotein row was modified to
`GO:0140311 protein sequestering activity`, the TRPC3/TRPC4/TRPC6 rows were
modified to `GO:0044325 transmembrane transporter binding`, the UAP56/URH49
rows were modified to `GO:0017151 DEAD/H-box RNA helicase binding`, and MxA
homotypic assembly was kept as `GO:0042802 identical protein binding` using the
targeted MxA structural and GTPase papers instead of the large-scale interactome
rows.
