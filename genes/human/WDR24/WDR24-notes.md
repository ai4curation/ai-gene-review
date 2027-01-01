# WDR24 review notes

## 2026-12-23 review (AI, mTORC1 regulators batch)

Sources read:
- `WDR24-uniprot.txt` (Q96S15): function, catalytic activity, activity regulation, subunit, location, PTM and the
  CAUTION on GATOR2 E3 activity.
- Cached publications: PMID:23723238 (GATOR), PMID:35831510 (GATOR2 cryo-EM, full text; new cache file),
  PMID:36528027 (GATOR2 RING domains, abstract in HEAD copy), PMID:36732624 (AMPK-WDR24 S155, full text),
  PMID:27166823 (fly Wdr24, lysosome/autophagy, full text), PMID:36577058 (Wdr59, new cache file),
  PMID:31915252 (Sestrin2-GATOR2-mTORC2-AKT), PMID:25263562, PMID:26449471, PMID:26586190, PMID:26972053
  (Sestrin/CASTOR sensors), PMID:28199306, PMID:28199315, PMID:16189514 and PMID:25416956 (Y2H screens).
- Reactome R-HSA-9639287, R-HSA-9640237, R-HSA-9657619 (titles filled from HEAD cache).
- No PubMed searches beyond the cached set; no deep-research file. No related GATOR2 reviews (MIOS, SEH1L, WDR59)
  exist at HEAD to align with.

Key findings:
- Core: GATOR2 subunit needed for amino acids to activate mTORC1 [source: PMID:23723238 "inhibition of GATOR2 subunits (Mios, WDR24, WDR59, Seh1L, and Sec13) suppresses mTORC1 signaling"]; two WDR24 copies in the GATOR2 scaffold
  [PMID:35831510].
- E3 ligase activity disputed: PMID:36528027 reports WDR24 RING/UBE2D3 K6-ubiquitination of NPRL2 (and calls purified
  activity weak); PMID:35831510 "strongly argue against GATOR2-catalyzed ubiquitin transfer playing a role in mTORC1
  activation". All E3/ubiquitination rows (2 IDA, EC IEA, K6 IDA, UniPathway IEA) MARK_AS_OVER_ANNOTATED under the
  measured-activity rule; E3 activity left out of core_functions.
- AMPK phosphorylation of S155 links glucose to GATOR2 [PMID:36732624].
- TORC1-independent lysosome acidification/autophagic flux [PMID:27166823]: regulation of autophagy MODIFY to
  positive regulation of macroautophagy (non-core).

Decisions:
- 18 protein binding rows REMOVE (partners SESN2, SESN3, MIOS, WDR59, CASTOR1, SZT2, APPBP2).
- Negative regulation of TORC1 signalling (NAS, PMID:23723238) MODIFY to positive (sign error; the paper shows GATOR2
  is a positive regulator).
- Vacuolar membrane IBA TOO_GENERAL (lysosomal membrane accepted), as for NPRL2.

Leads not filed:
- GOA IDA ubiquitin protein ligase activity and UniProt EC evidence cite PMID:36732624, whose cached full text never
  mentions ubiquitination; possibly extended data. Recorded as a query only.
- PMID:28199306's lysosome evidence for GATOR2 is in the full text (newer cache); quotes here use the UniProt
  location line and PMID:28199315 so they hold against the HEAD abstract copy.

Limits: PANTHER tree unavailable; PMID:36528027 full text not in HEAD copy.
