# B7PRF6 / MTND_IXOSC review notes

## Manual triage

- `just fetch-gene IXOSC B7PRF6` seeded 12 GOA rows from UniProt, PAINT,
  TreeGrafter, InterPro and UniRule. It also confirmed that B7PRF6 belongs to
  PTHR23418, whose PANTHER family files were already present.
- `just phylo IXOSC B7PRF6` placed B7PRF6 at IXOSC leaf PTN001158912 in
  PTHR23418:SF0. The two Fe-ARD/methionine-salvage IBAs are rooted at
  PTN000602608; the nucleus IBA is rooted at PTN000602609.
- `just paint-losses IXOSC B7PRF6` reported no IRD or IKR loss on the B7PRF6
  lineage.
- `just deep-research-perplexity-lite IXOSC B7PRF6 --alias MTND_IXOSC` failed
  because the runtime only had `claude_code` as an installed deep-research
  backend. I did not use that backend because this VectorBase session is not to
  spawn sub-workers.
- Missing local publication fetches for PMID:16989860, PMID:26858196,
  PMID:28062648 and PMID:29193386 hit PubMed HTTP 429 responses. The review
  therefore uses the already cached PMID:15938715 and PMID:18625006, the
  existing PTHR23418 family review, the B7PRF6 UniProt record and the derived
  B7PRF6 PANTHER placement.

## Literature and family interpretation

No publication or database record found in this pass directly assays the
Ixodes scapularis B7PRF6/ISCW007295 product. The most direct evidence for the
eukaryotic ARD function comes from yeast and human ADI1/MTCBP-1:

- Hirano et al. showed that yeast YMR009W/ADI1 is required for growth on an
  MTA-cycle substrate under sulfur-depleted conditions and that either the yeast
  gene or human MTCBP-1 complements the deletion
  [source: PMID:15938715 "Disruption of the yeast ARD homolog, YMR009w gene, abolished ability of the cells to grow in this culture condition"] [source: PMID:15938715 "Re-expression of either the YMR009w or MTCBP-1 gene restored the cell growth"].
- Pirkov et al. independently verified ADI1 as the acireductone dioxygenase in
  their S. cerevisiae enzyme inventory for all steps of eukaryotic methionine
  salvage [source: PMID:18625006 "The 5'-methylthioadenosine phosphorylase was verified as Meu1p, the 2,3-dioxomethiopentane-1-phosphate enolase/phosphatase as Utr4p and the aci-reductone dioxygenase as Adi1p"].

The existing PTHR23418 family review already treats the Fe(2+)-requiring ARD
activity and methionine-salvage role as sound for catalytic ARD subfamilies,
including PTHR23418:SF0. B7PRF6 sits in SF0 as a full-length predicted
eukaryotic MtnD/ADI1 enzyme, so the Fe-ARD activity should be kept as core.

The Ni(2+)-requiring ARD reaction is different: it forms
methylthiopropionate, CO and formate and diverts the acireductone away from
KMTB and methionine regeneration. The PANTHER family review does not assert a
Ni-ARD term for SF0, and the yeast ADI1 review marks the UniRule nickel row as
over-annotated because the known eukaryotic salvage phenotype rests on the
Fe-dependent reaction. The Drosophila Adi1 review keeps the nickel rows as
non-core because direct fly evidence makes a secondary Ni-ARD activity
plausible, but B7PRF6 is a PE 3 tick protein with no species-specific metal or
enzyme assay. With no tick-specific Ni evidence, B7PRF6 should follow that
conservative treatment.

The two process rows need narrowing. `GO:0006555` is only the broad parent
L-methionine metabolic process. The PAINT and UniRule/InterPro rows to
`GO:0033353` capture participation in methionine regeneration but use the
SAM/SAH/homocysteine cycle term; `GO:0071267` L-methionine salvage is the
current live term that best matches the MTA-specific ARD step.

I did not add a cytosol row. The UniProt/HAMAP prediction says only
`Cytoplasm. Nucleus.`, the GO cytoplasm term is broad under the eukaryotic
cytoplasm policy, and the nucleus evidence is family-propagated from human ADI1
rather than from I. scapularis.
