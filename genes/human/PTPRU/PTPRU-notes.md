# PTPRU notes

## 2026-12-01: review from the PSEUDOENZYMES literature search (issue #7440)

No provider deep research: the Falcon run failed authentication (HTTP 403).
The review rests on the GOA papers (all abstract-only in the cache) and
PMID:32591542, found by the project's Europe PMC search.

- Direct assay: [source: PMID:32591542 "The PTPRU-D1 displays no detectable catalytic activity against a range of phosphorylated substrates"]. PTPRK-D1 is the
  active comparator in the same assay. Both intracellular domains are
  pseudophosphatases [source: PMID:32591542 "Here we demonstrate that PTPRU is unique amongst the RPTPs in possessing two pseudophosphatase domains."].
- Proposed mechanism: [source: PMID:32591542 "despite the absence of catalytic activity, PTPRU binds substrates of related phosphatases strongly suggesting that this pseudophosphatase functions in tyrosine phosphorylation by competing with active phosphatases for the binding of substrates"].
- Earlier cell-based work from one laboratory reported beta-catenin
  dephosphorylation [source: PMID:12501215 "PCP-2 in this complex could cause a significant reduction in the phosphorylation level in beta-catenin"]. That
  readout does not isolate PTPRU catalysis.

Decision: NEW NOT GO:0004725 (IDA, PMID:32591542). The IDA and IMP rows
for the same term are UNDECIDED, because the earlier papers' full texts could
not be read. The IBA and IEA rows are MARK_AS_OVER_ANNOTATED, with source
defects for the PAINT node and the UniProt EC number. just paint-losses: no
IRD/IKR found, but Q92729 is not a leaf of the cached PTHR24051 tree. Beta-catenin binding and junctional localisation
are kept as the core function. This NOT contradicts experimental and IBA rows,
so it should be reported to GO and PAN-GO.
