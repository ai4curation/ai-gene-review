# eIK2 notes

## Evidence summary

`eIK2` (`A0A509AH51`, `PBANKA_0205800`) is a reviewed 2724 aa *Plasmodium
berghei* eukaryotic translation initiation factor 2-alpha kinase. UniProt predicts
eight N-terminal transmembrane helices and a C-terminal protein kinase domain, with
the last predicted loop and the kinase domain on the cytoplasmic side. No
sporozoite-localization paper in the cached evidence identifies the specific parasite
membrane that carries eIK2.

PMID:20584882 is full text in the cache and is the direct P. berghei evidence for
all experimental rows. Zhang et al. disrupted `PbeIK2`, verified loss of the locus
in two replacement clones, and found normal blood-stage and mosquito development but
nearly abolished salivary gland sporozoite infectivity in mice. In wild-type
sporozoites, phosphorylated eIF2alpha was enriched in salivary gland parasites; in
`PbeIK2(-)` salivary gland sporozoites, the phospho-eIF2alpha signal was lost,
35S-Met/Cys incorporation rose, stress-granule-associated PABP and phospho-eIF2alpha
puncta were absent, bulk poly(A) RNA was depleted, and liver-stage proteins were
prematurely elevated.

The existing `GO:0018105` peptidyl-serine phosphorylation row is retained because the
phospho-eIF2alpha antibody recognizes a conserved phosphoserine-containing peptide
and the row is used only for the direct phosphorylation process. The `GO:0010998`
and `GO:0017148` rows capture the translational consequence of that phosphorylation.

## PANTHER and PAINT

The 2026_05 Swiss-Prot record has a curated similarity note placing eIK2 in the
GCN2 subfamily of the serine/threonine kinase family, but its PANTHER
cross-reference maps `A0A509AH51` to `PTHR43671:SF13`, a NEK2-like subfamily, and
the seeded `GO:0004674` row cites `PANTHER:PTN008683914`. The current PANTHER
placement therefore captures the generic serine/threonine kinase domain but not the
specialized Plasmodium eIF2alpha kinase role in salivary gland sporozoite latency.

`just paint-losses PLABA eIK2` reports:

> PTHR43671: A0A509AH51 is not a leaf of this tree; losses not checked.

There are therefore no IBA rows or PAINT loss nodes to review on the PLABA eIK2
lineage. The candidate PAINT request is to split the apicomplexan eIF2alpha kinases
from the NEK-like kinases in `PTHR43671`, place the conserved eIF2alpha kinase
activity where the Plasmodium IK2 clade inherits it, and then add `PLABA` to the
terminal IBA export set described in
`projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md`.

## Research log

- 2026-12-09: `just deep-research-falcon PLABA eIK2 --fallback perplexity-lite`
  failed before writing a provider report. Falcon was unavailable and the fallback
  Perplexity provider was also unavailable in this checkout.
