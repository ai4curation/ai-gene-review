# HTR1A review notes

## 2026-12-23 review (AI, aminergic GPCR batch)

Sources read:
- `HTR1A-uniprot.txt` (P08908): function, activity regulation, subunit, subcellular location, tissue specificity.
- Cached publications, abstract-only unless noted: PMID:3138543 (clone G-21), PMID:33762731 (structures),
  PMID:37935376, PMID:37935377 (TAAR1 structures that include 5-HT1A), PMID:8393041, PMID:22957663, PMID:9736659,
  PMID:1330092, PMID:22035699, PMID:24157794, PMID:25485703, PMID:26365466; full text PMID:35610220, PMID:39083597.
- QuickGO: mouse Htr1a (Q64264) source annotations behind the ISS/IEA rows are knockout phenotypes (PMID:9826725,
  PMID:11080193; not read).
- Reactome R-HSA-9648268, R-HSA-9693347, R-HSA-9693478 not cached (reactome.org blocked); titles stay TODO.

Key findings:
- Core: Gi/o-coupled serotonin receptor inhibiting adenylyl cyclase [source: PMID:1330092 "5-HT1A agonists strongly inhibited nonstimulated- as well as forskolin- or isoproterenol-stimulated adenylyl cyclase."]; HTR1A-Gi structures with
  PI4P at the G protein interface [PMID:33762731].
- Raphe autoreceptor [source: PMID:9736659 "activation of these receptors inhibits the firing of serotonin neurons and diminishes the release of this neurotransmitter in the prefrontal cortex"]: regulation of serotonin secretion kept
  non-core.
- Heteroreceptor complexes with FGFR1, GPR39/GALR1 (Fuxe/Borroto-Escuela papers): protein-binding rows removed;
  receptor-receptor interaction kept non-core.

Decisions worth a second look:
- Serotonin metabolic process (mouse KO) marked over-annotated (the receptor regulates, it does not metabolise);
  regulation of dopamine metabolic process kept non-core.
- Positive regulation of cell population proliferation (TAS, transfected NIH-3T3 mitogenesis) marked over-annotated.
- InterPro2GO regulation of vasoconstriction and regulation of hormone secretion marked over-annotated; regulation
  of behavior kept non-core (UniProt mood/behaviour statement).
- No IBA rows overruled.

Limits: no deep-research file; PANTHER tree unavailable; most papers abstract-only.
