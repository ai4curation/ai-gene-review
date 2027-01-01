# nud-2 (C. elegans, O45717) review notes

## 2026-09-27 initial review (claude-code)

Context: sole worm NudE/NDEL family member; comparative for `modules/nucleokinesis.yaml` and `modules/linc_complex.yaml` (UNC-83 KASH recruits NUD-2).

Key evidence
- UNC-83 (KASH) binds NUD-2 C terminus and recruits it to the NE (HeLa co-expression; worm IF uninformative); nud-2(ok949) hyp7 nuclear migration defect (1.2%), enhanced with bicd-1 (14.2%); NUD-2/LIS-1 module parallel to BICD-1/EGAL-1/DLC-1 [source: PMID:20005871 "These data demonstrate that UNC-83 recruits NUD-2 to the nuclear envelope through a direct interaction in vivo."].
- P-cell nuclear migration through constrictions: dynein via UNC-83 central; nud-2;bicd-1 failed migrations and GABA neuron loss [PMID:27697906].
- Kinetochore: recruited by CENP-F-like HCP-1/2; sustains kinetochore dynein; delayed attachments, chromatin bridges; dispensable for centrosome separation, pronuclear migration, spindle positioning; synthetic with partial lis-1 RNAi [PMID:29192061].
- Spindle-region accumulation pre-NEBD via C-terminal helix; retention of dynein regulators [PMID:35817834].
- RNAi convulsion / GABA vesicle phenotypes [PMID:16996038, abstract only].
- Falcon deep research (nud-2-deep-research-falcon.md) consistent (kinetochore role, quantitative reductions); used as supporting text for NEW MF.

Decisions
- NEW MF GO:0140659 (IMP PMID:29192061). Core: NE-localized nuclear migration along MT; kinetochore dynein/chromosome segregation.
- MODIFY GO:0031022 nuclear migration along microfilament -> GO:0030473 (paper is about dynein/kinesin via UNC-83).
- Kinetochore and chromosome segregation IBAs ACCEPTED (worm-validated; note fungal NudE lacks this, worm has CENP-F-like HCP-1/2).
- Centrosome, centrosome localization, mitotic centrosome separation, MT nucleation IBAs over-annotated: worm null shows normal centrosome functions.
- Kinesin complex IBA removed; synapse IEA (process-inferred) removed; protein binding rows removed.
- GABAergic synaptic transmission IMP/IGI over-annotated (indirect; likely via P-cell migration/neuron loss or vesicle trafficking).

## Session 2026-12-26 (claude-code): re-check of the REMOVE and over-annotated rows

Scope: every non-`protein binding` row that this review rejected, checked against the GOA row, the
way the resource annotated the whole paper (QuickGO by reference), and the paper itself.

Changed:
- GO:0051932 synaptic transmission, GABAergic (3 rows): over-annotated -> KEEP_AS_NON_CORE, as in the lis-1 and nud-1 reviews of the same experiment (PMID:16996038, abstract-only).
- GO:0045202 synapse (derived by rule from the rows above): REMOVE -> MARK_AS_OVER_ANNOTATED, as in lis-1.
- GO:0016477 cell migration (IBA): over-annotated -> KEEP_AS_NON_CORE. "No worm data" is not evidence of loss; the node is bilaterian, fly nudE is a one-to-one ortholog, and the PTHR10921 family review calls the placement sound. That family review's sentence about this row was updated.

Upheld, tree placement now quoted and answered: centrosome, kinesin complex, microtubule nucleation, mitotic centrosome separation, centrosome localization. The direct data are the normal centrosome kinetics in nud-2 null zygotes (PMID:29192061).

This supersedes the lines above that call the GABAergic rows over-annotated.
