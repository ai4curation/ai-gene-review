# FLRT1 (leucine-rich repeat transmembrane protein FLRT1; UniProt Q9NZU1) — review notes

## Sources used

- `FLRT1-goa.tsv`: 37 rows, **no experimental evidence code**. 1 IBA (extracellular region,
  GO_Central), 17 IEA (UniProt SubCell GO_REF:0000044, combined GO_REF:0000120, ARBA
  GO_REF:0000117, Ensembl Compara GO_REF:0000107), 15 ISS (UniProt, GO_REF:0000024, all from
  mouse Flrt1 UniProtKB:Q6RKD8), 3 NAS from the cloning paper PMID:10644439, and 1 Reactome TAS
  (plasma membrane, R-HSA-5656064).
- The ISS and Ensembl Compara rows all trace to mouse Flrt1 (Q6RKD8). QuickGO for Q6RKD8 shows
  the experimental rows behind them: IDA/EXP/IMP from PMID:16872596 (Haines 2006),
  PMID:20421966 (Wheldon 2010), PMID:22405201 (O'Sullivan 2012) and PMID:21673655 (Yamagishi
  2011). The mouse entry's "Endoplasmic reticulum membrane" location is ECO:0000305 (curator
  inference) citing Haines 2006 and Wheldon 2010; the mouse has no experimental ER row.
- `FLRT1-uniprot.txt` (2026_04): every functional, subunit and location statement is
  ECO:0000250 from Q6RKD8. Only tissue (kidney, brain) and N-glycosylation are tagged
  ECO:0000269 from PMID:10644439. Single TM helix 553-573, extracellular 49-552 with LRRNT, 10
  LRRs, LRRCT and an FnIII domain (437-532); cytoplasmic tail 574-674.
- `FLRT1-deep-research-affinage.md` (7 PMIDs, audited below).
- Reactome cache `reactome/R-HSA-5656064.md` (read and quoted).
- Literature: Europe PMC searches ("FLRT1" title/abstract; FLRT + Unc5; Yamagishi FLRT),
  QuickGO by gene product for the mouse ortholog, OLS for every authored GO id. PANTHER,
  rest.uniprot.org and the GO db host are blocked: no `just phylo` extract.
- Isoforms: Q9NZU1-2 (displayed, 674 aa, non-canonical signal) and Q9NZU1-1 (alternative
  initiation, 1-28 missing). No isoform-specific function is known.

## Summary of biology

FLRT1 is a type I transmembrane glycoprotein of the FLRT family (FLRT1-3): an extracellular
leucine-rich repeat (LRR) domain, a linker, a fibronectin type III (FnIII) domain, a single TM
helix and a short cytoplasmic tail. The LRR domain binds in trans to the olfactomedin domain of
latrophilin adhesion GPCRs (ADGRL1/ADGRL3) and to Unc5 netrin receptors; the FnIII domain binds
FGFR1. Through these interactions FLRTs act as cell-cell adhesion and guidance molecules; FLRT1
also potentiates FGF/FGFR1-driven ERK signalling and is itself tyrosine-phosphorylated
downstream of FGFR1. In mouse, Flrt1 together with Flrt3 controls the adhesion and migration
speed of radially migrating cortical neurons; double knockouts develop cortical sulci. Its
ectodomain can be shed. Expressed in brain and kidney (human), and at brain compartment
boundaries during mouse development.

Almost all mechanistic data are from non-human proteins (mouse/rodent constructs) or are
family-level. The one assay on the human protein is the SPR binding of the recombinant human
FLRT1 FnIII domain to FGFR1 (PMID:28698826).

## Key papers

- **PMID:10644439** (Lacy 1999, Genomics; abstract only). Cloning of human FLRT1-3, "isolated in
  a screen for extracellular matrix proteins expressed in muscle"; "putative type I
  transmembrane proteins"; FLRT1 expressed in kidney and brain; FLRT1 runs at 90 kDa,
  glycosylated, in SF9/COS-1; "a function in cell adhesion and/or receptor signaling is
  predicted". Source of the three NAS rows (plasma membrane OK; ECM and adaptor not supported).
