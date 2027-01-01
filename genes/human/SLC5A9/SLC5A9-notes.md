# SLC5A9 (SGLT4) — curation notes

UniProt: Q2M3M2 · HGNC: SLC5A9 · 681 aa · multi-pass (13–14 TM) · SLC5 /
sodium:solute symporter (SSS) family, TC 2.A.21 · PANTHER PTHR11819:SF96.

## Deep research provenance

`SLC5A9-deep-research-asta.md` was generated with the `asta` provider (perplexity
unavailable in this container). asta is retrieval-only and returned off-target
material; it contributed nothing usable. This review rests on the curated UniProt
record (Q2M3M2), the cached publications, and OLS ontology checks. The asta file is
preserved verbatim.

## Core biology

SGLT4 is an electrogenic Na+-coupled sugar symporter whose defining substrate is
**D-mannose** (distinguishing it from the glucose-specific SGLT1/SGLT2).

- Na+-coupled sugar symport driven by the transmembrane Na+ gradient
  [source: file:human/SLC5A9/SLC5A9-uniprot.txt "Electrogenic Na(+)-coupled sugar symporter that may play a primary role in D-mannose and possibly D-fructose and D-glucose transport at the plasma membrane"] (CC:FUNCTION) [source: file:human/SLC5A9/SLC5A9-uniprot.txt "Transporter activity is driven by a transmembrane Na(+) electrochemical gradient set by the Na(+)/K(+) pump"]. Curated catalytic activity D-mannose(out) + n Na+(out) =
  D-mannose(in) + n Na+(in), RHEA:75475 (ECO:0000269|PubMed:15607332).
- Substrate specificity: exclusively recognises pyranose sugars with an axial
  2-hydroxyl group — mannose fits, hence the mannose preference.
- Plasma (cell) membrane; multi-pass
  [source: file:human/SLC5A9/SLC5A9-uniprot.txt "Cell membrane"] (CC:SUBCELLULAR LOCATION).
  No apical/basolateral resolution in the record (so the location stays at
  plasma membrane, not apical PM — contrast SGLT2).
- Tissue: small intestine, kidney and liver.
- Key functional paper is PubMed:15607332 (Tazawa et al. 2005, SGLT4
  characterisation); it is cached **abstract-only** (publications/PMID_15607332.md)
  and **not** cited by any GOA row. The abstract gives the substrate rank order
  (D-mannose >> glucose > fructose = 1,5AG > galactose) and confirms direct mannose
  uptake; it is quoted directly on the NEW GO:0140929 / GO:0015761 rows and the
  core function, alongside the curated UniProt FUNCTION/CATALYTIC text (which
  carries ECO:0000269|PubMed:15607332).

## Annotation decisions (14 GOA rows + 2 NEW)

- **Core MF — NEW**: GO:0140929 mannose:sodium symporter activity. D-mannose is
  SGLT4's primary, defining substrate, and the entry carries a curated experimental
  catalytic activity for Na+/D-mannose symport (RHEA:75475,
  ECO:0000269|PubMed:15607332). GO:0140929 is the exact substrate-specific term —
  the same one GOA already carries for the paralogous SGLT5 (SLC5A10) — so it is
  asserted as a NEW IC row and used as the core MF, rather than stopping at the
  generic GO:0005402. (The GOA GO:0005402 ARBA row's own evidence stops at the
  generic term, so it is not MODIFYed; the specific term is added as NEW.)
- **Core BP — NEW**: GO:0015761 mannose transmembrane transport (IC), matching the
  mannose symport activity.
- **MF — ACCEPT**: GO:0015149 hexose transmembrane transporter activity (IEA;
  correct hexose substrate class, complementary substrate-specificity axis covering
  the fructose/glucose secondary substrates too).
- **CC — ACCEPT**: GO:0005886 plasma membrane (IBA/IEA/TAS).
- **BP — ACCEPT**: GO:0035725 sodium ion transmembrane transport (IEA; the Na+ leg
  of symport).
- **KEEP_AS_NON_CORE**: GO:0005362 low-affinity D-glucose:sodium symporter activity
  (TAS Reactome). D-glucose is only a weak/"possibly" secondary substrate; mannose
  is primary, so glucose-specific symport is a genuine but peripheral activity.
- **TOO_GENERAL**: GO:0005402 carbohydrate:monoatomic cation symporter activity
  (IEA ARBA; generic parent of the asserted GO:0140929), GO:0008645 hexose
  transmembrane transport (TAS; parent of the asserted GO:0015761), GO:0015370
  solute:sodium symporter activity, GO:0022857 transmembrane transporter activity
  (IBA + IEA), GO:0016020 membrane (IEA), GO:0055085 transmembrane transport (IEA).
- **MARK_AS_OVER_ANNOTATED**: GO:0070062 extracellular exosome (HDA urinary-exosome
  MS dragnet; same rationale as SGLT2/SGLT5).

## Ontology checks (OLS, 2026-12-21)

- GO:0140929 mannose:sodium symporter activity is a descendant of GO:0005402
  carbohydrate:monoatomic cation symporter activity AND of GO:0015370 solute:sodium
  symporter activity (same ancestry confirmed for SGLT5). So asserting GO:0140929:
  (i) makes GO:0005402 TOO_GENERAL (its generic parent), and (ii) makes GO:0015370
  TOO_GENERAL via a Na+-specific descendant (together with GO:0005362, also under
  GO:0015370).
- GO:0005402 itself is NOT under GO:0015370 (it sits under carbohydrate transporter
  GO:0015144 and solute:cation symporter GO:0015294, not the Na+-specific branch);
  the GO:0015370 TOO_GENERAL verdict therefore rests on GO:0140929 and GO:0005362,
  not on GO:0005402.

## core_functions

MF GO:0140929 mannose:sodium symporter activity; location GO:0005886 plasma
membrane; directly_involved_in GO:0015761 mannose transmembrane transport.
