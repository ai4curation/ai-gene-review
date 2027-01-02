# STX12 notes

## Local evidence reviewed

- `just fetch-gene human STX12` created the review stub, UniProt record, GOA table, cached publications, and PANTHER family data. GOA seeded 46 annotations, dominated by SNARE/endosomal membrane trafficking terms, autophagosome assembly/phagophore localization rows, BLOC-1/SNARE-complex rows, ABCA1/cholesterol/phagocytosis context, and generic protein-binding rows.
- `just deep-research-falcon human STX12` timed out after 600 seconds and did not produce a usable report. The review below is based on local UniProt, GOA, cached publication, PANTHER, Reactome, and PN-context evidence.
- UniProt identifies STX12/syntaxin-12 as a syntaxin-family SNARE. Its function comment says it is a "SNARE promoting fusion of transport vesicles with target membranes" and, with STX6, promotes vesicle movement from endosomes to the cell membrane [source: file:human/STX12/STX12-uniprot.txt "Together with SNARE STX6, promotes movement of vesicles from endosomes to the cell membrane"]. This supports core endosomal/recycling vesicle docking/fusion rather than generic binding.
- UniProt places STX12 on endosome, Golgi, early endosome, and recycling endosome membranes [source: file:human/STX12/STX12-uniprot.txt "Endosome membrane"] [source: file:human/STX12/STX12-uniprot.txt "Recycling endosome membrane"]. These are the most informative core locations; `membrane`, `endomembrane system`, and `cytoplasmic vesicle` are true but less specific.
- Direct autophagy evidence comes from the syntaxin 13/STX13 paper. Knockdown of STX13 or VTI1A in mammalian cells caused LC3-positive puncta accumulation and blocked autophagic flux [source: PMID:24095276 "Knockdown of syntaxin 13 (STX13) or its binding partner Vti1a... blocks autophagic flux"]. STX13 was present on LC3-positive phagophores, and the authors conclude that it participates in phagophore maturation into closed autophagosomes [source: PMID:24095276 "participates in the maturation of phagophores into closed autophagosomes"].
- BLOC-1 interaction evidence supports a non-core trafficking/regulatory context. The BLOC-1 brain paper reports selective biochemical interaction between BLOC-1 and SNARE proteins including syntaxin 13 [source: PMID:19546860 "interaction between brain BLOC-1 and a few members of the SNARE... including SNAP-25 and syntaxin 13"]. It also frames BLOC-1 as involved in intracellular membrane trafficking and organelle biogenesis [source: PMID:19546860 "BLOC-1... involved in intracellular membrane trafficking and organelle biogenesis"].
- ABCA1/cholesterol rows are direct but context-specific. In macrophage/foam-cell experiments, syntaxin 13 associated with ABCA1, and STX13 siRNA reduced ABCA1 protein and apoA-I-dependent phospholipid efflux [source: PMID:15469992 "Silencing of syntaxin 13 by small interfering RNA (siRNA) led to reduced ABCA1 protein levels"]. This supports a non-core ABCA1/cholesterol-efflux context, not a general cholesterol-efflux or protein-stabilization core function for STX12.
- Protein-binding rows mostly capture direct or high-throughput interactors: ABCA1, VTI1A, BLOC-1 subunits, SNAP29/SNAP47, syntaxins, and broad binary-interactome partners. These interactions are useful context, but `GO:0005515 protein binding` is too generic for the review. More informative functions are SNAP receptor activity/SNARE-mediated vesicle docking and membrane fusion.
- The PN projection to `GO:0000815 ESCRT III complex` should not be added for STX12. STX12 is a syntaxin/SNARE that genetically and functionally intersects with ESCRT-III-related autophagosome maturation, but it is not an ESCRT-III complex subunit.

## Curation synthesis

The core role of STX12 is syntaxin-family SNARE activity in endosomal/recycling membrane trafficking: vesicle docking, membrane fusion, and endocytic recycling from endosomes toward target membranes. Core locations are early/recycling endosome membrane, endosome membrane, and Golgi membrane.

The autophagy annotation is directly supported and biologically important in the PN context. It should be retained as a supported non-primary output of the STX12 SNARE trafficking role, focused on phagophore/autophagosome maturation rather than ESCRT-III complex membership.

BLOC-1, ABCA1/cholesterol efflux, phagocytic vesicle/membrane raft, and neuronal postsynaptic/synaptic vesicle annotations are best treated as context-specific or non-core. Generic `protein binding` rows should be marked over-annotated even when the interaction itself is real.

## Description cleanup note

The YAML `description` field was revised to keep it as a standalone biological summary. Project-specific curation framing moved here instead.

- Moved out of the YAML description: the prior wording described the LC3-positive phagophore/autophagosome role as PN-relevant and noted that STX12 should not be annotated as an ESCRT-III complex component.
