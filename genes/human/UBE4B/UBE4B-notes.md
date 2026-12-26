# UBE4B review notes

## 2026-12-23 review (AI, mTORC1 regulators batch)

Sources read:
- `UBE4B-uniprot.txt` (O95155): function (E3/E4, p53, HGS/early endosome, UNC45B, TRA2A/PYCR2, KLHL22, NIPSNAP1),
  subunit, location, caspase cleavage.
- Cached publications: PMID:36440598 (UBE4B-KLHL22-mTOR in brain development; full text), PMID:21317885 (p53/Hdm2;
  abstract), PMID:11802788 (caspase/granzyme B cleavage, E3-like activity; abstract), PMID:17369820 (CDC-48/p97-UFD-2-CHN-1,
  myosin; abstract), PMID:23509263 (mouse U-box mutagenesis; abstract), PMID:11435423 (U-box proteins as E3s; at HEAD),
  PMID:33961781 (BioPlex).
- QuickGO: mouse Ube4b (Q9ES00) rows behind the Compara/ISS transfers: ATP binding is an MGI IDA from PMID:23509263;
  enzyme binding is an IPI with VCP (Q01853, PMID:12504083, not cached).
- Related review at HEAD: KLHL22 (does not mention UBE4B).
- No PubMed searches beyond the cached set; no deep-research file.

Decisions:
- E4 activity (3), E3 activity (3), ubiquitin-dependent catabolism (5), proteasome-mediated catabolism, protein
  ubiquitination ACCEPT.
- Ubiquitin-protein transferase activity TOO_GENERAL.
- Enzyme binding (IEA, ISS from mouse VCP IPI) MODIFY to ATPase binding (GO:0051117).
- ATP binding (Compara from mouse) REMOVE, with a SUSPECTED source defect on the mouse MGI IDA (ATP in a ubiquitination
  assay is the E1's substrate).
- Granzyme-mediated apoptotic signaling and response to UV (IDA, PMID:11802788) MARK_AS_OVER_ANNOTATED: UBE4B is a
  cleavage substrate, not shown to act in these processes.
- Ubiquitin ligase complex, nucleus (3), cytoplasm (4), early endosome, ERAD (2) KEEP_AS_NON_CORE. Cytoplasm kept non-core
  rather than TOO_GENERAL because UBE4B acts outside endosomes and to keep the four rows consistent.
- Protein binding (UBL7) REMOVE.

mTORC1 link: UBE4B degrades KLHL22, which otherwise degrades DEPDC5 (GATOR1), so UBE4B restrains mTORC1 [PMID:36440598].

Limits: PANTHER tree unavailable; HGS/endosome papers (PMID:24344129, 32841720) not cached, cited through UniProt.
