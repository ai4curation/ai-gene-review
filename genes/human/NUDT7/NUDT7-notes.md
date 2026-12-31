# NUDT7 (peroxisomal coenzyme A diphosphatase NUDT7, P0C024) — review notes

## Sources used

- `NUDT7-uniprot.txt` (P0C024), `NUDT7-goa.tsv` (34 rows: ISS 15, IEA 13, IBA 3, TAS 3; QuickGO
  confirms no experimental row for the human protein).
- `NUDT7-deep-research-affinage.md` (unchecked leads; all PMIDs re-read).
- QuickGO annotations of mouse Nudt7 (Q99P30), which is the source of every ISS row.
- Europe PMC abstracts and open full text (PMC6556873 for the human enzyme assay; PMC7337524 for
  the decapping screen species), Consensus search, OLS/QuickGO for term ids.

## Summary of core function

Peroxisomal (PTS1-type C-terminal SRL; UniProt FT MOTIF 236..238) Nudix hydrolase of the PCD1
subfamily that cleaves the diphosphate bond of CoA and acyl-CoAs to 3',5'-ADP plus
(acyl-)4'-phosphopantetheine, with a preference for medium-chain acyl-CoAs; Mg2+/Mn2+ dependent.
Physiologically it trims the peroxisomal (acyl-)CoA pool in liver (mouse in vivo work). All
mechanistic enzymology is on mouse Nudt7; human data are limited to SGC structural/probe work.

## Human experimental evidence (thin — mostly structural/chemical-probe)

### MF

