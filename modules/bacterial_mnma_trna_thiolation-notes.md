# Bacterial MnmA tRNA thiolation

## 2026-11-07 — PR6199 source-specific follow-up

PMID:31801798 explicitly identifies the assayed HB27 Ttc1727 protein. Its reconstituted iron content, spectra, Cys mutations and apoenzyme control establish cluster-supported activity under the tested conditions. The C-type annoton now records a [4Fe–4S] cofactor; the measurement does not establish native cellular occupancy or a universal MnmA requirement.

IscS and SufS each supply sulfur in a reductant-free coupled assay. These remain conditional alternatives, not assertions that either supplies native flux exclusively. Removing unqualified donor process claims from gene cores does not withdraw the demonstrated reconstitution.

The general family-specificity statement was moved from biological knowledge gaps to module notes. Exact prior gap and affected gene core assertions are preserved in analysis/module_audits/bacterial_mnma_trna_thiolation/review-round1-consultation/superseded-assertions.json. Existing terminal-chemistry and native-donor questions remain.

## 2026-11-28 — PANTHER tree check and Tus subunit IBD placement (PR7024 review)

The six family reviews behind this module (PTHR33279 TusA, PTHR34874 TusD, PTHR38780 TusC, PTHR37526 TusB, PTHR37010 TusE, PTHR11933 MnmA) cite `modules/bacterial_mnma_trna_thiolation-analysis/tree-check.txt` for their leaf, clade and PAINT-node claims. The analysis is described in that folder's `README.md`. Its trees are PANTHER release 19.0, and its first line records the release; each family block records its PAINT snapshot date(s).

PAINT places the GO:0002143 (tRNA wobble position uridine thiolation) IBD for TusD at PTN002166909, which holds only the 7 gammaproteobacterial TusD leaves. For TusB, TusC and TusE the IBD sits at the family root, which also covers the Thermotoga maritima and Dictyoglomus turgidum DsrEFH-like homologs (TM_0979 to TM_0981, Dtur_0512 to Dtur_0514) and, for TusC and TusE, characterised Dsr-system proteins (Allochromatium vinosum DsrF O87897; DsvC P45573). All three family reviews now judge the process IBD TOO_DEEP and request MOVE_IBD to the gammaproteobacterial clade (PTN002206508 TusB, PTN002215355 TusC, PTN002200710 TusE), matching the TusD placement. The module's member genes are all in those clades, so no module claim changes.
