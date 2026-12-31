# PYK2 notes (P52489, YOR347C)

- Pyruvate kinase, EC 2.7.1.40 [source: file:yeast/PYK2/PYK2-uniprot.txt "Reaction=pyruvate + ATP = phosphoenolpyruvate + ADP + H(+);"]; Mg2+ and K+ cofactors by similarity only (ECO:0000250).
- Second, functional PK isoenzyme [source: PMID:9139918 "it encodes a second functional pyruvate kinase isoenzyme, Pyk2p"]; overexpression fully replaces Pyk1 [source: PMID:9139918 "could completely substitute for the PYK1-encoded enzymatic activity"].
- FBP-insensitive and glucose-repressed [source: PMID:9139918 "Pyk2p is active without fructose-1,6-bisphosphate"]; [source: PMID:9139918 "PYK2 gene expression is subject to glucose repression"]; proposed low-flux isoform [source: PMID:9139918 "may be used under conditions of very low glycolytic flux"].
- Lower expression and specific activity than Pyk1 in pyk1 pyk2 background with ectopic expression [source: PMID:21907146 "activity in PYK2-expressing cells was lower: the TEF1pr-PYK2 strain had 22% and the CYCpr-PYK2 strain 5% activity"].
- Peripheral mitochondrial association of all glycolytic activities [source: PMID:16962558 "all glycolytic enzymes are associated with mitochondria in yeast"] (abstract only; activity assays cannot separate Pyk1/Pyk2).
- Melatonin pull-down hit [source: PMID:31708896 "pyruvate kinase 1 (Pyk2p; band a)"] - note the paper's own naming confusion (calls it pyruvate kinase 1 but lists Pyk2p); weak affinity-capture evidence marked over-annotated.

Decisions: ACCEPT PK activity (all evidence), glycolysis, cytoplasm/cytosol; REMOVE bifid shunt (RCA mis-mapping from GLUCFERMEN-PWY); MODIFY obsolete GO:0061620 -> GO:0006096; MARK_AS_OVER_ANNOTATED monocarboxylic acid metabolic process (ARBA), melatonin binding; KEEP_AS_NON_CORE Mg/K binding, mitochondrion.
