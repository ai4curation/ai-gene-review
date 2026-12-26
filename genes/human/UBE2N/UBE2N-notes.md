# UBE2N review notes

## 2026-12-23 review (AI, mTORC1 regulators batch, E2 set with UBE2D1 and UBE2W)

Sources read:
- `UBE2N-uniprot.txt` (P61088): function (UBE2V1/UBE2V2 heterodimers make K63 chains; PCNA with HLTF/SHPRH; TRIM5; RNF135/RIGI;
  TRAF3IP2), OTUB1 inhibition, subunits, nucleus and cytoplasm.
- Cached publications: PMID:16129784 (Mms2 vs Uev1A division of labour; full text), PMID:17349954 (HR, resection, BRCA1;
  abstract), PMID:11057907 (TRAF6-Ubc13/Uev1A-IKK), PMID:11473255 (Mms2-Ubc13 structure), PMID:10089880 (yeast Mms2/Ubc13),
  PMID:16307917 (CHIP), PMID:21512573 (TRIM5; full text), PMID:19203578 (RNF168), PMID:18316726, 17108083, 18719106
  (HLTF/SHPRH/PCNA), PMID:15125833 (BCL10-MALT1-TRAF6), PMID:16122702 (ISGylation), PMID:25936802 (RNF152-RagA K63; abstract
  does not name the E2), PMID:31006531 (RIPLET; UniProt cites it for UBE2N), PMID:18410486 (MARCH7), PMID:22797923 (ZNRF1/2),
  PMID:35893676 (TRIM7), PMID:22681889 (mRNA interactome), exosome proteomes, PMID:35927303 (OTUB1-Raptor; abstract only).
- Reactome titles from cached entries at HEAD; Reactome rows not quoted. PANTHER not reachable; no IBA row overruled.

Decisions:
- Ubiquitin conjugating enzyme activity (6), K63-linked ubiquitination (7), UBC13-MMS2 complex (4), DNA damage tolerance (2),
  HR (IMP), positive regulation of canonical NF-kappaB (IMP), nucleus (4), nucleoplasm (25), cytosol (32), MARCH7 E3 binding ACCEPT.
- MODIFY: ubiquitin-protein transferase activity (3) to GO:0061631; ubiquitin binding (ubiquitin-agarose capture is a
  thioester) to GO:0061631; positive regulation of protein K63-linked ubiquitination (2) to GO:0070534; positive regulation of
  intracellular signal transduction to GO:0043123.
- TOO_GENERAL: polyubiquitination (2), protein ubiquitination (2), ubiquitin conjugating enzyme complex, protein-containing complex.
- KEEP_AS_NON_CORE: ubiquitin ligase complex (CHIP), DSB processing, fibrillar centre, regulation/positive regulation of
  (DSB) repair (3), TCR signalling, antiviral innate immune response, cytoplasm (5, consistency with the IC is_active_in row).
- MARK_AS_OVER_ANNOTATED: RNA binding (HDA), exosome (2 HDA), protein monoubiquitination (IMP; the heterodimer does not
  monoubiquitinate), ubiquitin-protein transferase activator activity (IMP; E2 is the catalytic partner, BRCA1 effect indirect).
- UNDECIDED: proteasome-mediated catabolism and negative regulation of TORC1 signaling from PMID:35927303.
- Protein binding (55: UBE2V1/V2, E3s, OTUB1, BCL10, RHNO1, Shigella OspI) REMOVE.

mTORC1 links: RNF152 K63-ubiquitinates RagA to recruit GATOR1 (IMP row accepted, E2 not named in the cached abstract);
the OTUB1-Raptor rows could not be checked.
