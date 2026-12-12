# DPEP3 curation notes

## 2026-12-07

Reviewed DPEP3 as the inactive PTHR10443:SF14 paralog. GOA has both current
NOT rows for `GO:0016805` dipeptidase activity and older positive transferred
rows. The human UniProt record and PMID:32325220 agree that human DPEP3 lacks
detectable in vitro hydrolysis of cystinyl-bis-glycine, leukotriene D4 and
imipenem; this is exactly the loss PAINT places as an IKR on the Eutherian
DPEP3 node `PANTHER:PTN000047776`.

The positive ISS and ARBA rows for peptidase or LTD4 catabolism were removed
as stale over-propagations across the inactive DPEP3 clade. The membrane and
plasma-membrane rows were kept: DPEP3 is still GPI-anchored and UniProt
transfers mouse germ-cell surface localization by similarity.

The two acrosomal-vesicle rows remain `UNDECIDED`. The local human UniProt
record names cell-surface and cytoplasmic-droplet localization by similarity to
mouse Dpep3/TEX101, but it does not itself state that human DPEP3 is in the
acrosomal vesicle. Accepting or pruning those rows needs direct inspection of
the mouse source evidence.
