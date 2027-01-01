# MMP10 (P09238, stromelysin-2) research notes

## Summary

MMP10 is a secreted M10A matrix metalloproteinase (signal peptide 1-17, propeptide 18-98 with
cysteine-switch motif, zinc-dependent catalytic domain, four hemopexin repeats). Its closest
paralog is MMP3 (stromelysin-1). GOA (2026) carries only TAS, IBA and IEA rows for the human
protein, but there is a substantial body of direct biochemistry on human MMP10 that GOA has not
captured.

## Key primary literature (human protein unless stated)

- PMID:2844164 (Muller 1988, cloning). Identifies a stromelysin-2 transcript in human tumours;
  sequence-level argument only [source: PMID:2844164 "A comparison of the cDNA-derived amino acid sequences of stromelysin-2 and pump-1 with the known sequences of stromelysin and collagenase reveals significant similarities, with conservation of sequence motifs believed to have functional importance in metalloproteinase action."]. Source of the PINC TAS rows.
- PMID:2548603 (Nicholson 1989). Recombinant human stromelysin-2 from COS cells is an active,
  metalloproteinase-inhibitor-sensitive enzyme that degrades collagens III, IV, V, fibronectin
  and gelatins, and activates procollagenase in vitro [source: PMID:2548603 "This system has allowed us to prepare transin and stromelysin 2 as active proteinases that are inhibited by inhibitors of metalloproteinases."] [source: PMID:2548603 "both transin and stromelysin 2 are capable of activating procollagenase in vitro."]. Direct evidence for GO:0004222, ECM disassembly, zymogen activation.
- PMID:9578462 (Nakamura 1998). ProMMP-10 purified from culture media of human OSC-20 cells
  (secreted); APMA activation; MMP-10 activates proMMP-9 (Arg87-Phe88 cleavage) and proMMP-7, not
  proMMP-2 or proMMP-3 [source: PMID:9578462 "ProMMP-9 (progelatinase B) is activated by MMP-10 to its full activity"] [source: PMID:9578462 "MMP-10 also activates proMMP-7 (promatrilysin) up to about 60% of the full activity"].
- PMID:8631328 (Knauper 1996). Active stromelysin-2 activates neutrophil procollagenase (MMP-8)
  by cleaving Gly78-Phe79 [source: PMID:8631328 "Neutrophil procollagenase (MMP-8) was efficiently activated by incubation with active stromelysin 2 (MMP-10)."]. PMID:7978810 is the meeting abstract version
  (no abstract text).
- PMID:15870107 (Saunders 2005). In human endothelial capillary tube cultures, proMMP-10 is
  induced, activated by serine proteases, and MMP-10 activates MMP-1; siRNA to MMP-10 delays tube
  regression [source: PMID:15870107 "ECs expressing increased levels of MMP-10 activated MMP-1 to a greater degree than control ECs."].
- PMID:1649600 (Murphy 1991). Quantitative comparison: stromelysins degrade proteoglycan and
  native type IV collagen; poor elastases [source: PMID:1649600 "The gelatinases and PUMP were markedly more active in the degradation of elastin than were the stromelysins."]. Basis of the Reactome elastin and
  collagen IV reactions.
- PMID:7694569 (Nguyen 1993). Recombinant human stromelysin-2 degrades aggrecan and cleaves link
  protein at His16-Ile17 and Leu25-Leu26.
- PMID:1874716 (Fosang 1991). Recombinant human stromelysins (1 and 2) cleave the aggrecan
  G1-G2 interglobular domain (pig substrate).
- PMID:15371548 (Krampert 2004). Stromelysin-2 degrades laminin-5 in vitro; mouse K14
  transgenic of active MMP10 disturbs wound epithelium organisation (mouse in vivo).
- PMID:15095982 (Bertini 2004). Crystal structure of the human MMP-10 catalytic domain at 2.1 A
  (abstract only cached). UniProt's catalytic activity, active site, Zn and Ca cofactor
  statements cite this paper (ECO:0000269).
- PMID:22427646, PMID:24073280 (Batra 2012, 2013). Human MMP-10 catalytic domain is inhibited by
  TIMP-1 (Ki 1.1 nM) and TIMP-2 (Ki 5.8 nM); crystal structures of both complexes.
