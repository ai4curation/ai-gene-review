# AVPR1A (V1a vasopressin receptor) review notes

Deep research via falcon/perplexity-lite failed (no provider keys); research from cached publications and UniProt.

- Gq-coupled AVP receptor, PLC/calcium [source: PMID:8106369 "the expressed V1a AVP receptor is coupled to phospholipase C via a pertussis toxin-insensitive pathway"]
- Surface localization: fluorescent-ligand at cell surface [source: PMID:8106369 "Localization of the expressed receptor at the cellular surface"]; ectodomain antibodies on non-permeabilized hVSMC [PMID:29386406]. 7TM PM receptor, extracellular ligand face. NOT intracellular.
- beta-arrestin internalization, rapid recycling [PMID:14757828]; endosome/endocytic vesicle non-core.
- ACKR3 heteromer modulates vasoconstriction [PMID:29386406]
- Vasoconstriction core [source: PMID:29386406 "antagonize aVP-mediated constriction of isolated arteries"]; behaviors from rodent data kept non-core.
- "generation of precursor metabolites and energy" over-annotation; BBB-transport NAS rows UNDECIDED (cited reviews don't mention AVPR1A).

## 2026-11-24 ORGANELLES endosome batch 2

- Two endosome rows: GO:0005768 IDA PMID:14757828 (ARUK-UCL) and TAS PMID:10858434 (PINC). Both
  stay KEEP_AS_NON_CORE.
- PMID:14757828 full text (cache) read: HA-V1aR (wild type, small N-terminal epitope tag) in
  HEK293T moves from the plasma membrane into endocytotic vesicles ("endosomes") after 30 min AVP and
  recycles (44% at 40 min, 85% at 120 min). No endosome or stage marker; beta-arrestin 2-YFP is
  excluded from V1aR vesicles. Rule 11: a wild-type small-tagged receptor moved by its own ligand is
  a real ligand-driven recycling pool even in a foreign host (CXCR4/FGFR4/LPAR1 pattern). The
  early-endosome sorting route is cited from earlier work, not shown, so no stage row.
- PMID:10858434 abstract only: C-terminal GFP fusions stably expressed, internalized after agonist.
  Enough for TAS; the row follows the IDA row's action.
- The GO:0030139 endocytic vesicle row is not part of the endosome and was not changed.
