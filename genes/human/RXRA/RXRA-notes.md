# RXRA manual notes

## Research attempts

- `just deep-research human RXRA --provider perplexity` failed because the provider was unavailable in this checkout.
- `just deep-research-claude-code human RXRA --timeout 300` failed because the Claude Code process was not logged in.
- `just paint-losses human RXRA` reported no IRD or IKR loss on the RXRA lineage in PANTHER PTHR24083.

## RXR family mechanism

- The in-repo PTHR24083 family review identifies RXRA/RXRB/RXRG as the NR2B retinoid X receptor subgroup within the broader NR2 nuclear receptor PANTHER family.
- UniProt annotates RXRA as a retinoic-acid receptor transcription factor: the RXRA record says that RXRA forms homo- or heterodimers with RARs, binds target response elements in response to all-trans or 9-cis retinoic acid, and that the high-affinity RXR ligand is 9-cis retinoic acid.
- The PTHR24083 PAINT cache assigns PTN000638895 to the conserved nuclear-hormone-receptor functions GO:0005634, GO:0000978, GO:0004879, GO:0006357, and GO:0030154, and assigns the RXR/RAR child node PTN002786703 to GO:0090575, GO:0007399, GO:0045944, and GO:0048384.
- UniProt places RXRA in the nucleus and cytoplasm, and notes that interaction with NR4A1 can translocate RXRA to mitochondria.
- RXRA is an NR2B retinoid X receptor and a heterodimeric partner for nuclear receptors such as RARs and PPARs; it is not an NR3 steroid hormone receptor, so GO:0003707 nuclear steroid receptor activity and its GO:0030518 pathway projection are the wrong nuclear-receptor branch for RXRA.

## Reactome compartment checks

Reactome ContentService `data/query` was checked for RXRA rows whose cached event summaries do not literally state the GO cellular-component compartment.

