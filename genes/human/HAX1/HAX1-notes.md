# HAX1 review notes

## Evidence synthesis

Deep-research provider output was not available for this family in the local checkout. I therefore built the HAX1 review from the seeded UniProt/GOA records, cached PAINT tree evidence for PTHR14938 and the cached primary papers cited by the existing GOA rows.

PMID:9058808 is abstract-only here but is directly useful at root-organelle granularity: it reports HAX-1 mainly in mitochondria with additional endoplasmic-reticulum and nuclear-envelope pools and confirms HS1/HAX-1 association by coimmunoprecipitation. It does not verify UniProt's mitochondrial matrix refinement.

PMID:18971376 is abstract-only here and supports a SERCA2/PLN-dependent ER recruitment event in transfected HEK293 cells: HAX-1 concentrated at mitochondria until PLN coexpression drove it to ER membranes with PLN and SERCA2. That is enough to keep endoplasmic reticulum as a non-core location, but not enough to assert endogenous human sarcoplasmic reticulum or mitochondrial matrix.

PMID:17008324 is abstract-only here and identifies Hax-1 as a PHB2 mitochondrial-complex partner involved in PHB2-knockdown apoptosis; its abstract does not expose the submitochondrial evidence behind the two PHB2 mitochondrial outer membrane/intermembrane-space rows or the NOT mitochondrion organization row, so those rows stay undecided.

PMID:26915802 has cached full text and maps a calcium-dependent UCP3/Hax-1 complex to the inner-membrane/intermembrane-space side of mitochondria, with HAX1 residues 211-280 sufficient for the UCP3 IML2-domain interaction.

PMID:23001182 has cached full text and supports the G-CSF/HCLS1/LEF1 core branch: HAX1 knockdown prevents phospho-HCLS1/LEF1 interaction, diminishes G-CSF-induced PI3K/Akt phosphorylation and blocks the rapid F-actin rearrangement in CD34+ cells.

PMID:26997484 has cached full text and supports the Kv3.3 cortical-actin branch: Kv3.3 recruits Arp2/3 to the plasma membrane via Hax-1, forming a cortical actin network that regulates channel inactivation. This justifies plasma membrane/cell cortex and regulation of actin filament polymerization, but not rodent-propagated apical plasma membrane, clathrin-coated vesicle or lamellipodium locations.

## PTHR14938

All eight PAINT IBD rows in PTHR14938 sit at PTN001029248, the Bilateria root. The mitochondrion term has human, mouse and rat seeds whose MRCA is Euarchontoglires, ten steps below the PAINT node. Actin cytoskeleton, apical plasma membrane, sarcoplasmic reticulum and clathrin-coated vesicle are seeded only from mouse or rat leaves far below the root. Signaling adaptor activity, regulation of actin filament polymerization and granulocyte colony-stimulating factor signaling pathway are single-seed human HAX1 assertions. The family review therefore records those root placements as TOO_DEEP but leaves the gene-level human direct rows accepted where the primary papers support them.
