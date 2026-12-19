# VASP manual review notes

Provider deep research failed in this worktree because the OpenAI gene-research template was unavailable and the fallback provider was not installed, so this pass used cached UniProt, PAINT/phylo outputs, Reactome summaries and primary literature caches.

- VASP's conserved function is processive actin-filament elongation: UniProt curates EVH2 Block A as G-actin binding, Block B as F-actin/subcellular-location, and Block C as tetramerization; PMID:17914456 shows the VASP poly-Pro segment and G-actin-binding domain cooperating to recruit profilin-actin; PMID:24076653 supports clustered VASP driving processive actin elongation in filopodium initiation.
- Focal adhesion, lamellipodium membrane and filopodium membrane are direct recruitment contexts for the actin-elongation machinery. PMID:7828592 placed overexpressed human VASP at stress fibers, focal adhesions and F-actin-containing protrusions, while PMID:8836115 and PMID:10801818 support vinculin/zyxin as EVH1-domain docking partners for focal-contact localization.
- VASP subcellular-location text lists cytoplasm/cytoskeleton, focal adhesion, tight junction, stress fiber, actin filaments and plasma-membrane localization in protruding lamellipodia/filopodial tips, but not postsynapse or glutamatergic synapse.
- Most GO:0005515 IPI rows are interaction-map assertions, including IntAct screen rows, and were removed under the bare protein-binding policy instead of being retained as individual generic functions.
- Reactome ContentService data/query/R-HSA-428534 included the compartment record `"displayName":"cytosol","accession":"0005829"` for the recruitment of profilin by Ena/VASP proteins.
- Reactome ContentService data/query/R-HSA-446364 included the compartment record `"displayName":"cytosol","accession":"0005829"` for the migfilin/VASP event.
