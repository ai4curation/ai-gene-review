# Human NPC1 notes

Deep research providers were unavailable in this environment: `just deep-research-falcon human NPC1 --fallback perplexity-lite` reported unset EDISON, PERPLEXITY and OPENAI keys. These notes are from cached papers, the UniProt record, Reactome, and the PANTHER phylo extract.

## Core activity

NPC1 is a 13-transmembrane late-endosome and lysosome membrane protein. With soluble NPC2 it moves LDL-derived cholesterol out of those organelles. [source: PMID:9211849 "Transfection of NP-C fibroblasts with wild-type NPC1 cDNA resulted in correction of their excessive lysosomal storage of LDL cholesterol, thereby defining the critical role of NPC1 in regulation of intracellular cholesterol trafficking."] [source: PMID:9927649 "Wild-type NPC1 protein corrected the NPC cholesterol-trafficking defect in the CT60 cells."] [source: PMID:27238017 "NPC1 contains 13 transmembrane segments (TMs) and three distinct lumenal domains A (also designated NTD), C, and I."]

The N-terminal domain binds cholesterol with the 3-beta-hydroxyl buried. [source: PMID:19563754 "NPC1(NTD) binds cholesterol in an orientation opposite to NPC2: 3beta-hydroxyl buried and isooctyl side chain exposed."] [source: PMID:18772377 "Previously, we showed that the soluble luminal N-terminal domain (NTD) of NPC1 (amino acids 25-264) binds cholesterol."] NPC2 hands cholesterol to that domain without an aqueous-phase shuttle. [source: PMID:20674861 "We refer to this transfer as a hydrophobic handoff and hypothesize that this handoff is essential for cholesterol export from lysosomes."] [source: PMID:27551080 "NPC2 binds to NPC1's second (middle), lumenally oriented domain (MLD) and transfers cholesterol to NPC1's N-terminal domain (NTD)."]

NPC1 also tethers late-endosome and lysosome contacts with the ER and works with GRAMD1B for lysosome-to-ER cholesterol egress. [source: PMID:31537798 "We report a role for Niemann-Pick type C protein 1 (NPC1) in tethering ER-endocytic organelle MCS where it interacts with the ER-localised sterol transport protein Gramd1b to regulate cholesterol egress."] [source: PMID:18772377 "NPC2 may be essential to deliver or remove cholesterol from NPC1, an interaction that links both proteins to the cholesterol egress process from lysosomes."]

GO:0120020 cholesterol transfer activity is defined as aqueous-phase carriage in a hydrophobic pocket. That definition matches the soluble carrier NPC2. The NPC1 handoff is protein-to-protein at the lumenal face of the membrane. A production GO-CAM still types NPC1 to GO:0120020; the review treats cholesterol binding as the molecular function that the structures support.

## Location

Wild-type NPC1 tracks with Rab7-positive late endosomes. [source: PMID:12554680 "wild-type and NPC1-P237S colocalized with Rab7-positive late endosomes whereas NPC1-C113R localized to the ER, Rab7-negative endosomes and the cell surface."] Endogenous NPC1 overlaps Lamp1, Lamp2 and Rab7. Lamp1 and Lamp2 do not separate late endosome from lysosome, so those markers support the lysosome root and the late-endosome stage together with the Rab7 line. [source: PMID:27378690 "NPC1 localized to perinuclear vesicular compartments positive for Lamp1, Lamp2 and Rab7 (Figs 3B–D, Supplementary Material, Fig. S4 and S5), but consistent with the published literature, was also present in other areas of the cell."] [source: PMID:27378690 "NPC1, the protein encoded by NPC1, is a transmembrane glycoprotein that localizes to late endosomes and lysosomes."] A biosynthetic ER pool is described for targeting and for ER-based degradation of mutants. [source: PMID:27378690 "In addition to late endosomes and lysosomes, a significant proportion of NPC1 resides within the endoplasmic reticulum (ER) where wild type NPC1 is prepared for lysosomal targeting and mutant forms are selected for ER-based degradation (20)."] Topology places the large domains in the lumen. [source: PMID:10821832 "Our data indicate that this glycoprotein contains 13 transmembrane domains, 3 large and 4 small luminal loops, 6 small cytoplasmic loops, and a cytoplasmic tail."]

The C113R mutant, not wild-type NPC1, is the form reported at the cell surface. Plasma-membrane rows are treated as over-annotations of the resident late-endosome and lysosome protein.

## Non-core roles

NPC1 is the endosomal receptor for primed Ebola glycoprotein. That role is independent of cholesterol export and is kept as non-core. [source: PMID:21866103 "membrane fusion mediated by filovirus glycoproteins and viral escape from the vesicular compartment require the NPC1 protein, independent of its known function in cholesterol transport."] [source: PMID:21866101 "NPC1 is essential for infection, that it binds to the virus glycoprotein (GP), and that antiviral compounds interfere with GP binding to NPC1."] [source: PMID:26771495 "we have determined the crystal structure of the primed GP (GPcl) of Ebola virus bound to domain C of NPC1 (NPC1-C) at a resolution of 2.3 Å."]

NPC1 binds SLC38A9 and limits cholesterol-driven mTORC1 signaling. [source: PMID:28336668 "Niemann-Pick C1 (NPC1) protein, which regulates cholesterol export from the lysosome, binds to SLC38A9 and inhibits mTORC1 signaling through its sterol transport function."]

## IBA rows

`just phylo human NPC1` places the five IBA rows. `just paint-losses human NPC1` found no IRD or IKR on the lineage. Intestinal cholesterol absorption is seeded by NPC1L1 (Q9UHC9), mouse NPC1L1 and fly Npc1b at Bilateria node PTN000083973. Human NPC1 is the intracellular transporter; intestinal uptake is the NPC1L1 paralog. The phylo summary records that two seeds share NPC1's branch below the node; the review still removes the row because those seeds are the absorptive paralogs, not NPC1.

Cholesterol binding IBA is seeded only by NPC1L1, and NPC1 is outside that seed clade. The row is kept because human NPC1 itself binds cholesterol. Plasma-membrane IBA includes NPC1 as a seed; the review still marks the location over-annotated against the localization papers above.

## Terms set aside

The signaling-receptor TAS rows cite a cloning paper and a mutation survey. Those abstracts describe cholesterol trafficking and Patched sequence similarity. Both papers are abstract-only in the cache, and a TAS needs only an author statement, so the rows are left undecided. [source: PMID:9211849 "The 1278-amino acid NPC1 protein has sequence similarity to the morphogen receptor PATCHED and the putative sterol-sensing regions of SREBP cleavage-activating protein (SCAP) and 3-hydroxy-3-methyl-glutaryl coenzyme A (HMG-CoA) reductase."] [source: PMID:10521290 "Niemann-Pick type II disease is an autosomal recessive disorder characterized by a defect in intracellular trafficking of sterols."]

Bare protein-binding IPI rows record real partners (NPC2, TMEM97, caveolin-1, Ebola GP, SLC38A9) and are removed as uninformative. Glycoprotein biosynthesis, autophagy, bile-acid metabolism, cadmium response and epithelial apoptosis are necessity or downstream phenotypes, or unsupported electronic transfers.
