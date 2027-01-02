# NRG3 notes

## 2026-12-10 NRG family review

`just deep-research human NRG3 --provider perplexity` could not run in this
checkout because the wrapper reported that only `claude_code` was configured.
No `NRG3-deep-research-*` file was written, so this review used the cached
GOA/UniProt/PAINT context and the cached publications seeded from existing
GOA references.

NRG3 is the neural-enriched human member of the PTHR11100 NRG3 branch. The
discovery abstract directly supports an EGF-like domain that binds and
activates ERBB4 [source: PMID:9275162 "NRG3 binds to ErbB4 expressed on cells and stimulates tyrosine phosphorylation of this receptor"], and a cross-family
ErbB activation comparison found that NRG3 and NRG4 stimulate ErbB4
phosphorylation but not ErbB3 signaling [source: PMID:12466964 "Neuregulin3 and Neuregulin4 stimulate modest amounts of ErbB4 tyrosine phosphorylation"].
The orbitofrontal-cortex synaptic-plasticity paper supports an NRG3/ErbB4
role in nicotine-dependent synaptic physiology [source: PMID:29114105 "nicotine controls synaptic plasticity in the OFC through NRG3/ErbB4-dependent regulation of GABAergic inhibition"].

GOA also contained inherited nervous-system-development, negative-chemotaxis
and glutamatergic-synapse terms. The NRG3 biology is neural, but the cached
abstracts do not place the human ligand itself in a glutamatergic synapse or
show direct execution of a chemotaxis process, so those rows were downgraded
while preserving the supported ERBB4 ligand and signaling annotations as the
core.
