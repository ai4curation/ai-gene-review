# RHEB review notes

## 2026-12-23 review (AI, mTORC1 pathway batch)

Sources read:
- `RHEB-uniprot.txt` (Q15382): function, catalytic activity, activity regulation, subunit, location, PTM, binding and
  mutagenesis features.
- Cached publications: every PMID cited in the GOA rows. Read in most depth: PMID:29236692, PMID:22819219,
  PMID:15340059, PMID:15854902, PMID:12842888, PMID:12906785, PMID:24529379, PMID:33157014, PMID:22002721.
- Quotes are checked against the publication cache at HEAD. Some papers had newer full-text fetches in the
  working tree during the review; quotes were restricted to the HEAD text, and each reference's review_notes
  records whether HEAD holds full text or the abstract only.
- Related reviews at HEAD: TSC2 (Rheb GAP accepted), MTOR, RPTOR.
- No PubMed searches were run.

Key findings:
- Core: allosteric activator of mTORC1 [source: PMID:29236692 "RHEB binds to mTOR distally from the kinase active site, yet causes a global conformational change that allosterically realigns active-site residues, accelerating catalysis."].
- Low intrinsic GTPase activity, accelerated by TSC2 [source: PMID:22819219 "Rheb, an activator of mammalian target of rapamycin (mTOR), displays low intrinsic GTPase activity favoring the biologically activated, GTP-bound state."].
- Lysosomal pool [source: PMID:24529379 "We demonstrate that insulin stimulates acute dissociation of the TSC complex from the lysosomal surface, where subpopulations of Rheb and mTORC1 reside."]; Golgi, ER and cytosolic (PDE6D-bound) pools kept as non-core.

Decisions worth a second look:
- Protein kinase activator activity (IDA) MODIFY to protein serine/threonine kinase activator activity.
- Plasma membrane IBA (Ras-family node PTN000631348) kept as non-core with doubt in the reason; tree not readable.
- Spliceosomal complex (Compara IEA) and regulation of cell cycle (Reactome R-HSA-380972, not cached; reactome.org
  blocked) marked over-annotated; exosome rows marked over-annotated.
- PMID:12172553 abstract does not name RHEB; the IDA row is accepted, deferring to the curator's full-text reading.
- TOR signaling regulation rows TOO_GENERAL beside accepted positive regulation of TORC1 signaling.

Limits: no deep-research file; PANTHER data and reactome.org blocked; Reactome R-HSA-165195 and R-HSA-380972 not
cached, so their titles stay TODO.
