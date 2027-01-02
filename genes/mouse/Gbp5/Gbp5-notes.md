# Mouse Gbp5 (Q8CFB4) review notes

Reviewed 2026-12-23 with mouse Gbp2 and Gm12250/Irgb10, its partners in GO-CAM `63a86a8600001865`. No provider
deep-research file existed. PANTHER unreachable: no `Gbp5-phylo.yaml`, no node placement asserted, no IBA row
overruled (all four are ACCEPTed). The completed `genes/human/GBP5` review at HEAD was read - human GBP5 (Q96PP8)
is the donor of every GO_REF:0000119 and GO_REF:0000107 row here, which makes these transfers much better founded
than the GBP1-derived block on Gbp2.

## Two distinct functions

1. **Cluster function (shared with Gbp2):** vacuole lysis -> coating cytosolic bacteria -> recruiting Irgb10 ->
   bacteriolysis -> ligands for caspase-11 and AIM2. Gene-specific evidence: [source: PMID:30589883 "among the GBPs contained in mouse chromosome 3, GBP5 is the most important for Brucella LPS to be recognized by caspase-11 triggering IL-1β secretion and LDH release"], plus the two Francisella/AIM2 papers naming GBP2 and GBP5
   non-redundantly [PMID:25774715, PMID:25774716] and [PMID:27693356] for Irgb10.
2. **NLRP3 rheostat (unique in this family):** [source: PMID:22461501 "GBP5 promoted selective NLRP3 inflammasome responses to pathogenic bacteria and soluble but not crystalline inflammasome priming agents"]; Gbp5-/- mice have
   "pronounced caspase-1 and IL-1β/IL-18 cleavage defects in vitro and impaired host defense and Nlrp3-dependent
   inflammatory responses in vivo". UniProt adds the mechanism: interacts with NLRP3, probably as a tetramer, and
   promotes ASC polymerisation - which is why `GO:0051289` protein homotetramerization is ACCEPTed as more than a
   restatement of dimerisation.

## Nucleotide chemistry

Unlike GBP1, this protein makes no GMP [source: PMID:20180847 "unlike hGBP1, hGBP5a/b and hGBP5ta do not bind GMP or produce any GMP during hydrolysis despite the fact the residues involved in GMP production from hGBP1 are conserved in hGBP5"], matching UniProt's "does not produce GMP". Stated in the GO:0003924 reason so that no GDP phosphatase row
is added here (contrast Gbp2, where the transferred GDP phosphatase row is marked over-annotated).

## Source defect filed

**GO:0003925 (ISS, PMID:20180847)** carries `With/From = UniProtKB:Q8CFB4` - the annotated mouse protein itself -
while the cited paper is about human GBP5. An ISS whose WITH/FROM is its own subject records no donor. Filed as
`WRONG_WITH_FROM`, resource UNIPROT, `requested_change: CHECK`, confidence PROBABLE, candidate correction
UniProtKB:Q96PP8, with a `propagation_review` recording both source entities. The row's term is separately MODIFYed
to GO:0003924, as in the human GBP1 review (GBPs are mechanochemical dynamin-superfamily GTPases, not GAP-regulated
signalling G proteins).

## Action pattern

ACCEPT (49): GTPase activity, GTP binding, oligomerisation (dimer/identical-protein/tetramer), cytoplasmic vesicle
and its membrane, symbiont cell surface, protein targeting, cytolysis in another organism, defense response to
bacterium, activation and positive regulation of innate immune response, type II interferon response, IL-1beta and
IL-18 production, cytokine production in inflammatory response, pyroptotic response, AIM2 and NLRP3 assembly rows.
KEEP_AS_NON_CORE (21): all furin-derived rows (endopeptidase inhibitor activity, Golgi membrane/apparatus, protein
localization to Golgi, perinuclear region, defense response to virus, antiviral innate immune response, symbiont
entry into host cell, protein maturation) - specific and real in the human donor, unassayed in mouse - plus
response to bacterium (IEP) and cellular response to LPS (the protein liberates the ligand rather than sensing it).
TOO_GENERAL (5): cytoplasm x3, molecular function inhibitor activity, regulation of defense response. REMOVE (1):
the bare GO:0005515 row, whose partner is mouse Nlrp3 - its content is carried by GO:1900227 and GO:0051289.

## Validation

`just validate mouse Gbp5` passes; `quote_check`: 402 quotes verified, 0 not found.
