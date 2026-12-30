# HTR6 review notes

## 2026-12-23 review (AI, aminergic GPCR batch)

Sources read:
- `HTR6-uniprot.txt` (P50406): function, subunit, subcellular location, tissue specificity, domain.
- Cached publications: PMID:8522988 (cloning), PMID:17189269 (Fyn), PMID:35714614 and PMID:37327704 (structures)
  abstract-only; full text PMID:23027611 (mTOR), PMID:24614691 (MAP1B-LC1), PMID:30853821 (Nova-1),
  PMID:36989299 (serotonin-HTR6-Gs structure), PMID:39083597 (RAMP interactome).
- Cached Reactome entries R-HSA-379044, R-HSA-744886, R-HSA-744887 read from HEAD; R-HSA-390931 not cached
  (reactome.org blocked), title left as TODO.
- PMID:28154160 (TULP3 ciliary trafficking) lists an HTR6 clone in its methods but reports no HTR6 result in the
  text, so the mouse-derived cilium row is kept non-core without direct human evidence.

Key findings:
- Core: Gs-coupled serotonin receptor [source: PMID:8522988 "The recombinant human 5-HT6 receptor is positively coupled to adenylyl cyclase"], high constitutive activity [PMID:36989299]; "mediates excitatory neurotransmission"
  [PMID:36989299].
- Non-canonical: Fyn SH3 binding and ERK activation [PMID:17189269]; mTOR recruitment [PMID:23027611].

Decisions worth a second look:
- GO:0004969 histamine receptor activity (TAS, PMID:8522988) REMOVE: the cloning abstract describes a serotonin
  receptor and nothing read shows histamine binding; likely a mis-selected term, but full text not read, so no
  source defect was filed.
- Fyn protein-binding row MODIFY to GO:0017124 SH3 domain binding; mTOR/RPTOR/NF1, MAP1B, Nova-1 and RAMP rows
  removed under the protein-binding policy.
- ARBA positive regulation of signaling / cell communication rows TOO_GENERAL beside positive regulation of TOR
  signaling (kept non-core).

Limits: no deep-research file; PANTHER tree not available (no IBA overruled).