- PMID:24281761 (Schlage 2014, abstract only). TAILS degradomics of MMP10 in fibroblast
  secretomes: ADAMTSL1 direct substrate, PDGFRA shedding, sequential type I collagen processing.
- PMID:26475864 (Schlage 2015, full text). Recombinant human MMP10 on mouse keratinocyte
  secretomes; validated direct substrates ITGA6, CYR61 (CCN1), DMKN; P1 glutamate preference with
  kcat/Km 4471 M-1 s-1 for a PAE-LVA peptide; direct activating processing of proMMP9
  (supplemental fig.). In vivo DMKN processing in K14-MMP10 mouse epidermis.
- PMID:9662124 (Bord 1998). In human developing bone SL-2 (MMP10) is cell-associated and active
  (in situ zymography), unlike SL-1 (MMP3), which sits in the matrix as latent proenzyme
  [source: PMID:9662124 "SL-2 showed intense cell-associated staining at sites of resorption in areas of endochondral ossification"]. Relevant to the extracellular matrix CC rows.
- PMID:22104553 (Orbe 2011). MMP-10 enhances tPA-induced fibrinolysis in vitro via TAFI
  inactivation; mouse Mmp10-/- stroke models; recombinant human MMP-10 rescues. Abstract only;
  positive regulation of fibrinolysis is plausible but indirect (inactivation of TAFI) and not
  annotated here (left as a suggested question).

Mouse knockout literature (via the Affinage record; not re-read here): Mmp10-/- macrophage
migration, M1/M2 balance, wound collagenolysis via MMP-8/-13 expression, colitis, muscle
regeneration, fracture healing (proMMP-9 processing in macrophages). These are context for
non-core process roles and were not used for new annotations.

## Annotation verdicts

- GO:0004222 metalloendopeptidase activity (IBA, IEA, TAS x6): ACCEPT. Core. Human biochemistry
  (2548603, 9578462, 26475864) is experimental support GOA lacks; a curator could add IDA.
- GO:0008237 metallopeptidase activity (IEA InterPro): ACCEPT (row's evidence stops at the
  family-level term; respectably specific, so not TOO_GENERAL per 2026-11-14 ruling).
- GO:0004252 serine-type endopeptidase activity (TAS Reactome x2): REMOVE. Wrong catalytic class
  (EC 3.4.24 vs 3.4.21). Same defect already recorded on MMP1/MMP3/MMP7 drafts. Source defect to
  Reactome, REPOINT to GO:0004222. [Superseded in part: MMP1 is the substrate of R-HSA-1592297, not a
  co-annotated catalyst; see Independent review fixes.]
- GO:0008270 zinc ion binding (IEA, TAS): KEEP_AS_NON_CORE (catalytic/structural cofactor;
  UniProt cofactor note "Binds 2 Zn(2+) ions per subunit" with ECO:0000269 PubMed:15095982).
- GO:0006508 proteolysis (IEA, TAS): TOO_GENERAL; entailed by metalloendopeptidase activity and
  by the NEW zymogen activation row. [Superseded: entailment now rests on zymogen activation alone;
  see Independent review fixes.]
- GO:0022617 ECM disassembly (TAS Reactome x2): ACCEPT, core BP.
- GO:0030198 ECM organization (IBA): ACCEPT (true; parent of disassembly; core_functions lists
  only the descendant).
- GO:0030574 collagen catabolic process (IBA, TAS): KEEP_AS_NON_CORE. MMP10 degrades gelatins
  and weakly native collagens III/IV/V and activates the collagenases proMMP-1/-8, but it is not a
  fibrillar collagenase. Same treatment as the MMP7 draft.
- GO:0005576 extracellular region (IEA, TAS x10): ACCEPT; secreted (purified from culture media).
  GO:0005615 extracellular space would have been the natural refinement, but it is obsolete in
  current GO (checked in OLS), so no NEW row.
- GO:0031012 extracellular matrix (IEA, TAS): KEEP_AS_NON_CORE. MMP10 acts on matrix substrates
  but there is no direct evidence of MMP10 being retained in the matrix; in human bone it is
  cell-associated, unlike matrix-bound MMP3.
