# WDR45B manual review notes

- WDR45B encodes WIPI3, one of the four human WIPI/PROPPIN beta-propellers in
  PTHR11227. The PTHR11227 family review supports the root lipid-binding and
  adaptor/PAS-transfer terms but not the pan-family selective-autophagy process
  IBAs.
- PMID:28561066 is the main WDR45B paper for these GOA rows. It shows that WIPI3
  binds PtdIns3P, localizes to starvation-induced nascent autophagosomes, and
  contributes to autophagosome formation downstream of WIPI2. It also identifies
  WIPI3 as a scaffold for the AMPK-activated TSC complex at lysosomes in the mTOR
  branch of the starvation response, with RB1CC1/FIP200 as the other relevant
  autophagy partner.
- The GO_REF:0000052 cytosol row was left UNDECIDED because the Human Protein Atlas
  image source is not cached locally and the primary WIPI3 paper did not independently
  state cytosolic WDR45B localization.
- The SARS-CoV-2 spike IPI row from PMID:34504087 and the remaining bare WDR45B
  protein-binding rows are removed under the GO:0005515 policy; the TSC1-TSC2
  interaction is retained under the specific GO:0062078 term.
- PMID:32483132 directly resolved the WIPI3 beta-propeller bound to the ATG2A
  WIR peptide, so WDR45B gets a GO:0062079 ATG2-ATG18 complex assertion and
  carries that complex on its PI3P/phagophore core.
