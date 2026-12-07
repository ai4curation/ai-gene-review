# RXRG manual notes

## Research attempts

- `just deep-research human RXRG --provider perplexity` failed because the provider was unavailable in this checkout before the RXR paralog reviews were written.
- `just deep-research-claude-code human RXRG --timeout 300` failed because the Claude Code process was not logged in before the RXR paralog reviews were written.
- `just paint-losses human RXRG` reported no IRD or IKR loss on the RXRG lineage in PANTHER PTHR24083.

## RXR family mechanism

- The in-repo PTHR24083 family review identifies RXRA/RXRB/RXRG as the NR2B retinoid X receptor subgroup within the broader NR2 nuclear receptor PANTHER family.
- UniProt annotates RXRG as a retinoic-acid receptor; the RXRG record says that retinoic-acid receptors bind as heterodimers to target response elements in response to all-trans or 9-cis retinoic acid, and that RAR/RXR heterodimers bind to retinoic acid response elements composed of tandem 5'-AGGTCA-3' sites.
- The PTHR24083 PAINT cache assigns PTN000638895 to the conserved nuclear-hormone-receptor functions GO:0005634, GO:0000978, GO:0004879, GO:0006357, and GO:0030154, and assigns the RXR/RAR child node PTN002786703 to GO:0090575, GO:0007399, GO:0045944, and GO:0048384.
- UniProt places RXRG in the nucleus and cytoplasm.
- RXRG is an NR2B retinoid X receptor and a heterodimeric partner for nuclear receptors such as RARs and LXRs; it is not an NR3 steroid hormone receptor, so GO:0003707 nuclear steroid receptor activity and its GO:0030518 pathway projection are the wrong nuclear-receptor branch for RXRG.

## Reactome compartment checks

Reactome ContentService `data/query` was checked for RXRG rows whose cached event summaries do not literally state the GO cellular-component compartment.

- R-HSA-376419, Formation of NR-MED1 Coactivator Complex: compartment nucleoplasm; participants include RXRA, RXRB, and RXRG.
- R-HSA-382096, Formation of NR-NCOR Corepressor Complex: compartment nucleoplasm; participants include RXRA, RXRB, and RXRG.
- R-HSA-5334854, RAR:RXR binds SUMO-CRABP2:atRA: compartment nucleoplasm; participants include RXRA, RXRB, and RXRG.
- R-HSA-5634103, SUMO-CRABP2 dissociates from atRA:RAR:RXR: compartment nucleoplasm; participants include RXRA, RXRB, and RXRG.
- R-HSA-9009817, Acitretin binds to RAR:RXR: compartment nucleoplasm; participants include RXRA, RXRB, and RXRG.
