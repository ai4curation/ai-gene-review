# RPS6 review notes

## 2026-12-23 review (AI, mTORC1 pathway batch)

Sources read:
- `RPS6-uniprot.txt` (P62753): function, subunit, location, PTM (phosphorylation, hydroxylation, ADP-ribosylation).
- Cached publications: every PMID cited in the GOA rows, with PMID:19946888 (HEAD only, copied in for
  validation). Read in most depth: PMID:8706699, PMID:23636399, PMID:25901680, PMID:34516797, PMID:8590812,
  PMID:18697920, PMID:15590835.
- Quotes are checked against the publication cache at HEAD. Some papers had newer full-text fetches in the
  working tree during the review; quotes were restricted to the HEAD text, and each reference's review_notes
  records whether HEAD holds full text or the abstract only.
- Related review at HEAD: RPS3 (older, pre-policy style; not followed where it accepts cytoplasm).
- No PubMed searches were run.

Ribosomal-protein HTP rows, judged by the CLAUDE.md rules: structural constituent from 40S mass spectrometry (HDA)
accepted; RNA binding from mRNA interactome capture kept non-core; nucleus from a sperm nucleus proteome kept non-core;
membrane from an NK cell membrane proteome marked over-annotated (ER-bound ribosomes co-purify, no membrane feature).

Key findings:
- Core: 40S structural protein [source: PMID:8706699 "This allowed us to identify all proteins from the 40S human ribosomal subunit in the HPLC elution profile."]; SSU processome component (UniProt, from the cryo-EM structures of
  PMID:34516797, whose cached abstract does not name eS6); nucleolar targeting [PMID:8590812].

Decisions worth a second look:
- GO:0015935 small ribosomal subunit (IDA, PMID:15590835) is from a yeast (S. cerevisiae) SSU processome paper;
  TOO_GENERAL with a WRONG_EVIDENCE_CODE source defect (probable ortholog transfer coded as IDA).
- TOR signaling (IDA, PMID:16428328) marked over-annotated: S6 phosphorylation is the assay readout, and being the end
  substrate of S6K is not participation in TOR signalling.
- Glucose homeostasis (ISS from mouse) UNDECIDED: the mouse knock-in paper is not cached.
- Small subunit processome, small subunit biogenesis and nucleolus accepted as a second core function; rRNA
  processing (IMP) kept non-core.

Limits: no deep-research file; PANTHER not needed (no IBA rows); Reactome R-HSA-9629869 not cached, title stays TODO.
