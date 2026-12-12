# HYAL2 manual review notes

Automated deep research was attempted with `just deep-research-claude-code human HYAL1`, but the provider failed before producing a report because the `claude_code` backend was not logged in. The review was therefore built manually from the fetched UniProt records, GOA rows, PTHR11769 PAINT slice, Reactome event summaries, and cached primary PMID records.

## Family-level synthesis

PTHR11769 contains several glycosyl hydrolase 56 hyaluronidase subfamilies. HYAL1, HYAL2, HYAL3 and SPAM1 retain the canonical EC 3.2.1.35 hyalurononglucosaminidase activity to different degrees. HYAL1 and HYAL2 form the best-established somatic pathway: HYAL2 is a GPI-anchored cell-surface enzyme that cuts extracellular high-molecular-mass hyaluronan to intermediate fragments, and HYAL1 finishes degradation of internalized fragments in acidic lysosomal compartments. SPAM1/PH-20 is the sperm-surface enzyme that digests the hyaluronan-rich cumulus matrix during fertilization. HYAL3 is less well resolved because the human canonical protein has a curated catalytic line, but several splice isoforms are inactive and many GOA rows are transferred from mouse sperm biology. HYAL4 is the divergent member: the cached Kaneiwa et al. abstract demonstrates human HYAL4 as a chondroitin sulfate hydrolase, so chondroitin-catabolic rows are core and hyaluronan-hydrolase PAINT/Reactome rows need pruning or over-annotation calls.

## Row-review points

- Bare `GO:0005515` protein-binding rows from binary interactome papers were removed under the repository protein-binding policy.
- Stimulus-response rows for UV-B, ROS, IL-1/TNF, FGF, PDGF, chondrogenesis and tumor-growth contexts were treated conservatively because most cited papers measured HYAL expression/activity changes after stimulation rather than direct execution of the response by a HYAL enzyme.
- Abstract-only PMID caches were quoted only from their abstracts. Full-text caches were used for HYAL2 TGF-beta/WWOX signaling and large-scale interactome rows where available.
- PAINT `PTN002622672/GO:0004415` conflicts with the HYAL4 biochemical paper and is marked for removal. The broad `PTN000924992/GO:0030214` and `PTN000205951/GO:0031410` IBDs need pruning before the HYAL4 branch. `PTN002622678/GO:0033906` names the opposite hyaluronan linkage for the HYAL2 clade and is marked for removal.
- The Q9Z2Q3 rat-derived HYAL2 kidney development and renal water absorption transfers were not backed by row-local rat source text in this PR, so those ortholog-derived human rows remain UNDECIDED rather than accepted from the transfer itself.
- The HYAL2 catalytic literature remains partly contradictory: PMID:11296287 did not detect HYAL2 hyaluronidase activity, whereas later HYAL2 and Reactome records curate an acidic hyaluronan-cleavage role; the intrinsic GPI-anchored enzyme versus receptor-complex contribution should be resolved with purified or catalytic-mutant endogenous HYAL2 assays.
