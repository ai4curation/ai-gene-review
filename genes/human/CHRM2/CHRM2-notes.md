# CHRM2 evidence notes


## 2026-10-26: complete source-specific acetylcholine panel audit

Human M2–Go structures and G-protein activation assays (full PMID:36690613) do not directly measure adenylyl cyclase or cAMP. Retain true inhibitory signaling using independent human CHO-cell experiments (PMID:17065363), which also distinguish Gs-dependent cAMP stimulation at high carbachol and Gq/11-dependent IP accumulation. Hence M2 PLC signaling is a demonstrated non-core capacity rather than a false claim simply because Gi/o is preferred.

Native mouse cardiac regulation (PMID:20884879, PMID:24318880) supports conserved cardiac physiology without identifying every human Galpha effector from the whole-cell response. Presynaptic autoreceptor scope and neuronal locations are bounded by subtype-resolved native experiments, including PMID:8182478 and neuromuscular studies. Arrestin binding is supported by wild-type/mutant phosphorylation studies (PMID:10952973), curated ARRB1/2 interaction and later recruitment experiments. The original PMID:11566136 has bovine-arrestin/construct limits and is not the sole proof of native human binding. Nervous-system developmental and virus-response claims remain source-specific unresolved; they are not removed from titles or predominance of other functions.

Methods and limits: reviewed all 64 original annotations, preserving every machine-sourced term, qualifier, reference, partner and evidence field. No new annotation was added. Genuine Falcon and fallback provider attempts were made in the foundation batch and failed with authentication/quota errors; no provider report was fabricated. Normal PMID fetching and targeted public-source recovery were used instead, with access limitations stated per claim. Logs are retained under `.cache/module-audit-logs/acetylcholine-foundation-fetch/`; cached source files were not hand-edited. This review follows the current bare-protein-binding and root-organelle policies.

Actions: ACCEPT 52, KEEP_AS_NON_CORE 2, MODIFY 7, REMOVE 1, UNDECIDED 2. Focused strict/schema, ontology-term and source-quote checks, record-section backfill and HTML rendering are recorded in the final audit report; remaining biological uncertainties above are not validation failures.


## PR #5582 follow-up, 2026-10-26

Normalized human-facing citation identifiers and spacing, preserving every machine annotation field and existing supporting quotation. Removed exactly repeated summary prefixes from reasons where a separate substantive explanation remains. All annotation actions remain unchanged for this gene.

## 2026-12-22: weekly compliance pass (evidence receipts)

No annotation action changed in this pass. The review already judged all 64 rows; what was
missing was the evidence receipt behind each judgement, which `just compliance-all` scored at
58.01 weighted (the lowest of the 126 GPCR reviews in the corpus).

Quotes added, by claim:

- Plasma membrane and the `GO:0016020` → `GO:0005886` refinement: **corrected 2026-12-24.** This pass
  originally quoted PMID:22278061, "The M2 muscarinic acetylcholine receptor (M2 receptor) is
  essential for the physiological control of cardiovascular function through activation of
  G-protein-coupled inwardly rectifying potassium channels", on the reasoning that GIRK channels are
  plasma-membrane effectors reached by extracellular acetylcholine. That was an inference, and the
  quote states a physiological role rather than a location — PMID:22278061 is a T4L-fusion,
  IL3-deleted receptor crystallised in lipidic cubic phase, which localises nothing. For a cellular-
  component row the receipt has to assert the compartment, so all 22 `GO:0005886` rows and both
  `GO:0016020` MODIFY rows now quote the curated UniProt statement instead,
  `CHRM2-uniprot.txt` `CC SUBCELLULAR LOCATION: Cell membrane ... Multi-pass membrane protein`, whose
  experimental `ECO:0000269` tags name PubMed:22278061, PubMed:24256733 and PubMed:3443095 — the same
  three papers these rows rest on. This also gives the IDA `GO:0016020` row (whose own reference,
  PMID:11566136, is the bovine beta-arrestin structure) and the IEA `GO:0016020` row (which had no
  quote at all) a receipt of their own, which a MODIFY needs. The GIRK sentence is kept where it does
  real work, in the reference-level finding for PMID:22278061.
- `GO:0016907` receptor activity and `GO:0007213` pathway: PMID:24256733 on the orthosteric pocket
  ("Asp1033.32 recognition of the ligand cation plays a critical role in both agonist binding and
  receptor activation", and Nb9-8 raising iperoxo affinity as much as heterotrimeric Gi does),
  PMID:36690613 on the acetylcholine-bound M2R-G-protein complex, PMID:3443095 on subtype-specific
  muscarinic ligand affinities, and PMID:31073061 on M2R/M4R coupling to Gi/o.
- Cyclic-nucleotide pathways (`GO:0007187`, `GO:0007188`, `GO:0007193`): PMID:7616390, CHO-m2 cells
  coupling to pertussis-toxin-sensitive inhibition of adenylyl cyclase; PMID:17065363 separating
  Gs-dependent cAMP stimulation from Gi-dependent inhibition. **Corrected 2026-12-24.** The
  PMID:17065363 quote was cut back to "had no effect on the inhibition of forskolin-stimulated cAMP
  synthesis.", whose subject is Gsα knockdown, not M2 — standing alone it reads as a negative result,
  the opposite of the claim it supports. All four places now carry the whole sentence
  ("Suppression of the G(s)alpha subunit using RNA interference abolished stimulation of cAMP
  synthesis induced by 1 mM carbachol in both control and pertussis toxin-treated CHO-M(2) cells but
  had no effect on the inhibition of forskolin-stimulated cAMP synthesis."): the `GO:0007193` MODIFY
  row, both `GO:0007197` rows (which also had a blank line inside the quoted scalar) and
  `core_functions[0]`. The reference-level finding already quoted it in full.
- `GO:0008016` regulation of heart contraction: PMID:20884879 placing m2R upstream of Gi/o and IKACh.
- `GO:0030669` clathrin-coated endocytic vesicle membrane: PMID:10952973, the acidic-flank sites
  affecting internalization and arrestin2 interaction of wild-type and mutant M2.
- `GO:1990763` arrestin-family binding: PMID:7822302, direct binding assays against m2 mAChR.
- `GO:0009615` response to virus (still UNDECIDED): the UniProt `CC:INDUCTION` line, "Up-regulated in
  response to enterovirus 71 (EV71) infection." This records what the row rests on; it does not
  resolve a function, which is why the action is unchanged.

Findings with verbatim quotes were added to every PMID reference that lacked them, and to the seven
Reactome reactions that describe M2 itself (acetylcholine binding, antagonist binding, the
receptor-as-GEF step, Gi binding and dissociation, and the two beta-arrestin steps, one of which
names CHRM2 explicitly). Three `suggested_questions` and three `suggested_experiments` were added.

Remaining advisory gaps: the eight GO_REF references have no quotable cached text, and sixteen
Reactome reactions in the clathrin-machinery chain describe generic endocytic steps in which M2 is
cargo rather than actor, so no finding was written for them. Weighted compliance 58.01 → 94.59.