- **PMID:16872596** (Haines 2006, Dev Biol; abstract only). Mouse. "FLRTs are glycosylated
  membrane proteins expressed at the cell surface which localise in a homophilic manner to
  cell-cell contacts expressing the focal adhesion marker vinculin." All FLRTs interact with
  FGFR1; FLRT1 at brain compartmental boundaries. Note: vinculin at *cell-cell* contacts marks
  adherens-type junctions, not focal adhesions (cell-substrate); the mouse "colocalizes_with
  focal adhesion" row and the UniProt "Cell junction, focal adhesion" location over-read this.
- **PMID:20421966** (Wheldon 2010, PLoS One; full text). FLRT1 construct from ref [4] (Haines
  2006, mouse; UniProt attributes these data to mouse Q6RKD8), human FGFR1. In COS-7/HEK293T:
  co-localisation with FGFR1 in perinuclear vesicles and at the surface; FGFR1-dependent
  phosphorylation of Y600/Y633/Y671; FLRT1 a poor Src substrate; FLRT1 enhances FGF-induced
  ERK; Y3F mutant gives ligand-independent chronic ERK activation dependent on FGFR and SFK.
  Overexpression in SH-SY5Y increases process number; with FGFR1 or Y3F, neurite length (MAPK
  dependent); in rat hippocampal neurons, more primary dendrites. Localisation in SH-SY5Y:
  plasma membrane, vesicles, along processes, "terminal end buds of processes in contact with
  other cells"; never in Rab5 vesicles. No ER data anywhere in the paper. All gain-of-function.
