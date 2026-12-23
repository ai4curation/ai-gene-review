# NMT1 review notes

## 2026-12-23 review (AI, mTORC1 regulators batch)

Sources read:
- `NMT1-uniprot.txt` (P30419): function (Gly and Lys myristoylation), catalytic activities, kinetics, location, ACBD6.
- Cached publications: PMID:25255805 (N-myristoylated proteome; full text), PMID:32103017 (lysine myristoylation of ARF6;
  full text), PMID:32111831 (NMT1 structures; full text), PMID:32686708 (NMT1, LAMTOR1, lysosomes and mTORC1; full text),
  PMID:26621918 (ACBD6; full text), PMID:34999170 (LAMTOR1 Gly-2 myristoylation in bladder cancer; abstract),
  PMID:9353336, PMID:9506952, PMID:22865860 (abstracts).
- Reactome titles from HEAD cache for R-HSA-141367, 2514859, 75108; R-HSA-162914, 2534087, 9919009 not cached (left TODO;
  reactome.org blocked).
- QuickGO: GO:1903749 confirmed obsolete.
- No NMT2 review at HEAD. No PubMed searches beyond the cached set; no deep-research file.

Decisions:
- Glycylpeptide N-tetradecanoyltransferase activity (11), N-terminal protein myristoylation, N-terminal peptidyl-glycine
  myristoylation, protein myristoylation, cytosol (7) ACCEPT.
- Lysine N6-myristoyltransferase rows (5) KEEP_AS_NON_CORE (genuine secondary activity, ARF6 Lys-3).
- Myristoyltransferase activity (5) and cytoplasm (3) TOO_GENERAL.
- ACBD6 protein binding (4) REMOVE.
- Membrane (2), protein localization to membrane (2) KEEP_AS_NON_CORE.
- Plasma membrane (IDA, PMID:9506952) UNDECIDED: abstract has no membrane data; full text not available.
- Regulation of opsin-mediated signaling (2), ketone metabolic process (HMGCLL1 substrate) and the obsolete positive
  regulation of protein localization to mitochondrion (tBID) MARK_AS_OVER_ANNOTATED: substrate-level effects of a
  housekeeping modifying enzyme.

mTORC1 link: NMT1 myristoylates LAMTOR1 (Ragulator) at Gly-2, needed for its lysosomal localisation and mTORC1 activation
[PMID:32686708, PMID:34999170]. No TORC1 process row exists in GOA; not added as NEW (an effect through one substrate),
mentioned in the core function description.
