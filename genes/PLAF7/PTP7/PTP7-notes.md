# PTP7 curation notes

## Evidence summary

`just fetch-gene PLAF7 PTP7` created the O97336 GOA/UniProt seed, fetched the
full-text cache for PMID:35930605, and confirmed that no IBA rows are exported
for this PLAF7 gene.

Carmo et al. is the sole gene-specific primary source in the seeded GOA set.
The paper tagged endogenous PTP7 with GFPsand and HA, placed PTP7 at
host-cytoplasmic puncta by live fluorescence microscopy, at the periphery of
REX1-labeled Maurer's clefts by super-resolution microscopy, at Maurer's clefts
and vesicle-like structures by immunogold electron microscopy, and in partial
co-occurrence with the electron-dense-vesicle marker PTP2 [source: PMID:35930605 "Gold particles are observed at the Maurer's clefts and at vesicle-like structures"].

PTP7-GFPsand GFP-Trap recovered Maurer's-cleft, J-dot, electron-dense-vesicle
and RBC-skeleton proteins. The immunoblot confirmation covers PF3D7_0801000 and
MESA, but the experiment is a co-IP from detergent-solubilized infected RBCs,
so it establishes PTP7-associated compartmental proteins rather than direct
binary binding. The existing `GO:0005515 protein binding` row is therefore the
uninformative bare protein-binding annotation.

Two independent CS2 PTP7 knockouts still delivered EMP1 to Maurer's clefts but
lost trypsin-accessible surface EMP1 and accumulated numerous vesicle-like
structures at the clefts. Full removal of the C-terminal low-complexity region
phenocopied the knockout for vesicle accumulation and EMP1 surface delivery,
while smaller C-terminal deletions were milder. The functional annotation is
therefore forward trafficking of EMP1-containing vesicles from Maurer's clefts
toward the host erythrocyte membrane, not a general defect in the initial export
of EMP1 into the host cell.

## Annotation decisions

| Term | Decision | Notes |
| --- | --- | --- |
| `GO:0005515 protein binding` | `REMOVE` | GFP-Trap detects PTP7-associated exported-protein compartments but does not identify a direct molecular activity. |
| `GO:0016020 membrane` | `KEEP_AS_NON_CORE` | UniProt predicts a central transmembrane helix and maps that to generic membrane; the primary paper places PTP7 at membranous compartments but does not prove topology. |
| `GO:0016192 vesicle-mediated transport` | `ACCEPT` | Knockout and C-terminal-truncation phenotypes directly support PTP7's core role in EMP1 vesicle-mediated forward trafficking. |
| `GO:0020036 Maurer's cleft` | `ACCEPT` | Endogenous PTP7 tags localize at Maurer's clefts by light and electron microscopy. |
| `GO:0030430 host cell cytoplasm` | `ACCEPT` | PTP7 is exported beyond the parasite into host erythrocyte cytoplasmic puncta. |
| `GO:0030581 symbiont intracellular protein transport in host` | `ACCEPT` | PTP7 is required for the host-cytoplasmic leg of EMP1 transport from Maurer's clefts to the erythrocyte membrane. |
| `GO:0031982 vesicle` | `ACCEPT` | Immunogold and co-occurrence data place PTP7 at vesicle-like structures / electron-dense vesicles. |
| `GO:0043657 host cell` | `KEEP_AS_NON_CORE` | Directly supported host-cell export; kept rather than `TOO_GENERAL` because GO does not place host cell cytoplasm / Maurer's cleft / vesicle under `GO:0043657` (the host-cytoplasm term sits under `GO:0043656 host intracellular region`), so the specific rows do not entail it. Non-core: it localizes no PTP7 activity. |

## PANTHER and PAINT follow-up

O97336 is classified by UniProt in `PTHR23353:SF23 PROTEIN HAIRLESS`, under
root `PTHR23353 RAB-GAP/TBC-RELATED`; `just paint-losses PLAF7 PTP7` reported
that O97336 is not a leaf of the current PTHR23353 tree. PTP7 is a Plasmodium
exported EMP1-trafficking factor rather than a hairless/RAB-GAP/TBC-related
protein, so the concrete PAINT follow-up is to reclassify PTP7 into a suitable
Plasmodium exported-protein family before PAINT can propagate the
Maurer's-cleft, electron-dense-vesicle and EMP1-trafficking annotations.

The direct molecular mechanism is dark. PTP7 has no recognizable ATPase, GTPase
or lipid-remodeling domain, and the authors explicitly note that the molecular
basis for vesicle accumulation at Maurer's clefts after C-terminal deletion is
unclear.
