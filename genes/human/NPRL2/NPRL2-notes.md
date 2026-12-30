# NPRL2 review notes

## 2026-12-23 review (AI, mTORC1 regulators batch)

Sources read:
- `NPRL2-uniprot.txt` (Q8WTW4): function, subunit, subcellular location, PTM, disease sections.
- Cached publications: PMID:23723238 (GATOR discovery), PMID:29590090 (GATOR1 cryo-EM),
  PMID:30651352 (Arg-78 arginine finger; abstract only), PMID:35338845 (GATOR1-Rag-Ragulator cryo-EM),
  PMID:28199306 (KICSTOR), PMID:28199315 (SZT2/SOG), PMID:25263562 (Sestrins/GATOR2),
  PMID:19521502 (yeast Npr2/Npr3 screen, human NPRL2-NPRL3 co-IP), PMID:18616680 (PDK1),
  PMID:36528027 (GATOR2 RING domains ubiquitinate NPRL2), PMID:38006878 (PRMT1 methylates NPRL2),
  PMID:27173016 (epilepsy; abstract only, HEAD copy), interactome screens PMID:28514442, PMID:33961781,
  PMID:40205054.
- Reactome events R-HSA-9639287, R-HSA-9640237, R-HSA-9640254, R-HSA-9657619 read from HEAD (titles filled).
- Consistency: DEPDC5 review at HEAD (same GATOR1 rows accepted; lysosomal membrane, GATOR1 complex,
  TORC1 and starvation rows).
- No PubMed searches were needed beyond the cached set; no deep-research file.

Key findings:
- NPRL2 Arg-78 is GATOR1's arginine finger [source: PMID:30651352 "a critical residue on Nprl2, Arg-78, is the arginine finger that carries out GATOR1's GAP function"]; core MF GTPase activator activity, in GATOR1, at the lysosomal
  membrane.
- Off-switches: GATOR2/UBE2D3 ubiquitination of NPRL2 with leucine [PMID:36528027]; PRMT1 methylation of NPRL2
  with SAM [PMID:38006878].
- PDK1 inhibition [PMID:18616680] kept as non-core (single study).

Decisions:
- Six protein binding rows (five NPRL3, one PDPK1) REMOVE under the protein-binding policy.
- Vacuolar membrane IBA marked TOO_GENERAL (lysosomal membrane accepted; the IBA claim itself is not disputed).
  PANTHER tree not readable.

Source defect noted (not filed): UniProt Q8WTW4 FUNCTION cites PubMed:27173016 (an epilepsy genetics paper) for
"NPRL2 constitutes the catalytic subunit ... inhibited by PRMT1 through methylation"; that paper does not address
catalysis or methylation. PMID:38006878 is the supporting paper.

Limits: PANTHER tree unavailable; PMID:30651352 abstract only.
