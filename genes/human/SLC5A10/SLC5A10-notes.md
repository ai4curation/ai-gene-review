# SLC5A10 (SGLT5) — curation notes

UniProt: A0PJK1 · HGNC: SLC5A10 · multi-pass apical PM protein · SLC5 /
sodium:solute symporter (SSS) family, TC 2.A.21 · PANTHER PTHR11819:SF128
("SODIUM/MANNOSE COTRANSPORTER SLC5A10").

## Deep research provenance

`SLC5A10-deep-research-asta.md` was generated with the `asta` provider (perplexity
unavailable in this container). asta is retrieval-only and returned off-target
material; it contributed nothing usable. This review rests on the curated UniProt
record (A0PJK1), the cached publications, and OLS ontology checks. The asta file is
preserved verbatim.

## Core biology

SGLT5 is a kidney-specific electrogenic Na+/sugar symporter whose physiological
substrates are **D-mannose and D-fructose** (not glucose).

- Na+-coupled mannose/fructose symport, 1:1 Na+:sugar coupling
  [source: file:human/SLC5A10/SLC5A10-uniprot.txt "Electrogenic Na+-coupled sugar symporter that actively transports D-mannose or D-fructose at the plasma membrane, with a Na+ to sugar coupling ratio of 1:1"] (CC:FUNCTION). Curated catalytic
  activities: D-mannose(out) + Na+(out) = D-mannose(in) + Na+(in) (RHEA:72907) and
  D-fructopyranose(out) + Na+(out) = D-fructopyranose(in) + Na+(in) (RHEA:72915);
  both ECO:0000269 (PubMed:22212718, 23451068, 24573086).
- Kinetics: KM ~0.45 mM for D-mannose, ~0.62 mM for D-fructopyranose.
- Exclusively recognises pyranose sugars with an axial 2-hydroxyl group; inhibited
  by phlorizin.
- Primary physiological role: renal reabsorption of filtered D-mannose ("Has
  likely evolved to enable renal reabsorption of D-mannose"), plus dietary
  D-fructose reabsorption across the proximal-tubule brush border.
- Apical cell membrane; multi-pass
  [source: file:human/SLC5A10/SLC5A10-uniprot.txt "Apical cell membrane"] (CC:SUBCELLULAR LOCATION). Predominantly expressed in kidney.
- Functional papers PubMed:22212718 / 23451068 / 24573086 are **not** cached and
  **not** cited by any GOA row; core-function support here is quoted from the
  curated UniProt FUNCTION/CATALYTIC text (which carries their ECO:0000269 tags).

### Isoform caveat (dominant renal isoform is transport-dead)

UniProt curates FUNCTION/CATALYTIC/kinetics explicitly as "[Isoform 1]" — the
displayed canonical isoform A0PJK1-1 (synonym IF2), which is the transport-active
form. Isoform 2 (A0PJK1-2, synonym IF3) lacks residues 187-213 (VSP_029417) and
"[Isoform 2]: Appears to have no transporter activity" (ECO:0000269|PubMed:22212718),
yet is "The most abundant isoform expressed in kidney" (PubMed:22212718). So the
single most abundant renal splice form does NOT carry the sugar-transport function;
organ-level transport depends on the relative abundance of the minor isoform 1.
Captured in `functional_isoforms` (SLC5A10_TRANSPORT_ACTIVE / _TRANSPORT_DEAD) and
summarised in the top-level description. All transport/MF rows reviewed below
describe the active isoform 1.

## Annotation decisions (18 GOA rows)

- **Core MF — ACCEPT**: GO:0140929 mannose:sodium symporter activity (IBA + IEA;
  primary core MF), GO:0140930 fructose:sodium symporter activity (IBA + IEA; core
  MF). These are the exact substrate-specific symporter terms — no refinement
  needed.
- **CC — ACCEPT**: GO:0005886 plasma membrane (IBA/TAS), GO:0016324 apical plasma
  membrane (IEA/ISS; specific core location).
- **BP — ACCEPT**: GO:0015761 mannose transmembrane transport (IEA; primary core
  process), GO:0015755 fructose transmembrane transport (IEA; core process),
  GO:0035725 sodium ion transmembrane transport (IEA; the Na+ leg of symport).
- **TOO_GENERAL**: GO:0008645 hexose transmembrane transport (TAS; parent of the
  asserted mannose/fructose transport), GO:0015370 solute:sodium symporter activity
  (TAS; parent of the asserted mannose/fructose:Na+ symporter MFs), GO:0022857
  transmembrane transporter activity (IEA), GO:0016020 membrane (IEA), GO:0055085
  transmembrane transport (IEA).
- **MARK_AS_OVER_ANNOTATED**: GO:0070062 extracellular exosome x2 (HDA urinary and
  prostatic exosome proteomics; MS dragnet, not a functional site).

## Ontology checks (OLS, 2026-12-21)

- GO:0140929 mannose:sodium symporter activity ancestors include GO:0015370
  solute:sodium symporter, GO:0005402 carbohydrate:cation symporter, GO:0015578
  mannose transmembrane transporter activity, GO:0015149 hexose transporter and
  GO:0022857 — confirming GO:0015370 and GO:0022857 are TOO_GENERAL once the
  mannose/fructose:Na+ symporter terms are asserted.

## core_functions

Two core functions:
1. GO:0140929 mannose:sodium symporter activity → GO:0015761 mannose transmembrane
   transport, apical PM (GO:0016324).
2. GO:0140930 fructose:sodium symporter activity → GO:0015755 fructose
   transmembrane transport, apical PM (GO:0016324).
