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
were later fetched with full text after the transient NCBI 429 cleared.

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
  TSV does not contain that graft point but does show both bad claims on the
  deeper Eukaryota-level `PTN000682575` IBD. `PTHR24353:SF37` itself is mixed:
  the PANTHER entries table puts PLABA, PLAVS, PLAF7, Toxoplasma and Eimeria
  PKGs beside true PKA/PRKX members, including mouse PRKX. These GOA rows were
  removed and recorded as probable GO_CENTRAL/PAINT check requests because
  P. berghei PKG is a cGMP-dependent kinase and the P. falciparum ortholog is
  monomeric; the requests now ask whether the error is a missing IRD at the
  apicomplexan PKG clade inside SF37 or a TreeGrafter graft to the wrong
  PKA/PRKX leaf.
- The direct cytoplasm rows from PMID:19779564 and PMID:27425827 were modified
  to `GO:0005829 cytosol` because diffuse endogenous PKG-GFP or PKG-HA staining
  resolves eukaryotic cytoplasm to cytosol; the propagated UniProt SubCell
  cytoplasm row was marked `TOO_GENERAL` because the review now asserts cytosol
  and the transferred ER-membrane rows.
- The two `GO:0005789 endoplasmic reticulum membrane` rows were kept as
  non-core transfers from the 3D7 ortholog. The direct P. berghei studies cited
  here did not test ER markers, and no named integral ER tether is known, so the
  rows stay at the ER-membrane term rather than the cytoplasmic side child.
- New `GO:2000147 positive regulation of cell motility` and `GO:0045921
  positive regulation of exocytosis` rows were added because PKG regulates
  ookinete and sporozoite gliding through the cGMP-to-calcium signaling module
  and regulates TRAP exposure from sporozoite micronemes. A `GO:0051281 positive
  regulation of release of sequestered calcium ion into cytosol` row was added to
  capture the phosphoinositide-linked calcium-release arm. The motility term
  follows the same process-level shape already used by the P. berghei CDPK1 and
  CDPK3 reviews.
- UniProt also curates the xanthurenic-acid-induced gametocyte activation and
  exflagellation phenotypes at `ECO:0000269`. Calcium mobilization in activated
  gametocytes is captured by the new `GO:0051281` row, but no separate
  activation or exflagellation row was added because the local GO snapshot only
  has broad gamete-generation terms that do not capture activation of the malaria
  gametocyte.

## Candidate PAINT request

The PTHR24353 node `PTN000682575` carries cAMP-dependent protein kinase activity
and cAMP-dependent protein kinase complex at a level that reaches the
apicomplexan cGMP-dependent kinases in SF37 if the TreeGrafter graft point
`PTN001219509` is in that path; `PTN001219509` is not present in the local PAINT
TSV. Because SF37 also contains bona fide PKA/PRKX proteins, the request for
GO/PANTHER is to inspect whether those two IBDs should be blocked at the
apicomplexan cGMP-dependent PKG branch inside SF37 or whether TreeGrafter has
grafted PLABA PKG to the wrong PKA/PRKX leaf.
