# Human NAA80

## Reaction and physiological substrate

The original Fus-2 study used N-terminal substrates and fluorescent localization. It supports protein N-terminal acetylation and a cytoplasmic pool. Later kinetic work supports formation of a ternary complex during catalysis. Its original ping-pong interpretation has therefore been superseded. [Original assay](https://pubmed.ncbi.nlm.nih.gov/10644992/) · [Kinetic study](https://pubmed.ncbi.nlm.nih.gov/29581307/)

Purified human NAA80 acetylated acidic peptides. The 2018 studies used independent experiments to identify the cellular substrates. Cytoplasmic beta- and gamma-actins were acetylated in control cells and lost this modification in NAA80 knockouts. Reintroducing NAA80 or adding purified enzyme to extracts restored the modification. The exposed amino groups are Asp2 on mature beta-actin and Glu2 on mature gamma-actin. A skeletal muscle actin was also tested after expression in knockout cells. A peptide beginning in methionine can be active in vitro without being a physiological NAA80 substrate. [Human knockout and enzyme assays](https://pubmed.ncbi.nlm.nih.gov/29581253/) · [Independent human loss and rescue](https://pubmed.ncbi.nlm.nih.gov/30028079/)

The live GO molecular function hierarchy includes a glutamate-specific child of GO:0004596, GO:1990190. The child by itself omits the aspartate reaction. Both substrate-specific processes already have original gene annotations. No human, budding yeast or Arabidopsis exact-match GO:1990190 annotations were returned by QuickGO in this check. The human Glu2 loss-and-rescue and enzyme measurements support the glutamate reaction. The existing GO:0018002 process rows already record it, while the accepted transferase activity covers both Glu2 and Asp2. A second molecular-function row would duplicate a child of that accepted activity.

## Where the reaction occurs

Tagged human NAA80 was diffusely cytosolic in HeLa and HAP1 cells. Fractionation and microscopy distinguish it from a filament-associated actin regulator. Structures identify monomeric actin bound to profilin as a substrate. Profilin-2 binds NAA80 and promotes actin acetylation. Purified acetylated actin had altered elongation and depolymerization kinetics; nucleation driven by Arp2/3 was largely unaffected. The enzyme therefore influences filament behavior through modification of soluble actin before assembly. [Cellular localization and filament kinetics](https://pubmed.ncbi.nlm.nih.gov/29581253/) · [Actin–profilin structures](https://pubmed.ncbi.nlm.nih.gov/32284999/) · [Profilin-2 experiment](https://pubmed.ncbi.nlm.nih.gov/32978259/)

## Phylogeny and evidence depth

The human and fly experimental seeds meet at PTN000338758 (Bilateria) below a horizontal-transfer branch. The 2018 structural paper crystallized the fly ortholog and assayed purified human enzyme. The functional rescue with fly NAA80 was measured in human cells. Substrate assignment elsewhere in SF4 requires independent evidence. [Human and fly experiments](https://pubmed.ncbi.nlm.nih.gov/29581307/)

The 2018 human cell and structural studies and the later actin–profilin studies were checked in full text. The original Fus-2 and NAT6 loss-and-rescue quotes come from the cached abstracts. The Perplexity provider was unavailable, so the primary-literature assessment was completed manually.

The GO:0008080 rows warrant different actions under the row-specific refinement rule. The Fus-2 experiment identifies a protein N terminus (MODIFY). The IPR039840 mapping identifies a family that includes different acceptor types, so the broad N-acetyltransferase term is TOO_GENERAL once the human protein reaction is retained. This difference accounts for the scoped validator warning and the DRAFT status.
