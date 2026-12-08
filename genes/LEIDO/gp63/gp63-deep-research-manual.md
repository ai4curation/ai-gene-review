# gp63 manual deep research

Automated deep research was unavailable in this checkout, so this file records
a manual synthesis from UniProt P23223, the seven seeded GOA rows, the
PTHR10942 family review, the earlier L. major gp63 review, and the gp63 primary
literature cached for the L. donovani review.

## Identity and family

P23223 is the reviewed L. donovani Swiss-Prot entry `GP63_LEIDO`, annotated as
leishmanolysin, cell surface protease, major surface glycoprotein, major
surface protease and promastigote surface endopeptidase. Webb, Button and
McMaster sequenced an L. donovani GP63 gene and showed that the predicted
protein is highly conserved among L. donovani, L. major and L. chagasi. The
same abstract reports that L. donovani GP63 is a multigene family with at least
seven tandemly repeated genes and at least three dispersed genes, and that
several forms are expressed together in promastigotes.

The protein matches InterPro `IPR001577` and PANTHER `PTHR10942:SF0`.
The family review of PTHR10942 treats the M8 zinc-metalloprotease signature as
the family-defining molecular function and records L. major P08148 gp63 as a
representative of the broad LMLN/leishmanolysin-like branch.

## Localization

P23223 has a predicted N-terminal signal peptide, an 88..565 mature chain and
a GPI-anchor amidated asparagine at residue 565 inferred from the experimentally
characterized L. major ortholog. The UniProt cell-membrane, GPI-anchor
annotation is therefore consistent with a GP63-family protein presented on the
external side of the promastigote plasma membrane. The PANTHER cytoplasm
transfer is not appropriate for L. donovani gp63: the PTHR10942 family review
warns that broad SF0 mixes cytoplasmic/lipid-droplet metazoan LMLN with
GPI-anchored Leishmania gp63 surface proteases.

Jaffe and Dwyer also detected metalloprotease activity released from spent
L. donovani promastigote culture medium, and L. donovani released protease
reacted with anti-gp63 antibodies. That supports a released pool of
GP63-family protease in addition to the anchored surface form.

## Catalytic activity and host contact

P23223 is an M8 leishmanolysin with the conserved zinc-metalloprotease active
site and predicted catalytic zinc-binding residues. The L. major ortholog is
the structurally and mutationally tested type member: its crystal structure
shows a metzincin zinc proteinase fold, and mutagenesis showed that the HEXXH
Glu-265 is indispensable for gp63 catalytic activity.

The most direct L. donovani protease assay among the cached abstracts is the
CD4 paper: purified and parasite-anchored gp63 from L. major and L. donovani
cleaved CD4 on human T cells. Chakrabarty et al. also support a host-cell entry
role for gp63 in L. donovani: virulent promastigotes had more gp63 and LPG than
the avirulent UR6 strain, exogenous gp63 blocked entry of the GE-I virulent
strain, and introducing a cloned gp63 gene into UR6 increased macrophage entry.

The richer complement, antimicrobial-peptide, extracellular-matrix, SHP/PTP,
mTOR and synaptotagmin literature curated for L. major P08148 was not copied to
P23223. Much of it is real GP63 biology, but the current L. donovani GOA seed
contains only broad electronic rows and P23223 is one member of a multigene
family, so the L. donovani review should stay at the direct M8 protease,
parasite surface and symbiont-host adhesion level.

## PAINT/GO-Central coverage

The cached PTHR10942 PAINT snapshot has root IBDs for `GO:0005737` cytoplasm
and `GO:0008233` peptidase activity. The L. donovani GOA snapshot has
TreeGrafter rows for those terms but no GO-Central IBA rows. Neither root row
is an ideal candidate for direct export to L. donovani: the cytoplasm assertion
fits cytoplasmic M8 family members rather than GPI-anchored Leishmania gp63,
and peptidase activity is true but broader than the supported
metalloendopeptidase activity term.

## Curation decisions

- `GO:0004222 metalloendopeptidase activity`: accept as the core molecular
  function.
- `GO:0006508 proteolysis`: accept as the direct process executed by the M8
  endopeptidase.
- `GO:0005886 plasma membrane`: modify to `GO:0009897 external side of plasma
  membrane`, using the GPI-anchored cell-membrane UniProt annotation.
- `GO:0016020 membrane`: mark too general relative to the external
  plasma-membrane location.
- `GO:0008233 peptidase activity`: modify to `GO:0004222`; the
  TreeGrafter-supported PANTHER root IBD uses the broad peptidase parent, and
  the specific M8 metalloendopeptidase child is already supported by the
  InterPro row.
- `GO:0007155 cell adhesion`: modify to `GO:0044650 adhesion of symbiont to
  host cell`.
- `GO:0005737 cytoplasm`: mark as over-annotated; the GOA row uses descendant
  TreeGrafter node `PTN000101646`, while the underlying PTHR10942 cytoplasm
  IBD sits at the unresolved `PTN000101538` family root that mixes
  cytoplasmic M8 peptidases and Leishmania surface proteases.
