# EIF4EBP1 review notes

## 2026-12-23 review (AI, mTORC1 pathway batch)

Sources read:
- `EIF4EBP1-uniprot.txt` (Q13541): function, subunit, location, domain (TOS motif), PTM, motif features.
- Cached publications: every PMID cited in the GOA rows (titles only for most of the protein-binding sources).
  Read in most depth: PMID:9453748, PMID:22578813, PMID:12150926, PMID:14673156, PMID:17368478, PMID:20880835,
  PMID:23814182, PMID:22684010.
- Quotes are checked against the publication cache at HEAD. Some papers had newer full-text fetches in the
  working tree during the review; quotes were restricted to the HEAD text, and each reference's review_notes
  records whether HEAD holds full text or the abstract only.
- Related review at HEAD: EIF4E (G1/S row kept non-core; cytosol accepted; cytoplasm TOO_GENERAL).
- No PubMed searches were run.

Key findings:
- Core: translation repressor that binds eIF4E [source: PMID:9453748 "A peptide with the sequence of 4E-BP1 residues 49-68 was sufficient to bind eIF4E and to inhibit translation in reticulocyte lysate."]; stabilized 4E-BP1 represses global
  translation [source: PMID:22578813 "The overexpression of 4E-BP1-K57R in control cells inhibited global translation by ~19%"].
- mTORC1 recruits it through Raptor and the TOS motif [PMID:12150926].

Decisions worth a second look:
- GO:0045931 positive regulation of mitotic cell cycle (IMP, PMID:14673156) MODIFY to GO:0045930 negative regulation
  of mitotic cell cycle: the abstract shows mTOR-insensitive (active) 4E-BP1 blocks G1 progression [source: PMID:14673156 "overexpression of mTOR-insensitive 4E-BP1 isoforms that block eIF4E activity inhibit G(1)-phase progression"].
- Translation initiation factor binding (EXP and the 4EHP IPI) MODIFY to eukaryotic initiation factor 4E binding.
- TOR signaling rows kept as non-core (4E-BP1 is the regulated output, its own activity is translational repression).
- All 46 bare protein-binding rows removed; eIF4E partners are covered by the eIF4E binding rows.

Limits: no deep-research file; PANTHER tree unavailable; most papers abstract-only.
