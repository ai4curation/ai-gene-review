# crb review notes

## Session 1 (2026-10-28)

- Fetched with `just fetch-gene DROME crb`; UniProt P10040 (CRB_DROME, FlyBase FBgn0259685, GeneID 42896). 112 GOA rows.
- No deep-research provider available; manual synthesis written to `crb-deep-research-manual.md`.
- Key paper PMID:22105348 (Pocha et al. 2011) read in full: Crb complex co-IPs MyoV, Crb stabilizes MyoV
  against proteasomal degradation and is needed for Rh1 transport to the rhabdomere; Crb itself sits on the
  stalk membrane [source: PMID:22105348 "Crb still localizes to the stalk membrane in MyoV mutant tissue"]. In S2R+ cells
  Crb recruits MyoV-GFP to the plasma membrane without Sdt [source: PMID:22105348 "upon coexpression with Crb, MyoV-GFP is recruited to the plasma membrane, where it colocalizes with Crb"].

### Curation decisions worth flagging

- `GO:0032391 photoreceptor connecting cilium` (IDA, PMID:32579558, UniProt): Drosophila rhabdomeric photoreceptors
  have no connecting cilium; the paper shows Crb on the stalk membrane. Modified to apical plasma membrane and a
  source defect (WRONG_TERM, UniProt) recorded.
- `GO:0005112 Notch binding` IBA: the PAINT node's donors are Notch ligands (Dl, Ser, Jag, Dll); no Drosophila Crb
  Notch-binding evidence in cached literature. Marked over-annotated.
- `GO:0035002` IGI PMID:21945316 lists crb itself (FBgn0259685) as the WITH partner; probably should be wurst.
  Recorded as a WRONG_WITH_FROM source defect (SUSPECTED, abstract only).
- Overexpression-only rows from PMID:28263180 (apical constriction, apicomedial actomyosin) marked over-annotated.
- No GO term exists for the photoreceptor stalk membrane; rhabdomere rows kept as non-core.
- Core MF chosen as protein-macromolecule adaptor activity (GO:0030674): the short tail links Sdt/Patj, aPKC,
  Moesin/beta-H spectrin and Expanded to the apical membrane. No NEW rows proposed.

## 2026-12-26 audit of REMOVE and over-annotated calls

- `GO:0005112 Notch binding`: the statement above that there is no Drosophila evidence is out of date. A direct
  interaction is reported in [source: PMID:27899511 "prevents Notch endocytosis in developing wings through direct interaction between the two proteins"].
  Abstract only, so the binding assay was not checked. Now KEEP_AS_NON_CORE.
- `GO:0005634 nucleus` (HDA, PMID:26896675): the call belongs to Dr. Supplementary file 3 gives FBgn0259685 for both
  fTRG 137 (crb, apical in follicle cells) and fTRG 85 (Dr, nuclear); supplementary file 2 lists fTRG 85 as the Dr
  fosmid. Dr is FBgn0000492. REMOVE, with a source defect asking FlyBase to move the row.
- Apical constriction and apicomedial actomyosin are no longer overexpression-only
  [source: PMID:21172808 "is required for tracheal cell apical constriction and for organising an actomyosin complex"]. Now KEEP_AS_NON_CORE.
- Broad ARBA parents of kept terms are now TOO_GENERAL.
- The three supplementary rows behind the nucleus REMOVE, transcribed with cells separated by a bar (PMID:26896675):
  - Supplementary file 3, row 12: `85 | FBgn0259685 | Dr | germ cells and epithelial cells | nuclear`
  - Supplementary file 3, row 19: `137 | FBgn0259685 | crb | germ cells and epithelial cells | oocyte enriched / apical in follicle cells`
  - Supplementary file 2, row 47: line 85, gene Dr, clone `FlyFos019265(pRedFlp-Hgr)(Dr[33176]::2XTY1-SGFP-V5-preTEV-BLRP-3XFLAG)dFRT`
