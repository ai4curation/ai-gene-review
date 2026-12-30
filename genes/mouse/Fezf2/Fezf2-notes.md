# Fezf2 (Mus musculus, Q9ESP5) — curation notes

## 2026-11-26 — initial review (claude-code, Fable 5.2)

Trigger: Kroon, Sanalidou, …, Flames & Rico (2026) *Nature Neuroscience*,
"The identity gene *Fezf2* is repurposed postnatally to specify inhibitory input in an
activity-dependent manner" — DOI:10.1038/s41593-026-02515-6. **No PMID yet** (published online
2026-11-26; not indexed in PubMed at review time). The full text was extracted from the uploaded
PDF and cached as `publications/DOI_10.1038_s41593-026-02515-6.md` so that `supporting_text`
quotes validate; cite it by DOI.

### Gene gestalt

- C2H2 zinc-finger TF (Fez family), forebrain-restricted. Nuclear, sequence-specific RNAPII
  DNA-binding factor, **bifunctional** (activator GO:0001228 + repressor GO:0001227; both IDA,
  Lodato 2014 PMID:24997765). Represses Hes5 with Fezf1 (Shimizu 2010 PMID:20431123).
- **Embryonic core = selector gene** for layer-5 extratelencephalic (subcerebral / corticospinal)
  projection neurons: neuron fate determination (GO:0048664) and commitment to specific neuron type
  (GO:0021902), controlling their neurotransmitter identity and long-range connectivity
  [PMID:24997765; Chen 2005 PMID:16284245]. Rich downstream developmental annotations (forebrain/
  telencephalon/dentate-gyrus development, axon guidance/fasciculation, dendrite development,
  locomotor behaviour) — all kept `KEEP_AS_NON_CORE` as consequences of the identity program.
- Lodato 2011 (PMID:21338885) already showed that L5 projection-neuron identity set by Fezf2
  **non-cell-autonomously** shapes the laminar distribution of cortical interneurons and GABAergic
  inhibition — an embryonic precursor to the postnatal theme of the new paper.

### New finding (this paper) and how it is modelled

- **Postnatal, activity-dependent repurposing:** *Fezf2* expression is regulated by neuronal
  activity specifically in L5 ET cells (not IT / L2-3). It behaves as a **late-response gene** —
  its 2.7 kb promoter carries AP-1 (Fos/Jun) and EGR1 sites, c-Fos occupies the promoter, and Fos
  activates it [source: DOI:10.1038/s41593-026-02515-6 "c-Fos occupies the Fezf2 promoter and that Fezf2 expression can be directly regulated by the IEG Fos"]. NB: this is regulation *of* Fezf2 by
  others — it is **not** a function of the FEZF2 protein, so it is not annotated on Fezf2 (it is
  captured in the description and the module/GO-CAM upstream of Fezf2).
- **New function annotated:** FEZF2 sets the **number of PV+ perisomatic inhibitory synapses** onto
  L5 ET cells. shFezf2 → mIPSC frequency −45%, Syt2+ (PV) bouton density −18%, with shRNA-resistant
  rescue; late knockdown also reduces boutons (maintenance). Added as **NEW**
  `GO:1905704 positive regulation of inhibitory synapse assembly`, qualifier
  `acts_upstream_of_or_within`, evidence IMP, cited by DOI.
  - *Why acts_upstream_of_or_within, not involved_in:* FEZF2 is a nuclear TF. It does not build the
    synapse; CDH22 and the PV interneuron do. Per the project participation test, the TF "does the
    transcriptional work", so it acts upstream. The physical synaptic participant is CDH22 (see
    `genes/mouse/Cdh22`).
- **Mechanism / effector:** FEZF2 transcriptionally controls the cell-surface cadherin **Cdh22**.
  Activity ↑ → Fos → Fezf2 (+16% at 6 h) → Cdh22 (+85%, 6–24 h); Fezf2 OE → Cdh22 +22%; shFezf2
  abolishes activity-induced Cdh22. Captured in `core_functions[2]` and in the dedicated module
  `FEZF2_CDH22_PV_INHIBITION`. Cntn6 is also activity/Fezf2-linked but its knockdown does **not**
  change inhibitory input (so no inhibitory-synapse annotation for Cntn6).
- **Open mechanism (knowledge gap):** direct vs indirect FEZF2→Cdh22 regulation is unresolved
  (the authors state "Further research is needed to determine whether FEZF2 regulates Cdh22
  expression by directly binding its promoter"). Recorded as a BIOLOGY knowledge_gap +
  suggested_experiment (FEZF2 ChIP/CUT&RUN at Cdh22).

### Ortholog-transfer source defects — RETRACTED (2026-12-23)

I initially flagged four GOA rows on mouse Fezf2 (Q9ESP5) as ortholog-transfer source defects from
**Drosophila Earmuff/dFezf (erm, UniProtKB:Q9VQ56)**. **This was wrong — all four are withdrawn.**
The error was exactly the CLAUDE.md "do not overrule curators from incomplete evidence" pitfall: I
read the titles/abstracts (which foreground the fly ortholog) without reading the full texts, both of
which are cached in this PR with `full_text_available: true` and both of which assay the **mouse**
protein directly. The ai4c-reviewer bot caught the first pair; checking the full texts refuted all four.

- GO:0000976 & GO:0043565 (IDA, PMID:28245922, Janssens 2017). The full text purifies the **mouse**
  Fezf2 DNA-binding domain "Fezf2 (270-436)" — exactly the Q9ESP5 zinc-finger array (ZN_FING 272..435) —
  and shows by EMSA that it "bound the sequence from the wild-type but not the mutant ErmRE with a high
  affinity and specificity in vitro". The IDA is correctly attributed to the mouse protein. Terms stay
  `ACCEPT`; the EMSA sentence is now the rows' own `supported_by`, and the `WRONG_REFERENCE` defects are
  deleted.
- GO:0043697 cell dedifferentiation & GO:0050767 regulation of neurogenesis (IGI, PMID:20152183,
  Weng 2010, With/From Q9VQ56). The full text shows a **mouse** Fezf2 transgene restores Drosophila erm
  function ("targeted expression of the fly Erm or mouse Fezf1 or Fezf2 transgenic protein … restored the
  function of Erm"; "Mouse fezf1 and fezf2 cDNAs were sequenced … cloned into the pUAST-HA vector"). This
  is a legitimate cross-species-rescue IGI that correctly sits on mouse Fezf2 with the fly gene as
  With/From — not a mis-filed ortholog annotation. Actions changed `MARK_AS_OVER_ANNOTATED` →
  `KEEP_AS_NON_CORE` (sound but peripheral to the mammalian corticospinal-identity core), the rescue
  sentence added as `supported_by`, and the `WRONG_GENE_PRODUCT` defects deleted. The paired IEA
  cell-dedifferentiation row (ARBA) is set `KEEP_AS_NON_CORE` for consistency.

Lesson: always read the cached full text (`full_text_available: true`) before asserting a wrong
reference/wrong gene, especially when the title names a paralog or ortholog.

### Not done / follow-ups

- The DOI paper will get a PMID once indexed; re-point the DOI reference and re-quote if the cached
  text is replaced by a `just fetch-gene`/deep-research artifact.
- Human FEZF2 and zebrafish fezf2 (`genes/DANRE/fezf2`) are separate entries; a cross-species pass
  on the activator/repressor and the new inhibitory-wiring role would be worthwhile.
- No source defects remain in this review (the four ortholog-transfer flags were retracted; see above).