- NEW GO:0031638 zymogen activation (IDA, PMID:9578462). Comparator check: GO:0031638 is
  annotated to the activating proteases (MMP14 IDA PMID:20666777, C1R, F12, KLKB1, CFD, MASP1),
  not their substrates, so the convention fits MMP10 as the activator. QuickGO query by term id
  returned 104 human hits, so the query can return positives.

## Affinage record assessment

Largely accurate narrative, mostly mouse knockout biology presented without species labels.
Defects: (1) mechanism profile grounds MF to GO:0016740 transferase activity, which is wrong for
a metalloendopeptidase; (2) PMID:34173256 appears twice with different years (2021 and 2022;
published 2021); (3) PMID:28379489 dated 2018 (published 2017); (4) omits the human
biochemistry (Nicholson 1989, Nakamura 1998, Knauper 1996, Bertini 2004, Schlage 2014/2015)
on which the MF and zymogen-activation annotations rest; (5) "autocatalytically activatable"
rests on a murine paper (PMID:9427548).

## Open questions

- Should GO record MMP10's profibrinolytic TAFI-inactivating activity (positive regulation of
  fibrinolysis)? Evidence is abstract-level and partly mouse.
- Is MMP10 ever matrix-retained (hemopexin-domain binding) or cell-surface bound in vivo?
- Reactome serine-type rows: need to confirm whether the catalyst sets mix MMPs with serine
  proteases (reactome.org unreachable here). [Superseded: answered from QuickGO and the local
  Reactome cache; see Independent review fixes.]

## Independent review fixes

- Serine-type endopeptidase activity (GO:0004252, TAS Reactome x2): still REMOVE with a CONFIRMED
  WRONG_TERM defect. QuickGO by reference (2026-12-13): R-HSA-1566962 carries GO:0004252 on ELANE,
  MMP2, MMP3, MMP7, MMP9, MMP10 and MMP12; R-HSA-1592297 carries it on MMP2, MMP3, MMP7, MMP10 and
  MMP11, with MMP1 the substrate (extracellular region only). The cached summary of R-HSA-1566962
  names neutrophil elastase beside the MMPs, so the term fits ELANE only; R-HSA-1592297 has no
  serine protease at all, so the term is wrong for its whole catalyst set. The earlier claim that
  MMP1 is co-annotated, and the "mechanism not verified" wording, are removed. Both rows now quote
  the cached Reactome summaries.
- Reactome cache: R-HSA-1442490, 1474228, 1564142, 1564164, 1566962, 1592297, 1592389 and 3791149
  are cached; their summaries are quoted on the rows where they bear (metalloendopeptidase activity,
  ECM disassembly, collagen catabolic process, the serine rows). R-HSA-1602458, R-NUL-2485115 and
  R-NUL-2533858 are not cached and reactome.org is unreachable, so their titles stay TODO and the
  rows carry a caveat that the event was not read.
- Proteolysis (GO:0006508, TOO_GENERAL): entailment now rests on zymogen activation (GO:0031638
  is_a protein processing is_a proteolysis, checked in OLS), not on the metalloendopeptidase rows
  (cross-aspect).

## Review bot fixes (PR 8534)

- Finding 1 (GO:0005615 said to be live; MODIFY the GO:0005576 rows): **declined**. GO:0005615
  extracellular space is obsolete. Checked 2026-12-16 in OLS (label "obsolete extracellular space",
  isObsolete true) and QuickGO ("obsoleted because it represents the same concept as extracellular
  region; GO:0005576"); the repo's frozen GO 2026-03-25 sentinels
  (`src/ai_gene_review/bioreason_ontology.py`) and `genes/human/ANG/ANG-goa.tsv` agree. The
  `cache/go/terms.csv` row (retrieved 2026-05-08) still carries the live label and is stale, which
  is presumably where the finding came from. A MODIFY to GO:0005615 would propose an obsolete term,
  so all ten GO:0005576 rows stay ACCEPT and core_functions keeps GO:0005576. The only change is
  wording: the reasons no longer call GO:0005615 "more specific", since GO retired it as the same
  concept as GO:0005576. The earlier note above ("obsolete in current GO (checked in OLS)") stands.
- Finding 5 (TODO titles): R-HSA-1602458, R-NUL-2485115 and R-NUL-2533858 have no
  `reactome/<id>.md` entry and no other review in the corpus gives a title, so the titles stay TODO.
