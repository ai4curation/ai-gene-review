# USP4 review notes

## 2026-12-23 review (AI, mTORC1 regulators batch)

Sources read:
- `USP4-uniprot.txt` (Q13107): function, catalytic activity, kinetics, subunit, location, PTM, CAUTION (retracted
  PMID:21415856, structure republished as PMID:25404403).
- Cached publications (most new cache files from the parallel fetch; abstract-only unless noted): PMID:16316627,
  PMID:16472766, PMID:11461834 (TRIM21/Ro52), PMID:16339847 (A2A receptor), PMID:20595234 (PRPF3/SART3, splicing),
  PMID:22347420 (PDK1; full text), PMID:25404403 (DUSP-Ubl kinetics; full text), PMID:28604766 (HAS2; full text),
  PMID:30514904 (RHEB/mTORC1; full text), PMID:21522127 (ARF-BP1), PMID:23313255 (RIPK1), PMID:22001210
  (DUSP-UBL structures), PMID:18728397 (USP39 screen), PMID:9827704 (1997 DUB review).
- Reactome R-HSA-5688426, R-HSA-5696564, R-HSA-8869456 (titles filled from HEAD cache).
- No PubMed searches beyond the cached set; no deep-research file.

Key findings:
- Core: cysteine-type deubiquitinase (USP family), protein deubiquitination, nucleus and cytosol.
- mTORC1 link: AKT phosphorylates USP4 S445 and USP4 deubiquitinates RHEB, releasing it from TSC [PMID:30514904];
  kept non-core (one substrate-specific output).
- Splicing: USP4/SART3 deubiquitinate PRPF3 [PMID:20595234]; tri-snRNP assembly rows kept non-core (term
  approximate; the paper describes remodelling/U4 ejection).

Decisions:
- Six protein binding rows REMOVE (TRIM21, ADORA2A, SART3, HUWE1, RIPK1, HAS2).
- Negative regulation of protein ubiquitination (IMP, self-deubiquitination) MODIFY to protein deubiquitination.
- Identical protein binding (isolated DUSP-UBL fragment) MARK_AS_OVER_ANNOTATED.
- Lysosome TAS (PMID:9827704) UNDECIDED: review abstract does not mention USP4 or lysosomes; full text not readable.
- Cytoplasm rows TOO_GENERAL (cytosol asserted with same qualifier).

Leads not filed:
- Reactome R-HSA-5696564 ("USP25 deubiquitinates DDX58") supports a USP4 TAS row; the cached summary names only
  USP25. Participant list not checkable (reactome.org blocked); the activity row is accepted on other evidence.
- PMID:18728397 (USP39) supports a USP4 IDA row; USP4 likely an active comparator in the uncached full text.

Limits: PANTHER tree unavailable; several papers abstract-only.
