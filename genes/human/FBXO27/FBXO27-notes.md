# FBXO27 notes

## 2026-12-24 second look (with FBXO2, FBXO6, mouse Fbxo2; family PTHR12125)

- **Lysophagy.** The earlier review proposed a new GO term, but GO:0062093 lysophagy exists. The proposal is
  replaced by a NEW row. Evidence: [source: PMID:28743755 "SCFFBXO27 ubiquitinates glycoproteins in damaged lysosomes to regulate autophagic machinery recruitment"] (abstract only) and [source: PMID:32931479 "where Fbxo27 deficiency slows but does not abolish lysophagy"] (full text, citing the first paper).
- **Comparator check (QuickGO, 2026-12-24).** GO:0062093 has no annotations for any gene product. The query form
  returns positives for the sister term GO:0098792 xenophagy, which the ubiquitin ligase RNF213 carries (IDA,
  PMID:34012115). A ligase that tags the target therefore can carry a selective autophagy term.
- **ERAD.** Now marked as an over-annotation, as on FBXO17. For: the gene lies inside the clade of the seeds;
  PMID:34515398 names it as an ERAD ligase subunit; it weakly precipitates high-mannose glycoproteins. Against:
  [source: PMID:18203720 "FBXO27 did not bind appreciably to any family of glycans on the array, including high mannose glycans"], and the authors limit this role to FBXO2 and FBXO6. No paper found tests FBXO27 in ERAD.
- **Mannose binding.** The earlier review proposed GO:0005537 as a replacement term. The array result above does
  not support it, so it was dropped. Carbohydrate binding is kept.
- **Location.** [source: PMID:28743755 "FBXO27 is subject to N-myristoylation, which localizes it to membranes"]. The
  abstract does not say which membranes, so no membrane term is proposed. The Reactome cytosol rows cover SCF
  ligases as a class. They are kept as non-core.
- **Cardiomyocytes.** In PMID:37658156 FBXO27 lowers LAMP2 and its overexpression *reduces* autophagy. That is the
  opposite direction to lysophagy and is not annotated.
- The full text of PMID:28743755 would settle the location and the loss-of-function data.
