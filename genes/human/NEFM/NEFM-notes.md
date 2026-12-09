# NEFM manual review notes

Automated deep research was attempted for NEFM in this worktree but neither Falcon nor Perplexity-lite was available in the configured local provider set. The family was therefore reviewed manually from the cached GOA references, UniProt records, PAINT `PTHR45652` extracts, and the already-reviewed human DES and GFAP records in the same PANTHER family.

NEFM was reviewed as the phosphorylated medium-chain neurofilament subunit. UniProt and PMID:14662745 support an axonal neurofilament role tied to radial axonal growth; PMID:17498690 was left unresolved for microtubule binding because the cached review abstract is too indirect. Bare `GO:0005515` IPI rows were removed under the protein-binding policy while preserving every row's WITH/FROM accession.

QuickGO was used on 2026-12-09 to identify the source of the unresolved NEFM postsynaptic PAINT row. Mouse Nefm carries GO:0099160 from SynGO/PMID:25869803, whose abstract identifies "all four NF subunits as integral resident proteins of synapses", and PAINT had placed that row at PTN002902024. The family review now recommends moving the IBD to the Euarchontoglires NEFM node; human NEFM is inside the proposed clade, so the human row was kept as a specialized, non-core postsynaptic pool rather than as the core axonal neurofilament location.
