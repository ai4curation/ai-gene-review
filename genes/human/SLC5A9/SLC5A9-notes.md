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
  [file:human/SLC5A9/SLC5A9-uniprot.txt CC:FUNCTION "Electrogenic Na(+)-coupled
  sugar symporter that may play a primary role in D-mannose and possibly
  D-fructose and D-glucose transport at the plasma membrane"; "Transporter
  activity is driven by a transmembrane Na(+) electrochemical gradient set by the
  Na(+)/K(+)" pump]. Curated catalytic activity D-mannose(out) + n Na+(out) =
  D-mannose(in) + n Na+(in), RHEA:75475 (ECO:0000269|PubMed:15607332).
- Substrate specificity: exclusively recognises pyranose sugars with an axial
  2-hydroxyl group — mannose fits, hence the mannose preference.
- Plasma (cell) membrane; multi-pass
  [file:human/SLC5A9/SLC5A9-uniprot.txt CC:SUBCELLULAR LOCATION "Cell membrane"].
  No apical/basolateral resolution in the record (so the location stays at
  plasma membrane, not apical PM — contrast SGLT2).
- Tissue: small intestine, kidney and liver.
- Key functional paper is PubMed:15607332 (Tazawa et al. 2005, SGLT4
  characterisation); it is **not** cached and **not** cited by any GOA row, so the
  core-function support here is quoted from the curated UniProt FUNCTION/CATALYTIC
  text (which carries ECO:0000269|PubMed:15607332), not invented.

## Annotation decisions (14 GOA rows)

- **Core MF — ACCEPT**: GO:0005402 carbohydrate:monoatomic cation symporter
  activity (IEA ARBA; the Na+/sugar symport mechanism, substrate-agnostic, the
  best-fitting core term since there is no mannose:Na+ symporter term),
  GO:0015149 hexose transmembrane transporter activity (IEA; correct hexose
  substrate class, complementary substrate-specificity axis).
- **CC — ACCEPT**: GO:0005886 plasma membrane (IBA/IEA/TAS).
- **BP — ACCEPT**: GO:0008645 hexose transmembrane transport (TAS; the core
  hexose/mannose transport process), GO:0035725 sodium ion transmembrane transport
  (IEA; the Na+ leg of symport).
- **KEEP_AS_NON_CORE**: GO:0005362 low-affinity D-glucose:sodium symporter activity
  (TAS Reactome). D-glucose is only a weak/"possibly" secondary substrate; mannose
  is primary, so glucose-specific symport is a genuine but peripheral activity.
- **TOO_GENERAL**: GO:0015370 solute:sodium symporter activity (parent of the
  asserted GO:0005402/GO:0005362 symporter branch), GO:0022857 transmembrane
  transporter activity (IBA + IEA), GO:0016020 membrane (IEA), GO:0055085
  transmembrane transport (IEA).
- **MARK_AS_OVER_ANNOTATED**: GO:0070062 extracellular exosome (HDA urinary-exosome
  MS dragnet; same rationale as SGLT2/SGLT5).

## Ontology checks (OLS, 2026-12-21)

- GO:0005402 carbohydrate:monoatomic cation symporter activity ancestors:
  carbohydrate transmembrane transporter (GO:0015144), solute:monoatomic cation
  symporter (GO:0015294), symporter activity (GO:0015293), secondary active /
  active transmembrane transporter, transmembrane transporter activity (GO:0022857).
  It is NOT under GO:0015370 solute:sodium symporter — so GO:0015370 is TOO_GENERAL
  via the separately-asserted GO:0005362 (low-affinity glucose:Na+ symporter), which
  IS in the sodium-symporter branch, not via GO:0005402.

## core_functions

MF GO:0005402 carbohydrate:monoatomic cation symporter activity; location
GO:0005886 plasma membrane; directly_involved_in GO:0008645 hexose transmembrane
transport.
