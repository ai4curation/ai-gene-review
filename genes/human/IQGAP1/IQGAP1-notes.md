# IQGAP1 curation notes

## Evidence scope

`just deep-research-openai human IQGAP1` could not run in this workspace because the local command reported that the OpenAI provider was unavailable and only `claude_code` was configured. A fallback `just deep-research human IQGAP1 --provider perplexity` also failed because the provider was unavailable locally. I therefore reviewed the cached UniProt, GOA, Reactome, and primary publication files directly rather than using a provider synthesis.

## Key decisions

- Core biochemical activities are CDC42/RAC binding with stabilization of the GTP-bound state, F-actin binding, calmodulin binding, and PtdInsP3 binding. Reactome and UniProt support binding of activated CDC42/RAC1, while UniProt's CC SUBUNIT block also reports the CDC42 interaction in GTP-bound and nucleotide-free state from PMID:15355962. The family should not inherit `GO:0005096` GTPase activator activity from fungal/Dictyostelium IQGAP-like proteins with conventional GAP activity.
- IQGAP1 has a well-supported non-core MAPK scaffold output through B-Raf/MEK/ERK and EGFR signaling. These rows are retained as non-core because they are pathway outputs of the same multidomain scaffold rather than the conserved Rho/F-actin core.
- Nuclear, apical, ruffle, cell-junction, RNP-granule, midbody and microtubule rows describe specialized pools or proteomic detections and are kept only where the cached paper or a curated Reactome/UniProt record directly states the claim.
- Most abstract-only or supplementary-table proteomics rows were left `UNDECIDED` where the cached text did not name IQGAP1 in the assayed compartment; the extracellular-exosome rows are kept because PMID:19199708 independently names IQGAP1 in parotid exosomes.
- PMID:22662192 and Reactome support IQGAP1 association with nephrin and slit-diaphragm proteins in podocytes, so the podocyte rows are judged against those primary podocyte barrier data rather than left as evidence gaps.
- Mouse-derived FGF and PDGF process transfers from the one-to-one mouse IQGAP1 ortholog are kept as non-core growth-factor/MAPK outputs, and polarized basolateral/lateral epithelial membrane transfers from the same donor are kept where PMID:35601831 directly supports the mouse donor localization. Neuron-projection transfers remain `UNDECIDED` where the cached evidence does not let this review check the exact claim row-by-row.