- **GO:0010945 coenzyme A diphosphatase activity** — IDA is defensible for human:
  the SGC/Weizmann covalent-probe paper expressed human NUDT7 (Methods: "Human NUDT7 (residues
  14–235) was cloned into pNIC28-Bsa4"), crystallised it and ran an acetyl-CoA hydrolysis assay
  (RapidFire MS) to measure inhibitor IC50s. Abstract-level quote:
  [source: PMID:31060360 "Combining our approach with high-throughput crystallography allowed rapid progression to potent and selective probes for two enzymes, the deubiquitinase OTUB2 and the pyrophosphatase NUDT7."]
  The organism and the substrate (acetyl-CoA) are only in the full text (PMC6556873), so a curator
  must cite the methods; acetyl-CoA is within the GO:0010945 definition ("an acyl-coenzyme A or
  its derivatives + H2O = adenosine 3',5'-bisphosphate + an acyl-4'-phosphopantetheine").
  This is an assay of activity (inhibition of turnover), not a kinetic characterisation; no
  human kcat/Km or substrate panel has been published.
- Human structures without a PubMed paper: PDB 5T3P (SGC "Crystal structure of Human Peroxisomal
  coenzyme A diphosphatase NUDT7"), PDB 5QGG/5QHH (PanDDA fragment group deposition). Consensus
  also returns an SGC Target Enabling Package (Figshare 2018, not in PubMed) reporting a catalytic
  assay on recombinant human NUDT7. Supports MF but cannot be cited as PMID.
- Weak/indirect human-cell data:
  [source: PMID:39159514 "the downregulation of nudt7 transcriptional expression triggered the reduction of Ace-CoA hydrolase activity"]
  (HepG2, PFOA/PFOS exposure; correlative, not an assay of the purified enzyme) — not sufficient alone.

### CC

- No published localisation of the **human** protein in human cells found. The peroxisome
  evidence is mouse NUDT7alpha-RFP in HeLa cells
  [source: PMID:11415433 "Transfection of HeLa cells with a vector expressing the Nudt7alpha gene fused to the C-terminus of red fluorescent protein showed that NUDT7alpha, like Pcd1p, was a peroxisomal enzyme."]
  — human cells, mouse protein → ISS for human, correctly coded as such today.
  (Human Protein Atlas subcellular data, if any, were not checked here.)

### BP

- Human loss-of-function: siRNA in human chondrocytes
  [source: PMID:30143643 "Knockdown of NUDT7 in normal human chondrocytes results in the disruption of lipid homeostasis."]
  This is a downstream phenotype (lipid accumulation, IL-1beta, apoptosis via PGAM1) with no link to
  NUDT7's own catalytic step; fails the participation test for any process term (CLAUDE.md
  "Do not add what curators deliberately declined to add"). Do not annotate a BP from it.
- No human patient loss-of-function / disease gene evidence found.

Bottom line: curation gap for MF only (one human IDA candidate, PMID:31060360 via its methods);
CC and BP for human remain ISS by necessity — a genuine knowledge gap for human localisation and
human substrate specificity.

## Non-human evidence behind the ISS rows (all from mouse Q99P30)

- [source: PMID:11415433 "NUDT7alpha is also a CoA diphosphatase of the nudix hydrolase family, and hydrolyses CoA, CoA esters and oxidized CoA with similar efficiences, yielding 3',5'-ADP and the corresponding 4'-phosphopantetheine derivative as products."]
  [source: PMID:11415433 "Activity was optimal at pH 8.0 with 5 mM Mg(2+) or Mn(2+) ions"]
  → GO:0010945, GO:0015938, GO:0046356, Mg2+ binding, peroxisome.
- [source: PMID:18799520 "Here we show that mouse NUDT7alpha mainly acts as an acyl-CoA diphosphatase, with highest activity towards medium-chain acyl-CoAs, and much lower activity with CoASH."]
  → GO:0036114 medium-chain fatty-acyl-CoA catabolic process, GO:0044580, GO:1902859; note this
  contradicts the 2001 "similar efficiencies" claim and argues CoA catabolism per se is secondary.
- [source: PMID:29378847 "Nudt19 and Nudt7 possess conserved Nudix and CoA signature sequences and specifically hydrolyze the diphosphate bond of free CoA and acyl-CoAs to form 3',5'-ADP and 4'-(acyl)phosphopantetheine."]
  → succinyl-CoA, malonyl-CoA, propionyl-CoA catabolic/metabolic (in vitro substrate panel), Mg binding.
- In vivo (mouse liver): [source: PMID:30846528 "Nudt7 overexpression did not change total CoA levels, but decreased the concentration of short-chain acyl-CoAs and choloyl-CoA in fasted livers"];
  [source: PMID:36436558 "This effect is driven by the male-specific accumulation of medium-chain dicarboxylic acyl-CoAs, which are produced from the β-oxidation of dicarboxylic fatty acids."]
- dpCoA-capped RNA (mouse protein, in vitro screen; species confirmed from full text "screen all mouse Nudix proteins"):
  [source: PMID:32432673 "we identified seven Nudix proteins-Nudt2, Nudt7, Nudt8, Nudt12, Nudt15, Nudt16 and Nudt19, to possess deCoAping activity in vitro."]
  Not in GOA; a dpCoA-cap decapping term would be non-core at most (peroxisomal enzyme vs nuclear/cytoplasmic RNA).
- NOT m7G-cap decapping and snoRNA binding: mouse IDA from PMID:21070968 (Song 2010, Nudt16/Dcp2
  paper). The abstract does not mention Nudt7; full text was not retrievable. The NOT is consistent
  with the later screen, where Nudt7 is absent from the decapping list
  [source: PMID:23353937 "six additional mouse Nudix proteins--Nudt2, Nudt3, Nudt12, Nudt15, Nudt17, and Nudt19--have varying degrees of decapping activity in vitro"].
  snoRNA binding (U8) for a peroxisomal matrix enzyme looks like an in vitro control result.

## Per-row verdicts (NUDT7-goa.tsv)

| # | Term | Ev | Action | Reason |
|---|---|---|---|---|
| 1 | GO:0010945 coenzyme A diphosphatase activity | IBA | ACCEPT | Core MF; human IDA candidate PMID:31060360 |
| 2 | GO:0015938 coenzyme A catabolic process | IBA | ACCEPT | NUDT7 performs the hydrolytic step (participation test passes) |
| 3 | GO:0005777 peroxisome (is_active_in) | IBA | ACCEPT | PTS1, mouse IDA |
| 4 | GO:0000287 magnesium ion binding | IEA | KEEP_AS_NON_CORE | Catalytic cofactor |
| 5 | GO:0005777 peroxisome | IEA | ACCEPT | As row 3 |
| 6 | GO:0005782 peroxisomal matrix | IEA | ACCEPT | PTS1 cargo; more precise than peroxisome |
| 7 | GO:0010945 coenzyme A diphosphatase activity | IEA (RHEA/EC) | ACCEPT | Correct |
| 8 | GO:0016818 hydrolase activity, acting on acid anhydrides... | IEA | KEEP_AS_NON_CORE | Redundant parent |
| 9 | GO:0030145 manganese ion binding | IEA | KEEP_AS_NON_CORE | Mn2+ supports activity (mouse) |
| 10 | GO:0030515 snoRNA binding | IEA | MARK_AS_OVER_ANNOTATED | Source abstract silent on Nudt7; not physiological for a peroxisomal enzyme |
| 11 | GO:0036114 medium-chain fatty-acyl-CoA catabolic process | IEA | ACCEPT | Preferred substrate class (PMID:18799520) |
| 12 | GO:0044580 butyryl-CoA catabolic process | IEA | KEEP_AS_NON_CORE | In vitro substrate |
| 13 | GO:1901289 succinyl-CoA catabolic process | IEA | KEEP_AS_NON_CORE | In vitro substrate; peroxisomal dicarboxylic oxidation makes it plausible |
| 14 | GO:1902858 propionyl-CoA metabolic process | IEA | KEEP_AS_NON_CORE | Redundant with row 15 |
| 15 | GO:1902859 propionyl-CoA catabolic process | IEA | KEEP_AS_NON_CORE | In vitro substrate |
| 16 | GO:2001294 malonyl-CoA catabolic process | IEA | KEEP_AS_NON_CORE | In vitro substrate |
| 17 | GO:0005777 peroxisome | ISS | ACCEPT | As row 3 |
| 18 | GO:0010945 coenzyme A diphosphatase activity | ISS | ACCEPT | As row 1 |
| 19 | NOT GO:0140933 m7G-cap mRNA hydrolase activity | ISS | ACCEPT | Consistent with two mouse screens |
| 20 | GO:0000287 magnesium ion binding | ISS | KEEP_AS_NON_CORE | As row 4 |
| 21 | GO:1901289 succinyl-CoA catabolic process | ISS | KEEP_AS_NON_CORE | As row 13 |
| 22 | GO:1902858 propionyl-CoA metabolic process | ISS | KEEP_AS_NON_CORE | As row 14 |
| 23 | GO:2001294 malonyl-CoA catabolic process | ISS | KEEP_AS_NON_CORE | As row 16 |
| 24 | GO:0010945 coenzyme A diphosphatase activity | ISS | ACCEPT | Duplicate of row 18 |
| 25 | GO:0036114 medium-chain fatty-acyl-CoA catabolic process | ISS | ACCEPT | As row 11 |
| 26 | GO:0044580 butyryl-CoA catabolic process | ISS | KEEP_AS_NON_CORE | As row 12 |
| 27 | GO:1902859 propionyl-CoA catabolic process | ISS | KEEP_AS_NON_CORE | As row 15 |
| 28 | GO:0005829 cytosol | TAS (R-HSA-9033235) | KEEP_AS_NON_CORE | PEX5-bound import intermediate; repo convention (ACOX1, AGXT, CAT...) |
| 29 | GO:0005829 cytosol | TAS (R-HSA-9033236) | KEEP_AS_NON_CORE | As row 28 |
| 30 | GO:0005782 peroxisomal matrix | TAS (R-HSA-9033235) | ACCEPT | Correct |
| 31 | GO:0030515 snoRNA binding | ISS | MARK_AS_OVER_ANNOTATED | As row 10 |
| 32 | GO:0005777 peroxisome | ISS | ACCEPT | Duplicate |
| 33 | GO:0015938 coenzyme A catabolic process | ISS | ACCEPT | As row 2 |
| 34 | GO:0046356 acetyl-CoA catabolic process | ISS | KEEP_AS_NON_CORE | Acetyl-CoA is the substrate of the human assay (PMID:31060360 methods) |

## Affinage check

- All 10 PMIDs resolve and match their stated content.
- Species is blurred: the narrative reads as human, but the enzymology (11415433, 29378847),
  in vivo work (30846528, 36436558, 36185359, 32131398, 37908734) are mouse; 20619544 is pig NUDT7
  in rat L6 cells; 41608635 is a porcine-virus (PRRSV) study (host cell species not verified).
  Only 30143643 contains a human experiment (chondrocyte knockdown).
- "cleaves ... free CoA and acyl-CoAs" is fine, but it omits PMID:18799520, which shows medium-chain
  acyl-CoAs are preferred and CoASH is a poor substrate — relevant to the CoA-vs-acyl-CoA framing.
- The 2018 chondrocyte and 2022/2020 lipogenesis/CRC phenotypes are downstream (palmitate,
  PPARgamma, Wnt) and should not become NUDT7 BP terms.
- Wrong grounding: "GO:0140096 catalytic activity, acting on a protein" (NUDT7 acts on CoA
  esters); the UBA52-degradation claim (41608635) is a single report, mechanism unclear, not annotatable.
- Omissions: the human enzyme/structure work (PMID:31060360; PDB 5T3P, 5QGG/5QHH) and the
  dpCoA-cap decapping activity (PMID:32432673, mouse).

## Open questions

- Is there any human NUDT7 kinetic/substrate-panel data (SGC TEP on Figshare) that could be
  published/cited? Would settle human acyl-CoA preference.
- Should substrate-specific acyl-CoA catabolic terms derived from in vitro panels be trimmed to
  GO:0036114 only?
- Human subcellular localisation (HPA, or a peroxisome proteomics dataset) not checked.
- Verify the mouse snoRNA-binding IDA source (PMID:21070968 supplementary) before acting on rows 10/31.

## Checks made while writing the review (2026-12-12)

- PMID:31060360 full text confirms direct human enzyme data: "Human NUDT7 (residues 14-235) was
  cloned into pNIC28-Bsa4 with a TEV-cleavable N-terminal hexahistidine tag." and an acetyl-CoA
  hydrolysis assay by RapidFire mass spectrometry in 5 mM MgCl2, with inhibitor IC50 values measured
  in "a NUDT7 enzymatic activity assay". GO:0010945 is already in GOA, so the repository rule
  against NEW rows that duplicate GOA terms prevented adding an IDA row; the evidence was instead
  folded into the three existing GO:0010945 rows with additional_reference_ids, and the reason notes
  that a curator could upgrade one row to IDA on PMID:31060360.
- PMID:21070968 main text was read: Nudt7 appears only as one of four control Nudix proteins in an
  mRNA decapping assay ("Four representative proteins were chosen (Nudt1, 4, 5 and 7)...") with no
  cap hydrolysis detected, and there is no U8 snoRNA binding experiment for Nudt7 in the main text
  (U8 binding there belongs to Nudt16/X29). The snoRNA binding rows are therefore
  MARK_AS_OVER_ANNOTATED with a SUSPECTED WRONG_REFERENCE defect against UniProt (supplementary
  material not read). The negated GO:0140933 row is ACCEPTed on the same paper.
- PMID:30143643: knockdown in normal human chondrocytes disrupts lipid homeostasis, but the readouts
  are downstream cellular phenotypes, so no new biological-process row was proposed from it.

## Independent review fixes (2026-12-12)

- `description` is now biology only. The removed curation remarks: human-protein evidence for NUDT7 is
  limited to tissue expression, crystal structures and enzyme assays from inhibitor-discovery work, and
  the rest of the annotation set rests on inference from mouse Nudt7; the U8 snoRNA binding rows are
  questioned here (MARK_AS_OVER_ANNOTATED, see above).
- core_functions: the PMID:31060360 quote no longer includes the assay-buffer description. The cached
  full text has no Results sentence stating that human NUDT7 hydrolyses acetyl-CoA (the Results report
  only inhibitor IC50 values in "a NUDT7 enzymatic activity assay"), so the quote is now the Methods
  clause naming the acetyl-CoA hydrolysis assay, paired with the Methods sentence identifying the
  construct as human NUDT7 (residues 14-235).
