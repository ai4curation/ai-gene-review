# ANOGA NPF notes

## Manual literature search

The standard deep-research step was attempted with `just deep-research-falcon
ANOGA NPF --fallback perplexity-lite`, but this checkout's installed
`deep-research-client` exposed only the `claude_code` provider, so automated
Falcon/Perplexity research was unavailable for this review.

Manual searches for `Anopheles gambiae neuropeptide F`, `Ang-NPF`, `Ang-NPFR`,
`AGAP004642`, `Q7Q7R8`, and `Anopheles NPF larval foraging social behavior`
identified two direct A. gambiae references:

- PMID:12364794 describes a genome-wide survey of neuropeptide and peptide
  hormone genes in A. gambiae; UniProt cites it as direct evidence for the
  mature Q7Q7R8 chain and C-terminal amidation.
- PMID:15626509 cloned A. gambiae npf and npfr cDNAs and measured
  high-affinity Ang-NPF binding to membranes from cells expressing Ang-NPFR.

Manual searches found sequence, receptor-binding, and expression evidence for
A. gambiae npf but did not find a within-species behavioral assay that tests
larval foraging, social behavior, or a response to food. The GOA behavioral
process rows for npf are ISS transfers from Drosophila NPF; Drosophila papers
support the source annotations, but the mosquito literature currently supports
the conserved secreted ligand/receptor signaling activity rather than those
specific behavioral outputs.

The Aedes aegypti NPF entry Q8MP00 is another mosquito NPF source in the
UniProt by-similarity comment, but it currently carries only an
extracellular-region GO annotation and therefore does not support the three
Drosophila-derived A. gambiae behavioral rows. Aedes NPF and A. gambiae NPF
both support the conserved mosquito secreted-peptide and receptor-ligand
biology, but the behavioral process source is Drosophila NPF; these mosquito
records do not show the Drosophila larval substrate-burrowing or
cooperative-burrowing phenotypes in aquatic mosquito larvae.

The Q7Q7R8 UniProt entry has no PANTHER family cross-reference. `just
paint-losses ANOGA NPF` therefore reported no PAINT lineage to inspect for this
gene.
