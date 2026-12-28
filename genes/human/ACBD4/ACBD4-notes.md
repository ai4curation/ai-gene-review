# ACBD4 review notes

## 2026-12-07 - PTHR23310 family review

ACBD4 (HGNC:23337; UniProt Q8NC06) was reviewed as the seed for the PTHR23310
ACB-family pass. Native initialization supplied four GOA rows and three isoforms.
All GOA WITH/FROM values and alternative products are preserved. The family has
one existing reviewed human member, ACBD5; ACBD4, ACBD7 and DBI were reviewed in
this PR.

Deep research through the configured providers was unavailable, so the review
uses a manual primary-source pass over the cached literature, the frozen UniProt
flat file, the GOA file, the PANTHER/PAINT slice and the generated PTHR23310
phylogenetic extracts. The GOA file was checked after fetch and contains four
non-header rows.

### ACBD4 activity and paralog differences

The native UniProt record curates medium- and long-chain acyl-CoA ester binding.
The 2023 ACBD4/ACBD5 study provides direct purified-protein competition binding
evidence: C16-CoA competes bound radiolabeled C18:1-CoA from ACBD4 similarly to
unlabeled C18:1-CoA, whereas ACBD5, but not ACBD4, shows a stronger C24
preference. The review therefore accepts both native GO:0000062 rows, but it
does not claim ACBD4 has the same very-long-chain preference as ACBD5.

Cellular ACBD4 evidence is centered at the peroxisomal membrane. The cached
full text states that ACBD4 and ACBD5 are C-terminally tail-anchored peroxisomal
membrane proteins with cytosol-facing ACB domains, but this is an author
statement from prior localization work rather than a localization experiment
repeated in the 2023 paper. ACBD4 binds VAPB through an FFAT motif, recombinant
ACBD4 and VAPB bind directly in vitro, and ACBD4 plus VAPB overexpression
increases peroxisome-ER contacts by EM. The same paper is careful about the
asymmetry between ACBD4 and ACBD5: loss of ACBD4 does not reduce basal
peroxisome-ER contacts in HEK293 cells, while ACBD5 loss does. ACBD4 is
therefore given a NEW peroxisome-ER tether MF as a supported capacity, but its
core function describes it as a less dominant or conditional tether relative to
ACBD5.

The fatty-acid-metabolism BP row is retained because ACBD4 loss or overexpression
alters very-long-chain fatty-acid beta-oxidation at the peroxisome-ER interface.
The action is not read as a beta-oxidation catalytic activity or as an ACBD5-like
substrate-recruitment role: loss of ACBD4 increased beta-oxidation and did not
produce VLCFA accumulation.

### PAINT

PTHR23310 has two root IBDs, GO:0000062 fatty-acyl-CoA binding and GO:0006631
fatty acid metabolic process. ACBD4 is far below the root and outside the short
ACBP seed clade, but its own ACB-domain and lipid data support both broad
inferences. The GO:0005737 cytoplasm assertion at PTN008597126 covers the
ACBD4/ACBD5 branch and is directionally sound, but cytoplasm is less informative
than the peroxisomal membrane for ACBD4, just as it was for ACBD5. No IRD/IKR
losses were reported on the ACBD4 lineage by `gene_paint_losses`.
