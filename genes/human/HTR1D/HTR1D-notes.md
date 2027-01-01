# HTR1D review notes

## 2026-12-23 review (AI, aminergic GPCR batch)

Sources read:
- `HTR1D-uniprot.txt` (P28221): function, subunit, subcellular location, tissue specificity.
- Cached publications (abstract-only): PMID:1565658, PMID:1652050 (cloning papers), PMID:10452531 (dimers),
  PMID:33762731 (cryo-EM), PMID:9186750 (ileum pharmacology); full text PMID:39083597 (RAMP interactome).
- Cached Reactome entries R-HSA-380073, R-HSA-749454, R-HSA-749456 read from HEAD; R-HSA-390929 is not cached
  and reactome.org is blocked, so its title stays a TODO.
- No PubMed searches beyond the cached set.

Key findings:
- Core: Gi/o-coupled serotonin receptor [source: PMID:1652050 "robust inhibition of forskolin-stimulated cAMP accumulation and formation of a pertussis toxin-sensitive high agonist affinity binding state"]; binds
  sumatriptan [PMID:1565658]; structure with 5-HT and G protein [PMID:33762731].
- Homodimer / HTR1B heterodimer [PMID:10452531].
- Ileal circular-muscle contraction attributed to a 5-HT1D-type receptor by antagonist pharmacology
  [PMID:9186750]: kept non-core.

Decisions worth a second look:
- InterPro2GO rows for vasoconstriction, regulation of locomotion and regulation of behavior marked
  over-annotated: family-signature mappings to physiology, with no supporting HTR1D evidence read (UniProt only
  says "May play a role in vasoconstriction", citing reviews).
- RAMP3 protein-binding row removed under the protein-binding policy.

Limits: no deep-research file; PANTHER tree not available (no IBA overruled); all primary papers abstract-only.
