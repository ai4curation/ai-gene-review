# selD (P16456) review notes

Deep research: no provider deep-research file was available for this gene in this
session; the review rests on the cached publications cited in GOA and on the
reviewed UniProt record.

- Function: selenophosphate synthetase. [source: file:ECOLI/selD/selD-uniprot.txt "Synthesizes selenophosphate from selenide and ATP."]
- Purified enzyme: selenium-dependent ATP cleavage to AMP + Pi, gamma-phosphate
  transferred to Se. [source: PMID:1606960 "Purified SELD protein is a monomer of 37 kDa in its native state and catalyses a selenium-dependent ATP-cleavage reaction delivering AMP and releasing the beta-phosphate as orthophosphate"]
- Structure (C17S mutant): homodimer; Mg2+ at each active site via conserved Asp;
  D51/D68/D91/D227/N87 essential. Activity needs Mg2+ and K+. [source: PMID:22081394 "EcSPS(C17S) crystallizes as a homodimer, which was further characterized by analytical ultracentrifugation experiments"] [source: PMID:22081394 "SPS activity is dependent on both Mg(2+) and K(+)"]
- Open discrepancy: monomer (1992 purified wild type) vs homodimer (2012 C17S
  structure + AUC). Recorded as a suggested question; homodimerization kept non-core.
- Two physiological outputs: Sec-tRNA(Sec) synthesis by SelA, and tRNA
  2-selenouridine. [source: PMID:2405383 "Gene disruption experiments demonstrated that the SelD protein is required both for the incorporation of selenium into the modified nucleoside 5-methylaminomethyl-2-selenouridine of tRNA and for the biosynthesis of selenocysteine"]
- Genetics: selD = fdhB. [source: PMID:2962989 "and selD (previously fdhB)"]
- Location: two cytosol IDA proteomics rows; cytoplasm IBA modified to cytosol.
- PAINT: no IRD/IKR loss on the lineage (`just paint-losses ECOLI selD`).
- Consistency: matches the PSEPK selD (P59392) review and the SelD part of
  modules/selenocysteine_biosynthesis_incorporation.yaml (selenide, water dikinase).
