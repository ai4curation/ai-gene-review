# MAPKAPK5 manual review notes

## Manual curation

Deep research was not available during this review. I reviewed the cached UniProt entry, seeded GOA rows, local PMID caches, the PAINT tree summary in `MAPKAPK5-phylo.yaml`, and the cached Reactome events for TP53, FOXO, HSPB1, DNAJB1, KALRN, RHEB, and CDC42EP phosphorylation.

MAPKAPK5/PRAK is a MAPK-activated protein kinase, not a MAP kinase kinase. PMID:9628874 cloned PRAK as a p38-regulated/activated Ser/Thr kinase and showed p38-dependent Thr182 activation followed by HSP27 phosphorylation. PMID:17254968 supports the oncogenic Ras/p38/MAPKAPK5/TP53 branch, and Reactome summarizes direct phosphorylation of TP53 Ser37 by activated MAPKAPK5 in that setting.

PMID:21329882 supports a MAPKAPK5-FOXO3-miR-34b/c-MYC negative feedback loop, but its local cache is abstract-only and does not mention MAPKAPK5 autophosphorylation; the autophosphorylation row is therefore left unresolved rather than borrowed from Reactome's MAPK6/MAPK4 activation text. The telomerase-screen PMID:21531765 cache is also abstract-only and names ERK8 rather than MAPKAPK5, so the telomerase-maintenance and RNAP II transcription rows remain unresolved.

PMID:26758977 supports a contextual RAGE/amyloid-beta branch: it identifies PRAK as a RAGE interactor and shows that PRAK knockdown rescues Abeta-induced mTORC1 inactivation and reduces Abeta-induced autophagosome formation. The direct molecular role remains kinase signaling downstream of RAGE, not a core autophagy function.

The PTHR24349 PAINT rows for `GO:0004683`, `GO:0005516`, and `GO:0009931` are family-root placements in a heterogeneous CAMK superfamily. `MAPKAPK5-phylo.yaml` shows that calmodulin binding and calcium/calmodulin-dependent kinase activity are seeded outside the MAPKAPK5 clade; the calcium-dependent kinase row is seeded by very distant Plasmodium/plant CDPK paralogs.

## Reactome event compartments

Queried the Reactome ContentService detail endpoint `https://reactome.org/ContentService/data/query/<stable_id>` on 2026-12-05 for the event compartments behind the MAPKAPK5 TAS rows:

- Reactome R-HSA-3238999 compartment: nucleoplasm.
- Reactome R-HSA-3239014 compartment: nucleoplasm.
- Reactome R-HSA-3239019 compartment: nucleoplasm.
- Reactome R-HSA-5687088 compartment: nucleoplasm.
- Reactome R-HSA-5687091 compartment: nucleoplasm.
- Reactome R-HSA-5687094 compartment: nucleoplasm.
- Reactome R-HSA-5687101 compartment: cytosol.
- Reactome R-HSA-5687115 compartment: nucleoplasm.
- Reactome R-HSA-5687120 compartment: nucleoplasm.
- Reactome R-HSA-5687121 compartment: cytosol.
- Reactome R-HSA-5687123 compartment: nucleoplasm.
- Reactome R-HSA-5690245 compartment: cytosol.
- Reactome R-HSA-5690250 compartment: cytosol.
- Reactome R-HSA-5692768 compartment: cytosol.
- Reactome R-HSA-5692770 compartment: cytosol.
- Reactome R-HSA-5692775 compartment: cytosol.
- Reactome R-HSA-5692779 compartment: nucleoplasm.
- Reactome R-HSA-5692781 compartment: cytosol.