- R-HSA-376419, Formation of NR-MED1 Coactivator Complex: compartment nucleoplasm; participants include RXRA, RXRB, and RXRG.
- R-HSA-381262, Formation of PPARG:RXRA heterodimer (ARF6 complex): compartment nucleoplasm; participants include RXRA.
- R-HSA-382096, Formation of NR-NCOR Corepressor Complex: compartment nucleoplasm; participants include RXRA, RXRB, and RXRG.
- R-HSA-400143, Fatty acid ligands activate PPARA: compartment nucleoplasm; participants include RXRA.
- R-HSA-400183, PPARA:RXRA binds Corepressors of PPARA: compartment nucleoplasm; participants include RXRA.
- R-HSA-400204, PPARA binds RXRA: compartment nucleoplasm; participants include RXRA.
- R-HSA-4341048, SUMOylation of RXRA with SUMO1: compartment nucleoplasm; participants include RXRA.
- R-HSA-5334854, RAR:RXR binds SUMO-CRABP2:atRA: compartment nucleoplasm; participants include RXRA, RXRB, and RXRG.
- R-HSA-5340251, NR1H4:DCA,CDCA,LCHA binds RXRA and NCOA1,2: compartment nucleoplasm; participants include RXRA.
- R-HSA-5422942, RXRA:PPARD binds FABP5:atRA: compartment nucleoplasm; participants include RXRA.
- R-HSA-5634100, FABP5 dissociates from RXRA:PPARD:atRA: compartment nucleoplasm; participants include RXRA.
- R-HSA-5634103, SUMO-CRABP2 dissociates from atRA:RAR:RXR: compartment nucleoplasm; participants include RXRA, RXRB, and RXRG.
- R-HSA-9009817, Acitretin binds to RAR:RXR: compartment nucleoplasm; participants include RXRA, RXRB, and RXRG.
- R-HSA-9024326, Oxysterol binds to the ABCA1 gene:NR1H2,3:RXR:NCOR:GPS2:TBL1:HDAC3 complex: compartment nucleoplasm; participants include RXRA and RXRB.
- R-HSA-9024334, Co-repressor complex dissociates from the transcription unit of the ABCA1 gene: compartment nucleoplasm; participants include RXRA and RXRB.
- R-HSA-9024386, Oxysterol-induced binding of NR1H2,3:RXR to the ABCG1 gene: compartment nucleoplasm; participants include RXRA and RXRB.
- R-HSA-9028525, NR1H2 or NR1H3, NRIP1 bind the SREBF1 gene: compartment nucleoplasm; participants include RXRA and RXRB.
- R-HSA-9028526, NR1H2 or NR1H3, NRIP1 bind the SCD gene: compartment nucleoplasm; participants include RXRA and RXRB.
- R-HSA-9028533, NR1H2,3, NRIP1 bind the FASN gene: compartment nucleoplasm; participants include RXRA and RXRB.
- R-HSA-9029517, Oxysterol binds to the UGT1A3 gene:NR1H2,3:RXR:NCOR complex: compartment nucleoplasm; participants include RXRA and RXRB.
- R-HSA-9029521, NR1H2,3 binds the ABCG5 gene: compartment nucleoplasm; participants include RXRA and RXRB.
- R-HSA-9029551, NCOA1 binds the ABCA1gene:NR1H2,3:RXR:NR1H2,3 ligands complex: compartment nucleoplasm; participants include RXRA and RXRB.
- R-HSA-9029555, NR1H2,3 binds the ABCG8 gene: compartment nucleoplasm; participants include RXRA and RXRB.
- R-HSA-9029561, NCOA1 recruits EP300 to the ABCA1 promoter: compartment nucleoplasm; participants include RXRA and RXRB.
- R-HSA-9029566, Co-repressor complex dissociates from the transcription unit of the UGT1A3 gene: compartment nucleoplasm; participants include RXRA and RXRB.
- R-HSA-9029580, NCOA1 binds the UGT1A3 gene:NR1H2,3:RXR:NR1H2,3 ligand complex: compartment nucleoplasm; participants include RXRA and RXRB.
- R-HSA-9031518, NR1H2,3 binds the APOC1 gene: compartment nucleoplasm; participants include RXRA and RXRB.
- R-HSA-9031521, NR1H2,3 binds the APOC2 gene: compartment nucleoplasm; participants include RXRA and RXRB.
- R-HSA-9031522, NR1H2,3 binds the APOE gene: compartment nucleoplasm; participants include RXRA and RXRB.
- R-HSA-9035133, NR1H2,3 binds the CETP gene: compartment nucleoplasm; participants include RXRA and RXRB.
- R-HSA-9035143, NR1H2,3 binds the APOC4 gene: compartment nucleoplasm.
- R-HSA-9035167, NR1H2,3 binds the EEPD1 gene: compartment nucleoplasm.
- R-HSA-9035185, NR1H2,3 binds the NR1H3 gene: compartment nucleoplasm.
- R-HSA-9608039, NR1H2,3 binds the PLIN1 gene: compartment nucleoplasm.
- R-HSA-9617067, All-trans retinoic acid binds RARA:RXRA at the promoter of the CEBPE gene: compartment nucleoplasm.
- R-HSA-9618407, NR1H2,3 binds the ARL4C gene: compartment nucleoplasm.
- R-HSA-9623366, NR1H2,3 binds the MYLIP gene: compartment nucleoplasm.
- R-HSA-9624353, NR1H2,3 binds the PLTP gene: compartment nucleoplasm.
- R-HSA-9631296, NR1H2,3 binds the FABP6 gene: compartment nucleoplasm.
- R-HSA-9657786, NR1H2,3 binds the APOD gene: compartment nucleoplasm.
- R-HSA-9657836, NR1H2,3 binds the ANGPTL3 gene: compartment nucleoplasm.
- R-HSA-9732629, PPARG binds PPARG agonists: compartment nucleoplasm.
- R-HSA-9734475, PPARA binds fibrates: compartment nucleoplasm.
- R-HSA-9843115, Unliganded PPARG:RXRA heterodimer recruits corepressors to target gene loci: compartment nucleoplasm.
- R-HSA-9843117, Corepressors are released from liganded PPARG:RXRA heterodimer: compartment nucleoplasm.
- R-HSA-9843118, RXRA binds ligands: compartment nucleoplasm.
- R-HSA-9843120, Coactivators are recruited to liganded PPARG:RXRA heterodimer: compartment nucleoplasm.
- R-HSA-9860125, Binding of ATRA to TGFBR3 gene promoter: compartment nucleoplasm.
- R-HSA-9619756, NR1H2 binds ABCA1: the ContentService participant endpoint placed NR1H2:RXRA in cytosol and NR1H2:RXRA:ABCA1 at the plasma membrane.