- **PMID:28698826** (Yang 2017, PeerJ; full text). Recombinant **human** FLRT1/2/3 FnIII
  domains bind immobilised FGFR1beta by SPR, Kd roughly micromolar ("should only be taken as
  indicative"). Only direct assay on the human protein. Supports GO:0005104.
- **PMID:22405201** (O'Sullivan 2012, Neuron; full text). FLRTs are endogenous latrophilin
  ligands; ecto-LPHN3-Fc and ecto-LPHN1-Fc bind cells expressing FLRT1 (species of the FLRT1
  construct not stated in the cached text; non-human neurons used). Mostly FLRT3.
- **PMID:26633812** (Visser 2015, eLife; full text). Mouse retina. All FLRT1-3 x Unc5A-D pairs
  bind in the extracellular screen and **mediate cell aggregation between opposing CHO cells**;
  no FLRT-FLRT aggregation. Retinal neuron subsets attracted (16%) or repelled (5%) by FLRT1
  stripes. Basis for the NEW ISS cell-cell adhesion mediator row.
- **PMID:21673655** (Yamagishi 2011, EMBO J; abstract only). FLRT2/3 ectodomains shed from
  neurons act as repulsive cues for Unc5+ neurons. Mouse Flrt1 extracellular region IDA/EXP
  (QuickGO) and the UniProt "soluble ectodomain" PTM for mouse Flrt1 cite this paper, so FLRT1
  shedding is presumably in the full text; not visible in the abstract.
- **PMID:25374360** (Seiradake 2014, Neuron; full text). FLRT2/3 structures; FLRT1 "displays
  similar characteristics in terms of homophilic and Unc5 binding (... data not shown)".
- **PMID:27091502** (Jackson 2016, Nat Commun). FLRT2:Unc5D:Lphn3 ternary/super-complex
  structures; Lphn binding promotes adhesion, Unc5 binding repulsion. FLRT2 not FLRT1.
- **PMID:28475893** (del Toro 2017, Cell; abstract only). Mouse Flrt1/Flrt3 double deletion:
  reduced intercellular adhesion of migrating neurons, faster migration, cortical sulci;
  "FLRT1/3 expression is low in the human cortex".
- **PMID:40877293** (Chun 2025, Nat Commun; full text). Mouse; Flrt1/3 dKO combined with Cep83
  or Fgf10 deletion enhances folding; Flrt1-null littermate controls occasionally show folds.

## Annotation assessment (summary)

| Term | Rows | Verdict |
|---|---|---|
| GO:0005104 FGFR binding | IEA | ACCEPT (human SPR PMID:28698826; Reactome) |
| GO:0008543 FGFR signaling pathway | IEA, ISS | ACCEPT (receptor-bound modulator, FGFR1 substrate) |
| GO:0005886 plasma membrane | IEA, ISS, NAS, TAS | ACCEPT |
| GO:0005911 cell-cell junction | IEA, ISS | ACCEPT (core location of the adhesive function) |
| GO:0070161 anchoring junction | IEA, ISS | TOO_GENERAL (parent of cell-cell junction) |
| GO:0005925 focal adhesion | IEA located_in, ISS colocalizes_with | MARK_AS_OVER_ANNOTATED (vinculin at cell-cell contacts, not cell-substrate) |
| GO:0005576 extracellular region | IBA, IEA, ISS | KEEP_AS_NON_CORE (shed ectodomain; IBA seeds are secreted SLRPs) |
| GO:0005789 ER membrane | IEA, ISS | MARK_AS_OVER_ANNOTATED (transit; mouse claim is ECO:0000305, no ER assay) |
| GO:0030659 cytoplasmic vesicle membrane | IEA, ISS | KEEP_AS_NON_CORE |
| GO:0031410 cytoplasmic vesicle | IEA, ISS | KEEP_AS_NON_CORE |
| GO:0048471 perinuclear region of cytoplasm | IEA, ISS | KEEP_AS_NON_CORE |
| GO:0032809 neuronal cell body membrane | IEA, ISS | KEEP_AS_NON_CORE |
| GO:0043005 neuron projection | IEA | KEEP_AS_NON_CORE |
| GO:0044306 neuron projection terminus | IEA, ISS | KEEP_AS_NON_CORE |
| GO:0016020 membrane | IEA | TOO_GENERAL |
| GO:0016358 dendrite development | IEA, ISS | MARK_AS_OVER_ANNOTATED (overexpression only) |
| GO:1990138 neuron projection extension | IEA, ISS | MARK_AS_OVER_ANNOTATED (overexpression only) |
| GO:0030674 adaptor activity | NAS | ~~MARK_AS_OVER_ANNOTATED~~ superseded: TOO_GENERAL (see Independent review fixes) |
| GO:0031012 extracellular matrix | NAS | REMOVE (TM protein; ECM was the screen's aim, not a finding) |
| NEW GO:0098632 cell-cell adhesion mediator activity | ISS PMID:26633812 | mouse FLRT1-Unc5 trans aggregation; Lphn binding; dKO adhesion phenotype |

## Affinage audit

Narrative broadly correct; citations resolve to the stated papers. Defects:
1. Species: presents the record as human, but every finding except the FnIII SPR is on mouse or
   unspecified rodent constructs/animals (Haines, Wheldon, del Toro, Chun) or on FLRT2 (Jackson
   2016 ternary complex). The narrative attributes the FLRT:Unc5:latrophilin structure to FLRT1's
   own LRR domain; the structure is FLRT2:Unc5D:Lphn3.
2. Narrative says FGFR1 "together with a Src family kinase, phosphorylates" FLRT1; the paper
   concludes FLRT1 is a poor Src substrate and SFK acts via FGFR1 (its own table row says so).
3. Grounding GO:0060089 molecular transducer activity is unsupported; FLRT1 is a ligand /
   co-receptor-like adhesion molecule, not shown to transduce. GO:0098631 is fine (this review
   uses the child GO:0098632).
4. Omits Visser 2015 (FLRT1-Unc5 binding and cell aggregation) and O'Sullivan 2012 (FLRT1 binds
   LPHN1/3), which are the most direct FLRT1-specific partner data.

## Open questions

- No human experimental GO row exists; the only human assay (FnIII-FGFR1 SPR) is an in vitro
  domain-binding measurement at micromolar affinity.
- Is FLRT1-FGFR1 binding physiologically relevant in vivo (no Flrt1 genetic FGF phenotype)?
- Does FLRT1 alone (vs Flrt1/3 together) control neuronal adhesion/migration? Single Flrt1 KO
  phenotype is mild.
- Homophilic FLRT adhesion is contested (Visser 2015, Lu 2015 found none).

## Independent review fixes

- **GO:0030674 protein-macromolecule adaptor activity (NAS PMID:10644439)**: changed from
  MARK_AS_OVER_ANNOTATED to TOO_GENERAL. QuickGO confirms that the NEW term GO:0098632
  cell-cell adhesion mediator activity is an is_a descendant of GO:0030674 (via GO:0098631), so
  the NAS row is correct but unspecific. The NEW row's reason no longer says that no ancestor of
  the term is on the gene. This supersedes the MARK_AS_OVER_ANNOTATED verdict for this row in the
  table above and the "adaptor not supported" remark under PMID:10644439.
- **NEW GO:0098632 (ISS)**: added `supporting_entities: [UniProtKB:Q6RKD8]` (mouse Flrt1, the
  donor); PMID:26633812 stays the reference.
- **GOA duplicate**: GOA has two identical ISS plasma membrane rows from UniProtKB:Q6RKD8
  (GO_REF:0000024, dated 20150831 and 20231105); the review collapses them into one row.
- **Extracellular region (IBA and ISS)**: the PMID:21673655 quote on these rows is about shed
  FLRT2/FLRT3 ectodomains, not FLRT1. No cached paper shows FLRT1 shedding directly (the
  suggested PMID:20421966 has no shedding or ectodomain data in its full text, checked by
  search), so the reasons now say plainly that the quote is paralog evidence and that the
  FLRT1-specific support is the UniProt PTM statement transferred from mouse Flrt1.

### Second-round review fixes (PR 8914 bot findings)

- **GO:0005886 ISS duplicate (finding 3):** the "GOA duplicate" bullet above is now backed by a
  structured defect rather than prose alone. The ISS row carries a `DUPLICATE_ASSERTION` source
  defect (UNIPROT, slot Date, `requested_change: CHECK`, confidence SUSPECTED, no deletion
  requested), matching the pattern used on GABRA6, and the row's reason now says explicitly that
  the review collapses the GOA pair into one row. QuickGO for the mouse donor Q6RKD8 shows
  several UniProt-assigned plasma-membrane rows of its own (IDA PMID:16872596 dated 20150824; EXP
  PMID:20421966 and PMID:22405201 both dated 20231105), whose dates line up with the two human
  ISS dates (20150831, 20231105), so one transfer per donor annotation is the likely explanation
  and no CONFIRMED defect is filed.
- **record_section (finding 4):** the ER-membrane UniProt quote could not be placed by
  `backfill-record-sections` because "Endoplasmic reticulum membrane" also occurs in the record's
  `DR GO;` and `KW` lines, so the tool left it blank (it declines an ambiguous quote by design).
  The quote was extended by the adjacent statement in the same comment ("... Cytoplasmic vesicle
  membrane {ECO:0000250|UniProtKB:Q6RKD8}."), which anchors it, and the tool then derived
  `record_section: ["CC:SUBCELLULAR LOCATION"]`. All UniProt quotes in the file now carry a
  section.
- **GO:0005576 IBA (finding 6, suggestion the bot itself expected to be declined):** verdict and
  `is_active_in` qualifier unchanged; one clause added to the reason saying the qualifier is kept
  on the conservative reading because the evidence for activity of the shed ectodomain is absent
  rather than contrary, and overruling it would need the tree extract that cannot be fetched here.
