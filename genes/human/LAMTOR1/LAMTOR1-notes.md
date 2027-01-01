# LAMTOR1 review notes

## 2026-12-23 review (AI, mTORC1 pathway batch)

Sources read:
- `LAMTOR1-uniprot.txt` (Q6IAA8): function, subunit, subcellular location, PTM (myristoylation, palmitoylation,
  ubiquitination).
- Cached publications: every PMID cited in the GOA rows, plus PMID:30181260 and PMID:31601708 (HEAD only,
  copied in for validation). Read in most depth: PMID:20381137, PMID:20544018, PMID:22980980, PMID:28935770,
  PMID:29107538, PMID:29123114, PMID:29158492, PMID:29285400, PMID:31001086, PMID:32686708, PMID:36103527.
- Quotes are checked against the publication cache at HEAD. Some papers had newer full-text fetches in the
  working tree during the review; quotes were restricted to the HEAD text, and each reference's review_notes
  records whether HEAD holds full text or the abstract only.
- Related reviews at HEAD checked for consistency: RRAGA, RRAGC (lysosomal membrane accepted; Ragulator as tether).
- No PubMed searches were run; the cached set covered the GOA references and the GEF controversy.

Key findings:
- Core: lipid-anchored scaffold of Ragulator [source: PMID:29158492 "In the structure, p18 wraps around the three pairs of roadblock heterodimers to tandemly assemble them onto lysosomes."], [source: PMID:29285400 "The N-terminal region of Lamtor1 contains myristoylation and palmitoylation sites, which anchors the Ragulator complex to the lysosomal membrane"].
- Required for amino acid recruitment and activation of mTORC1 [source: PMID:20381137 "in cells lacking p14 or p18 or in HEK-293T cells with p14, p18, or MP1 knockdowns, amino acids failed to induce lysosomal recruitment of mTOR"].
- Ragulator GEF activity is contested: reported toward RagA/B [PMID:22980980] and as GTP release from RagC
  [source: PMID:30181260 "Ragulator triggers GTP release from RagC, thus resolving the locked inactivated state of the Rag GTPases."], but [source: PMID:29123114 "These results together indicate that the Ragulator complex alone does not function as a GEF for the Rag GTPases."]. GEF contributes_to rows kept as non-core.
- Cholesterol homeostasis and late endosome dynamics [PMID:20544018] kept as non-core.

Decisions worth a second look:
- Protein localization to membrane and intracellular protein localization rows made TOO_GENERAL, with a NEW row
  GO:1903778 protein localization to vacuolar membrane (lysosomal membrane is under vacuolar membrane in GO).
- GO:1990877 FNIP-folliculin RagC/D GAP (IDA, PMID:36103527) marked over-annotated with a source defect: the term is
  the FLCN-FNIP heterodimer, and Ragulator is the scaffold it docks on.
- Positive regulation of TOR signaling rows TOO_GENERAL beside accepted positive regulation of TORC1 signaling.
- All 52 bare protein-binding rows removed under the policy (partners named in each summary).

Limits: no deep-research file; PANTHER tree unavailable (no IBA overruled); Reactome events read from HEAD only for
titles.
