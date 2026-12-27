# Plasmodium Hemoglobin Digestion And Hemozoin Formation Notes

## Boundary

- This draft is scoped to `Plasmodium falciparum 3D7` asexual blood-stage
  hemoglobin catabolism. It starts once host hemoglobin is present in the acidic
  food vacuole and models the proteases, HDP and terminal aminopeptidases that
  have direct support in PLAF7 reviews or Swiss-Prot.
- Cytostome biogenesis, hemoglobin endocytosis, digestive-vacuole pH/ion
  control, neutral-lipid beta-hematin nucleation and antimalarial inhibition
  are adjacent mechanisms and left out of this first compact module.
- The Chugh et al. HFC is represented as a process node with individual
  food-vacuole participants rather than as a single protein-complex selector
  with active units. That avoids asserting that every recovered protein is an
  obligate structural subunit of the complex.

## Reviewed and unreviewed PLAF7 members

- Already reviewed on `main`: `HDP`, `PMII`, `APP`, `M1AAP`.
- Concrete proteins included but not locally reviewed yet: `FP2A`, `FP2B`,
  `PMIV`, `PMIII/HAP`, `FLN` and `LAP`.
- `PMI` and `FP3` are deliberately not in this first HFC-centered draft. This
  first endopeptidase node follows the anti-HDP/anti-FP2 HFC pulldowns rather
  than all food-vacuole hemoglobinases: `PMI` is a food-vacuole plasmepsin but
  was not named in the Chugh et al. HFC abstract/result quoted here, while
  `FP3` is a food-vacuole falcipain but was not identified in the anti-FP2/HDP
  HFC pulldowns.

## Follow-up curation

- Review `FP2A`/`FP2B` next among this module's missing local genes: FP2 is both
  a cysteine hemoglobinase and the HDP-binding partner used in the in-vitro
  hemoglobin-to-hemozoin assay.
- Review `FLN` before extending the module to cover apicoplast transit-peptide
  turnover; the UniProt record gives FLN a food-vacuole/apicoplast split that
  will need careful core versus non-core handling.
- Keep HDP's exact activity as a proposed `heme ligase activity` NTR until GO
  has a molecular-function term for EC 4.99.1.8 / RHEA:53712.
