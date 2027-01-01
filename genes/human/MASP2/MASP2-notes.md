# MASP2 (human, UniProt O00187) — review notes

Curation journal for `MASP2-ai-review.yaml`. Status DRAFT. Reviewed 2026-12-22. All 52 GOA rows reviewed;
rows sharing a term share a verdict. One NEW row (zymogen activation). No GOA row carries an isoform id; the
gene also makes MAp19 (sMAP, O00187-2), which has no protease domain.

## What the gene is

- MASP-2 is the lectin pathway protease that cleaves C4 and C2 [source: PMID:12538697 "MASP-2 cleaved C2 and C4 at high rates."] [source: PMID:10946292 "Isolated MASP-1 and MASP-2 exhibited proteolytic activities against C3 and C4, respectively. C2 was activated by both MASPs."].
- It recognises C4 through a CCP exosite [source: PMID:22949645 "In MASP-2, an exosite located within the CCP domains recognizes the C4 C345C domain 60 Å from the scissile bond."].
- In serum it is activated by MASP-1 [source: PMID:22691502 "In normal human serum, MASP-2 activation strictly depends on MASP-1. MASP-1 activates MASP-2"] and is itself essential for the pathway [source: PMID:22511776 "In accordance with the key role of MASP-2, the MASP-2 inhibitor completely blocks the lectin pathway activation."].
- Binds MBL and L-ficolin Ca2+-dependently through CUB1-EGF(-CUB2) [source: PMID:12421953 "Binding was Ca(2+) dependent and was only partly sensitive to EDTA for MASP-1, MASP-2, and MASP-2 CUB1-EGF-CUB2."] (PMID:11290788).
- Inhibited by C1 inhibitor and TFPI [PMID:10946292; PMID:25359215].

## Sources read

- `MASP2-uniprot.txt`: FUNCTION (incl. B-chain C2/C4 cleavage), CATALYTIC ACTIVITY, SUBUNIT, SUBCELLULAR
  LOCATION (secreted; recruited to pathogen surfaces), PTM (cleavage after Arg-444 by MASP1), DISEASE.
- `publications/PMID_*.md` for all 19 GOA PMIDs; all were already in the working tree. Full text cached only for
  PMID:22691502, 23533145 and 28742139; the rest are abstract-only.
- Reactome cached entries R-HSA-166721, 166726, 166753, 166792, 9758529, 9957161 (titles filled from
  `display_name`). R-HSA-2855054, 2855077, 2855125 and 8852509 are not cached at HEAD and reactome.org is
  blocked; their titles stay placeholders. All Reactome rows are extracellular-region rows.
- QuickGO: definitions of GO:0001855, GO:0031638, GO:0006956; ancestors of GO:0001867 (not under proteolysis,
  hence the NEW zymogen activation row so that proteolysis can be marked too general).

## PubMed searches (MCP)

- `MASP-2 prothrombin cleavage` → 4 hits (34924021, 28845386, 36126499, 20002787); none cached, none quoted. The
  prothrombin activity (UniProt, PMID:39924859) has no GOA row; raised as a question only.

## Decisions

- Lectin pathway (9 rows) and serine-type endopeptidase activity (7 rows): ACCEPT; core.
- Peptidase activity (2 IDA): MODIFY → GO:0004252 (protein-substrate cleavage, C1-inhibitor-sensitive).
- Calcium-dependent protein binding (2 IPI + ARBA): ACCEPT; lectin binding assembles the initiation complex.
- C4b binding (IDA, structure): KEEP_AS_NON_CORE; substrate recognition exosite serving the endopeptidase.
- Calcium ion binding (InterPro): KEEP_AS_NON_CORE (structural).
- Bare protein binding (8 IPI): REMOVE per policy; partners SERPING1 (x3, inhibitor), MBL2 (x2), FCN3, C4
  (substrate), COLEC11.
- Extracellular region (14 rows): ACCEPT. Exosome HDA (2): KEEP_AS_NON_CORE.
- Cell surface (EXP, IEA): MODIFY → GO:0106139 symbiont cell surface (lateral), as for MASP1.
- Golgi apparatus (HPA IDA): MARK_AS_OVER_ANNOTATED; secretory transit, not residence.
- Proteolysis and complement activation (InterPro IEA): TOO_GENERAL.
- NEW zymogen activation (GO:0031638): MASP-2 activates proenzyme C2 and autoactivates; parallels MASP1 (IDA)
  and CFD.

## Limits

- No provider deep research; PANTHER data unreachable, so `just phylo` was not run and no IBA was overruled.
- Exosome supplementary tables not checked.
