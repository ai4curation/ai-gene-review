# IQGAP1 curation notes

## Evidence scope

`just deep-research-openai human IQGAP1` could not run in this workspace because the local command reported that the OpenAI provider was unavailable and only `claude_code` was configured. I therefore reviewed the cached UniProt, GOA, Reactome, and primary publication files directly rather than using a provider synthesis.

## Key decisions

- Core biochemical activities are active CDC42/RAC binding with stabilization of the GTP-bound state, F-actin binding, calmodulin binding, and PtdInsP3 binding. The family should not inherit `GO:0005096` GTPase activator activity from fungal/Dictyostelium IQGAP-like proteins with conventional GAP activity.
- IQGAP1 has a well-supported non-core MAPK scaffold output through B-Raf/MEK/ERK and EGFR signaling. These rows are retained as non-core because they are pathway outputs of the same multidomain scaffold rather than the conserved Rho/F-actin core.
- Nuclear, apical, ruffle, cell-junction, RNP-granule, midbody and microtubule rows describe specialized pools or proteomic detections and are kept only where the cached paper or a curated Reactome/UniProt record directly states the claim.
- Abstract-only or supplementary-table proteomics rows were left `UNDECIDED` where the cached text did not name IQGAP1 in the assayed compartment.
- The cached human IQGAP1 evidence reviewed here supports broad cytosolic/plasma-membrane Rho-effector and F-actin scaffolding, specialized apical/ruffle/junction/nuclear/microtubule/RNP contexts, and EGFR/MAPK signaling; it does not directly support transferred fibroblast migration, FGF response, PDGF response, basolateral/lateral plasma membrane, slit diaphragm, podocyte development, caveola assembly, or neuron projection annotations.
