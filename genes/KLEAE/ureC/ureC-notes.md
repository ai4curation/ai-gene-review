# ureC (P18314) notes -- Klebsiella aerogenes urease alpha (catalytic) subunit

Deep research: `just deep-research KLEAE ureC --provider perplexity` was attempted once (2026-10-23) and failed ("Provider 'perplexity' not available. Available: falcon, openscientist"). No deep-research file was generated for any KLEAE ure gene; this review relies on cached primary literature and the reviewed UniProt entry.

- Dinuclear Ni active site with bridging carbamylated lysine, aspartyl and four histidyl ligands [source: PMID:10555581 "Urease possesses a dinuclear Ni active site with the protein providing a bridging carbamylated lysine residue as well as an aspartyl and four histidyl ligands."].
- Carbamylated lysine explains CO2 requirement for activation [source: PMID:7754395 "A carbamylated lysine provides an oxygen ligand to each nickel"].
- Catalytic rate enhancement and active-site residues [source: PMID:10913264 "uses a dinuclear nickel active site to catalyze urea hydrolysis at >10(14)-fold the spontaneous rate"].
- Apoenzyme is preorganized [source: PMID:8718850 "the structure of the apoenzyme is nearly identical to that of the holoenzyme"].
- Decisions: urease activity, nickel binding, urea catabolism, cytoplasm ACCEPT; hydrolase parents MODIFY -> GO:0009039; 3x GO:0005515 REMOVE; NEW urease complex.
- 2026-12-13: residue check against P18314 sequence version 1. His134, His136, Lys217, His246, His272 and Asp360 are the dinickel ligands. His246 and His272 ligate structure Ni-1; His134, His136 and Asp360 ligate structure Ni-2. UniProt ligand_label is the reverse. His219, Asp221, His320 and Arg336 are retained. Claims are on the urease-activity row and cite PTHR43440.
