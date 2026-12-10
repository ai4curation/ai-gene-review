# PKG notes

## Scope

`PKG` (`A0A509AKL0`, `PBANKA_1008200`) is the next untouched PLABA candidate
from `projects/EUKARYOTIC_PATHOGENS/candidate_genes.tsv`: reviewed
Swiss-Prot entry, direct P. berghei experimental GO rows, PANTHER family
membership and no IBA export.

`just fetch-gene PLABA PKG` seeded 12 GOA rows and cached two direct GOA
papers, PMID:19779564 and PMID:27425827, with full text. UniProt also cites
PMID:19940133, PMID:24594931 and PMID:30315162. PMID:19940133 was fetched as
abstract-only because PMC returned HTTP 429; PMID:24594931 and PMID:30315162
also hit NCBI 429 and are not referenced directly in the review.

## Annotation decisions

- `GO:0004692 cGMP-dependent protein kinase activity` is the central accepted
  MF. UniProt transfers the EC:2.7.11.12 seryl/threonyl reactions and cGMP
  activation from the P. falciparum 3D7 ortholog, while PMID:19779564 and
  PMID:27425827 show inhibitor- and gatekeeper-allele-sensitive PKG functions
  in P. berghei ookinetes and sporozoites.
- The InterPro kinase parents are sound. `GO:0004672` was refined to the
  existing `GO:0004674` serine/threonine kinase row; `GO:0005524` ATP binding
  was accepted as the cosubstrate-binding activity of the catalytic domain; the
  Q8I719-supported `GO:0106310 protein serine kinase activity` was kept outside
  core as one residue-specific arm of the broader Ser/Thr PKG reaction.
- TreeGrafter projects `GO:0004691 cAMP-dependent protein kinase activity` and
  `GO:0005952 cAMP-dependent protein kinase complex` from PTHR24353 to PKG.
  The current GOA rows name graft point `PANTHER:PTN001219509`; the local PAINT
  TSV shows both bad claims on the deeper `PTN000682575` IBD. These were
  removed and recorded as probable GO_CENTRAL/PAINT check requests because
  P. berghei PKG is a cGMP-dependent kinase and the P. falciparum ortholog is
  monomeric.
- The three cytoplasm rows were kept as non-core. PMID:19779564 reports diffuse
  cytosolic endogenous PKG-GFP in erythrocytic stages, gametocytes and
  ookinetes, and PMID:27425827 reports cytoplasmic PKG-HA in sporozoites and
  liver stages, but neither resolves the signal to cytosol or another child of
  eukaryotic cytoplasm.
- The two `GO:0005789 endoplasmic reticulum membrane` rows were kept as
  non-core transfers from the 3D7 ortholog. The direct P. berghei studies cited
  here did not test ER markers.

## Candidate PAINT request

The PTHR24353 node `PTN000682575` carries cAMP-dependent protein kinase
activity and cAMP-dependent protein kinase complex at a level that reaches the
apicomplexan cGMP-dependent kinases in SF37. The request for GO/PANTHER is to
inspect whether those two IBDs should be blocked before the Plasmodium,
Toxoplasma and Eimeria PKG branch.
