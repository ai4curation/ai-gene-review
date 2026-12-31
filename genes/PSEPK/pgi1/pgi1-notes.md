# pgi1 (Glucose-6-phosphate isomerase 1) — Pseudomonas putida KT2440

UniProt: Q88LW9 (G6PI1_PSEPK); locus PP_1808; 554 aa; EC 5.3.1.9.
Evidence level: PE 3 (Inferred from homology). All UniProt functional annotation is propagated from HAMAP-Rule MF_00473; no gene-specific experimental papers found for this locus.

## FUNCTION
Pgi catalyzes the reversible aldose-ketose isomerization of glucose-6-phosphate and fructose-6-phosphate, interconverting the two hexose-phosphate pools.

- [source: file:PSEPK/pgi1/pgi1-uniprot.txt "Catalyzes the reversible isomerization of glucose-6-phosphate to fructose-6-phosphate."] (UniProt)
- [source: file:PSEPK/pgi1/pgi1-uniprot.txt "RecName: Full=Glucose-6-phosphate isomerase 1"] (UniProt)
- [source: file:PSEPK/pgi1/pgi1-uniprot.txt "AltName: Full=Phosphoglucose isomerase 1"] (UniProt)
- [source: file:PSEPK/pgi1/pgi1-uniprot.txt "AltName: Full=Phosphohexose isomerase 1"] (UniProt)

## CATALYTIC ACTIVITY
Reaction: alpha-D-glucose 6-phosphate = beta-D-fructose 6-phosphate (RHEA:11816), EC 5.3.1.9.

- [source: file:PSEPK/pgi1/pgi1-uniprot.txt "Reaction=alpha-D-glucose 6-phosphate = beta-D-fructose 6-phosphate;"] (UniProt)
- [source: file:PSEPK/pgi1/pgi1-uniprot.txt "EC=5.3.1.9"] (UniProt)

Three predicted catalytic active-site residues (proton-relay isomerization mechanism): His/Glu/Lys-type residues at positions 359 (proton donor), 390, 518.
- [source: file:PSEPK/pgi1/pgi1-uniprot.txt "ACT_SITE 359"] (UniProt)
- [source: file:PSEPK/pgi1/pgi1-uniprot.txt "/note= ... Proton donor"] (UniProt)

## PATHWAY
UniProt assigns Pgi to two carbohydrate pathways by homology:
- Gluconeogenesis (Carbohydrate biosynthesis).
  - [source: file:PSEPK/pgi1/pgi1-uniprot.txt "Carbohydrate biosynthesis; gluconeogenesis."] (UniProt)
- Glycolysis (EMP), G3P + DHAP from D-glucose, step 2/4.
  - [source: file:PSEPK/pgi1/pgi1-uniprot.txt "Carbohydrate degradation; glycolysis; D-glyceraldehyde 3-phosphate and glycerone phosphate from D-glucose: step 2/4."] (UniProt)

### Pathway context in P. putida KT2440 (important caveat)
P. putida KT2440 does NOT use the Embden-Meyerhof-Parnas (EMP/glycolysis) pathway for glucose catabolism. Glucose is degraded almost exclusively via the Entner-Doudoroff (ED) pathway (and the cyclic EDEMP variant); the EMP-specific enzyme 6-phosphofructokinase (Pfk) is essentially absent/non-functional, so net glycolytic flux from glucose through fructose-6-phosphate to fructose-1,6-bisphosphate does not occur. The genome paper describes KT2440 as metabolically versatile but lacking a complete EMP route.
- "Complete genome sequence and comparative analysis of the metabolically versatile Pseudomonas putida KT2440" (PMID:12534463)

Consequently, in KT2440 the physiologically relevant direction of Pgi is gluconeogenic / anabolic: converting fructose-6-phosphate (generated from ED-pathway triose/hexose intermediates) into glucose-6-phosphate to supply hexose-phosphate-derived biosynthesis (e.g. LPS, peptidoglycan, glycogen precursors, and the EDEMP recycling node). Pgi connects the fructose-6-phosphate and glucose-6-phosphate pools and feeds the oxidative pentose-phosphate / G6P branch.

The generic "glycolytic process" (GO:0006096) BP term is a HAMAP/UniRule homology transfer reflecting the canonical role of Pgi in the EMP pathway of organisms that run glycolysis. It is not an accurate representation of the in vivo physiological role of this enzyme in KT2440, which routes glucose through ED rather than EMP. It should be treated as an over-annotation (true at the generic enzyme-class level, but not the relevant biology for this organism).

## SUBCELLULAR LOCATION
Cytoplasm (soluble enzyme acting on phosphorylated sugar intermediates).
- [source: file:PSEPK/pgi1/pgi1-uniprot.txt "SUBCELLULAR LOCATION: Cytoplasm"] (UniProt)

## FAMILY / DOMAINS
Belongs to the GPI family (COG0166; Pfam PF00342 PGI; SIS domains; HAMAP MF_00473). Substrate-binding involves the phosphosugar (carbohydrate derivative / monosaccharide binding).
- [source: file:PSEPK/pgi1/pgi1-uniprot.txt "Belongs to the GPI family."] (UniProt)
- [source: file:PSEPK/pgi1/pgi1-uniprot.txt "Pfam; PF00342; PGI"] (UniProt)

## CURATION SUMMARY (per annotation)
- GO:0004347 glucose-6-phosphate isomerase activity (MF) — ACCEPT; exact core catalytic function, matches EC 5.3.1.9 and UniProt name.
- GO:0006094 gluconeogenesis (BP) — ACCEPT; physiologically relevant anabolic role in KT2440; UniProt pathway.
- GO:0051156 glucose 6-phosphate metabolic process (BP) — ACCEPT; specific and accurate (Pgi produces/consumes G6P).
- GO:0006096 glycolytic process (BP) — MARK_AS_OVER_ANNOTATED; KT2440 uses ED not EMP; homology transfer, not in-vivo glycolytic flux.
- GO:0005737 cytoplasm (CC) — ACCEPT; soluble cytoplasmic enzyme.
- GO:0005829 cytosol (CC) — ACCEPT (more specific CC); consistent with cytoplasm.
- GO:0048029 monosaccharide binding (MF) — KEEP_AS_NON_CORE; substrate (G6P/F6P) binding; subsumed by catalytic activity, generic.
- GO:0097367 carbohydrate derivative binding (MF) — MARK_AS_OVER_ANNOTATED; very broad binding parent, uninformative when catalytic MF present.
- GO:1901135 carbohydrate derivative metabolic process (BP) — MARK_AS_OVER_ANNOTATED; broad parent of glucose-6-phosphate metabolic process.

## 2026-11-13 update: harmonized glycolytic-process decision

The GO:0006096 glycolytic process row changes from MARK_AS_OVER_ANNOTATED to KEEP_AS_NON_CORE. The same action is now used on pgi2 (PP_4701) and on the class II aldolase fba (PP_4960). The reaction is a glycolytic reaction, and in KT2440 Pgi works within the glucose-catabolic EDEMP cycle, which recycles part of the ED-derived triose phosphate to hexose phosphates [source: PMID:26350459 "about 10% of the triose phosphates were found to be recycled back to form hexose phosphates"]. Its physiological direction stays gluconeogenic [source: PMID:26350459 "the EMP (operating in a gluconeogenic fashion)"], so the term is true but not core. The view above, that the term is a pure over-annotation, is superseded. The cytoplasm row is now TOO_GENERAL (cytosol is accepted), as is the carbohydrate derivative metabolic process row (entailed by the accepted glucose 6-phosphate metabolic process).
