# UBE2W review notes

## 2026-12-23 review (AI, mTORC1 regulators batch, E2 set with UBE2D1 and UBE2N)

Sources read:
- `UBE2W-uniprot.txt` (Q96B02): function (N-terminal monoubiquitination of ATXN3, tau, POLR2H, CHIP; CHIP/ATXN3 misfolded-protein
  degradation; UV-specific FANCL/FANCD2; in vitro K11 chains), FANCL interaction, nuclear location, EC 2.3.2.23 and 2.3.2.25.
- Cached publications: PMID:21229326 (FANCL, nucleus, UV-specific FANCD2; full text), PMID:23560854 (N-terminal
  monoubiquitination, priming for Ubc13-UEV1; full text), PMID:23696636 (N-terminal ubiquitination of ataxin-3 and tau;
  abstract), PMID:35893676 (TRIM7; full text), PMID:20061386 (E3-free E2 survey), PMID:23509263 (Ube4b U-box; abstract),
  PMID:19111657 (UBE2T-FANCL; abstract only, UniProt cites it for UBE2W), PMID:35927303 (OTUB1-Raptor; abstract only,
  no PMC full text via the PubMed tool), interactome screens (PMID:19549727, 21516116, 25416956, 31515488, 32814053).
- No E2 reviews for UBE2D2, UBE2D3, UBE2L3, UBE2V1, UBE2V2 or UBE2K at HEAD; UBE2B, UBE2A, UBE2T, UBE2S, UBE2C, UBE2L6
  exist and were used for conventions (GO:0004842 MODIFY to GO:0061631 on E2 assays; E3-free linkage rows
  over-annotated; bare protein binding REMOVE).
- PANTHER and Reactome not reachable; no phylo file. No IBA row overruled.

Decisions:
- Ubiquitin conjugating enzyme activity (7) ACCEPT; ubiquitin-protein transferase activity (4) MODIFY to GO:0061631.
- Protein monoubiquitination (4), nucleus (2), nucleoplasm, ubiquitin protein ligase binding (FANCL IPI, ARBA) ACCEPT.
- Protein polyubiquitination IBA KEEP_AS_NON_CORE with the doubt recorded: UBE2W primes, UBE2N-UBE2V extends.
- Protein quality control, response to misfolded protein, proteasome-mediated catabolism (3) KEEP_AS_NON_CORE (CHIP-driven).
  The OTUB1-Raptor IDA proteasome row is kept non-core for consistency, with a full-text request.
- Cytoplasm (IC) KEEP_AS_NON_CORE (cytoplasm policy).
- K11-linked ubiquitination (E3-free only) and antiviral innate immune response (in vitro TRIM7 only) MARK_AS_OVER_ANNOTATED.
- Negative regulation of TORC1 signaling UNDECIDED: the OTUB1-Raptor abstract never mentions UBE2W; full text not obtainable.
- Protein binding (10: RNF5, MARCHF5, PSTPIP1, USHBP1, ROPN1, CCT5) REMOVE.

Shared E2 verdicts used across UBE2D1/UBE2N/UBE2W: GO:0061631 ACCEPT on every row; GO:0004842 MODIFY to GO:0061631;
protein ubiquitination TOO_GENERAL beside a specific ubiquitination process; linkage rows judged on whether the E2
dictates the linkage (UBE2N yes, UBE2D1 no, UBE2W makes single ubiquitins); E3 binding as GO:0031625 ACCEPT, bare
protein binding REMOVE; TORC1 rows from PMID:35927303 UNDECIDED.

mTORC1 link: only through the UniProt-curated OTUB1/Raptor rows, which could not be checked.

Ontology gap: GO has no process term for N-terminal (alpha-amino) ubiquitination (EC 2.3.2.25); raised as a suggested question.
