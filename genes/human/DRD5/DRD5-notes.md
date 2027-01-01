# DRD5 review notes

## 2026-12-23 review (AI, aminergic GPCR batch)

Sources read:
- `DRD5-uniprot.txt` (P21918): function, activity regulation, interactions, subcellular location, tissue
  specificity, disease.
- Cached publications (abstract-only unless noted): PMID:1826762 (cloning), PMID:7727453, PMID:9457173 (review),
  PMID:10531415, PMID:11036203, PMID:11500503, PMID:16352863, PMID:18403039, PMID:37221270; full text
  PMID:20531939, PMID:28154160, PMID:39083597, PMID:32296183 (HEAD only, materialised for validation).
- Cached Reactome entries R-HSA-379044, R-HSA-744886, R-HSA-744887 read from HEAD; R-HSA-390835 not cached and
  reactome.org blocked, so its title stays a TODO.
- No PubMed searches were needed beyond the cached set.

Key findings:
- Core: Gs-coupled dopamine receptor [source: PMID:1826762 "As with D1, the dopamine D5 receptor stimulates adenylyl cyclase activity."], with tenfold higher dopamine affinity than D1.
- Plasma membrane delivery needs N-glycosylation at Asn7 [PMID:10531415]; concentrated on primary cilia
  [PMID:20531939, PMID:28154160] (kept as non-core; the general cilium row MODIFY to non-motile cilium).
- Blood pressure / NADPH oxidase role from D5-/- mice and HEK293 cells [PMID:16352863]; the ROS metabolic
  process row MODIFY to negative regulation of ROS metabolic process (GO:2000378).

Decisions worth a second look:
- GO:0071880 adenylate cyclase-activating adrenergic receptor signalling (IBA, node PTN001205212 seeded only by
  beta-adrenergic receptors) left UNDECIDED: it looks over-propagated, but the PANTHER tree is unreachable,
  so the node placement could not be checked (same handling as ADRA1A/ADRA1B/ADRA1D).
- GO:0006874 calcium homeostasis (TAS review) marked over-annotated; PLC-activating signalling kept non-core.
- RAMP1/2/3 and NOTCH2NLC protein-binding rows removed under the protein-binding policy.

Limits: no deep-research file; PANTHER tree unavailable; most papers abstract-only.
