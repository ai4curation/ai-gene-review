# Human MAPK11 (Q15759) review notes

Reviewed 2026-12-23 in the inflammasome/pyroptosis batch; MAPK11 is p38beta, the effector kinase in the human NLRP1
ribotoxic-stress GO-CAM (`62e3212700001956`) and a p38MAPK-cascade node in the NOD1/NOD2 models
(`641ce4dc00000214`, `641ce4dc00000050`). No provider deep-research file existed. PANTHER is unreachable, so no
`MAPK11-phylo.yaml` and no PAINT node placement is asserted; no IBA row is overruled. The paralog review
`genes/human/MAPK14` (COMPLETE, at HEAD) was read for consistency - it accepts the same kinase-activity and
nucleus rows and ACCEPTs the same PMID:35857590 evidence for p38alpha.

## Evidence that separates p38beta from p38alpha

UniProt says outright that "MAPK11 functions are mostly redundant with those of MAPK14", and most pharmacology
cannot tell them apart, so the review leans on the few isoform-resolved results:

- **MKK6 preference and ATF2.** [source: PMID:8663524 "most notably in the preferred activation of p38beta by MAP kinase kinase 6 (MKK6)"]; ATF2-dependent gene expression is enhanced ~20-fold more by p38beta than by p38alpha.
- **MEF2A/MEF2C.** Preferentially phosphorylated by p38alpha and p38beta2 among MAP kinases [PMID:10330143].
- **NLRP1.** [source: PMID:35857590 "Both p38α and p38β could phosphorylate recombinant NLRP1DR, including residues within the ZAKα motifs"]; the p38alpha+beta double knockout gives a significant but incomplete drop in IL-1beta after UVB
  and anisomycin, and p38 inhibitors only modestly affect NLRP1DR hyperphosphorylation - ZAKalpha initiates, p38
  amplifies.
- **Erythroid differentiation (the NOT row).** [source: PMID:23483889 "p38α, promoted erythroid differentiation, whereas p38β did not play a role"] - ACCEPTed as a negation, and no positive row proposed.
- **Dengue/galectin-9 rows** (GO:0010628, GO:0032735, GO:0098586) rest on a pan-p38 blockade, so they are
  KEEP_AS_NON_CORE and the reference is marked DISPUTED for the isoform assignment, not for the biology.

## The one NEW row: GO:1904784, acts_upstream_of_or_within

- **Participation:** p38beta phosphorylates the NLRP1 disordered linker itself; it does not build the complex, hence
  the upstream qualifier rather than `involved_in`.
- **Comparator check** (QuickGO, queried by term id so a positive is returned - 18 hits, read 2026-12-23): mouse
  Map3k20, Map2k3, Map2k6 and Mapk14 all carry GO:1904784 with `acts_upstream_of_or_within` by MGI orthology
  transfer from human, and NLRP1 itself carries it `involved_in`. **Mouse Mapk11 carries it too, transferred from
  human**, yet the current human Q15759 GOA release has no such row - the human row the mouse annotation
  presupposes is missing. Raised as a `suggested_questions` entry as well.

## Action pattern

ACCEPT: GO:0004674, GO:0004707, GO:0106310, ATP binding, nucleus, nucleoplasm (x12), cytosol, p38MAPK cascade,
both stress-cascade terms, cellular response to interleukin-1, cellular response to UV-B, and the GO:0045648 NOT
row. TOO_GENERAL: cytoplasm (x2 - cytosol is asserted `is_active_in` and `located_in`, and both rows are
propagations, so neither is a MODIFY), MAPK cascade, intracellular signal transduction. KEEP_AS_NON_CORE:
osteoblast differentiation and bone development (mouse-derived), muscle cell differentiation, senescence, and the
three dengue rows. REMOVE: all 24 bare GO:0005515 rows, each naming its partner; fifteen come from one
neurodegeneration interactome survey (PMID:32814053), and UniProt's curated SUBUNIT block lists only HDAC3 and
DUSP16.

## Validation

`just validate human MAPK11` passes; `quote_check`: 303 quotes verified, 0 not found. PMID:35512704 was
materialised from HEAD for its title (the pipeline had left `TODO: Fetch title`). The 18 Reactome reference titles were
filled from the cached entries at HEAD (`display_name`); `reactome/` itself is not materialised in this sparse
checkout, so no Reactome text is quoted.
