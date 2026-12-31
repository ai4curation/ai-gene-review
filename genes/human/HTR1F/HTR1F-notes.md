# HTR1F review notes

## 2026-12-23 review (AI, aminergic GPCR batch)

Sources read:
- `HTR1F-uniprot.txt` (P30939): function (including lasmiditan), subcellular location.
- Cached publications: PMID:8380639 and PMID:8384716 (cloning, abstract-only), PMID:21422162 (abstract-only),
  PMID:34239069 (lasmiditan cryo-EM letter; the cache holds only title and citation), full text PMID:35610220
  and PMID:35835867 (5-HT5A structure papers), PMID:39083597 (RAMP interactome).
- Cached Reactome entries R-HSA-380073, R-HSA-749454, R-HSA-749456 read from HEAD; R-HSA-390929 not cached.
- No PubMed searches beyond the cached set.

Key findings:
- Core: Gi/o-coupled serotonin receptor [source: PMID:8380639 "5-HT produced a dose-dependent inhibition of forskolin-stimulated cAMP accumulation (EC50 = 7.9 nM) in transfected cells."], selective for serotonin over
  other biogenic amines [PMID:8384716].
- Position 6.55 mutations nearly abolish 5-CT activity at HTR1F [PMID:35610220].

Decisions worth a second look:
- The IDA adenylate cyclase-inhibiting serotonin signalling row on PMID:35835867: the cached full text mentions
  HTR1F only in structural comparisons; accepted because the claim is well established, but the assay behind the
  row was not found (possibly supplementary).
- RAMP3 protein-binding row removed under the protein-binding policy.

Limits: no deep-research file; PANTHER tree not available (no IBA overruled).
