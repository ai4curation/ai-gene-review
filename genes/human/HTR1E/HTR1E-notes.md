# HTR1E review notes

## 2026-12-23 review (AI, aminergic GPCR batch)

Sources read:
- `HTR1E-uniprot.txt` (P28566): function, subcellular location, tissue specificity.
- Cached publications (abstract-only): PMID:1513320, PMID:1608964, PMID:1733778 (cloning papers),
  PMID:14744596 (guinea pig ortholog, human comparison), PMID:21422162 (1E/1F pharmacology), PMID:33762731
  (cryo-EM), PMID:32814053 (Y2H); full text PMID:35610220 (5-HT5A structure with 1E mutagenesis), PMID:25416956,
  PMID:28514442, PMID:33961781 (interactome screens), PMID:39083597 (RAMP interactome).
- Cached Reactome entries R-HSA-380073, R-HSA-749454, R-HSA-749456 read from HEAD; R-HSA-390929 not cached.
- No PubMed searches beyond the cached set.

Key findings:
- Core: Gi/o-coupled serotonin receptor [source: PMID:1513320 "5-HT produced a dose-dependent inhibition of forskolin-stimulated cAMP accumulation in intact cells stably expressing the 5-HT1E gene."]; selective for
  serotonin over catecholamines, histamine and melatonin [PMID:1733778].
- Rats and mice lack HTR1E [PMID:21422162, PMID:14744596], so no knockout data exist.

Decisions worth a second look:
- Six protein-binding rows (MEOX2, ATP5F1B x2, OPTN, RAMP2, RAMP3) removed under the protein-binding policy.
- IBA dendrite and the inferred synapse row kept non-core with no direct evidence.

Limits: no deep-research file; PANTHER tree not available (no IBA overruled); cloning papers abstract-only.
