# NPY manual review notes

Automated deep research was attempted with `perplexity-lite`, but this checkout only exposed `claude_code` as a configured provider, so no provider-labelled research artifact was fabricated. The NPY review was curated manually from the fetched UniProt record, GOA rows, Reactome event `R-HSA-9622981`, and the cached PubMed records cited by GOA.

NPY is the canonical secreted pro-neuropeptide Y precursor in this family. The mature amidated peptide is a high-affinity ligand for Y-family neuropeptide receptors and mediates core neuroendocrine signaling, including feeding and vasoconstrictor physiology, while very broad extracellular and signaling parent rows were kept as non-core or refined only when their own evidence supported the more specific term.

## 2026-12-01 rat Ensembl-Compara physiology rows

The Ensembl-Compara projections from rat Npy (`UniProtKB:P07808`) were checked against the current rat QuickGO source references. The receptor-proximal rows for Y-family signaling and presynaptic glutamate-release inhibition were retained as non-core where their rat sources directly assayed NPY addition or receptor activation. The immune paw-edema, monocyte/endotoxemia, beta-amyloid cortical-culture, alcohol/drinking, photoperiodism and body-weight rows stayed over-annotated because their source papers are context-heavy organismal or expression-phenotype studies rather than conserved work done by the mature human peptide. QuickGO maps the projected ERK1/2 row to PMID:21595512; that cache is abstract-only because PMC blocks the XML and HTML fallbacks, and the accessible abstract supports Y5R-dependent proliferation but not the ERK assay, so the human row remains `UNDECIDED`.
