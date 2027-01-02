# LSF1 notes

## 2026-12-01: review from the PSEUDOENZYMES literature search (issue #7440)

No provider deep research: the Falcon run failed authentication (HTTP 403).
PMID:31266901 (first published 2019-07-02) was found by the project's Europe
PMC search. Both it and PMID:20018601 were read in full text.

- No phosphatase activity: [source: PMID:31266901 "The recombinant dual specificity phosphatase (DSP) domain of LSF1 had no detectable phosphatase activity."]
  SEX4 is the positive control [source: PMID:31266901 "By contrast, phosphatase activity was detected with the recombinant SEX4 protein even when using 20-fold less protein in the assay (50 ng)."].
- No glucan dephosphorylation, and function needs glucan binding, not the
  catalytic Cys [source: PMID:31266901 "Thus, glucan binding, but not phosphatase activity, is required for the function of LSF1 in starch degradation."].
- The 2010 paper behind the IMP carbohydrate phosphatase row did not measure
  LSF1 activity. Its data argue against a SEX4-like role, but the authors
  then keep two hypotheses open [source: PMID:20018601 "However, both of these sorts of experiments might fail to reveal a glucan phosphatase activity of LSF1, for the following reasons."]: dephosphorylation of a different set of glucan
  chains, or protein dephosphorylation. The 2019 data answer the first (no
  glucan phosphatase activity of the BAM1-LSF1 complex; catalytic Cys
  dispensable). The second is untested.

Decision: NEW NOT GO:0019203 (IDA). The IMP and IEA carbohydrate phosphatase
rows are REMOVE (full text of the IMP source read), with source defects for TAIR
(IMP row) and InterPro (IPR045204 mapping, suspected). The ARBA "phosphatase
activity" row is MARK_AS_OVER_ANNOTATED, because protein phosphatase activity
was never tested. NEW starch binding (IDA: W479A W514A abolishes starch binding in vivo). This NOT
contradicts a TAIR IMP row and should be reported.
