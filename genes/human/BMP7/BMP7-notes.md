# BMP7 (human, P18075) — curation notes

Batch 9 of LIGANDS_IN_SIGNALING (TGF-beta superfamily ligands). BMP7 mirrors the
worked example genes/human/TGFB1. BMP7 is a TGF-beta superfamily secreted ligand in
PANTHER family PTHR11848 (subfamily PTHR11848:SF135, "BONE MORPHOGENETIC PROTEIN 7").

## Identity and processing

- RecName Bone morphogenetic protein 7 (BMP-7); AltName Osteogenic protein 1 (OP-1);
  INN Eptotermin alfa. Marketed as Osigraft/Osteogenic Protein-1 for tibial non-union
  [source: file:human/BMP7/BMP7-uniprot.txt "Available under the name Osigraft (Stryker)"].
- 431-aa precursor: signal peptide 1-29, propeptide 30-292, mature chain 293-431
  (PRO_0000033877). Secreted. Homodimer, disulfide-linked (cystine-knot cytokine fold)
  [PMID:8570652]. Several mature N-termini (293/300/315/316) reported
  [source: file:human/BMP7/BMP7-uniprot.txt "Several N-termini starting at positions 293, 300, 315 and 316 have been identified"].
- First cloned as OP-1, the human homolog of a major component of bovine osteogenic
  protein, a TGF-beta family member [source: PMID:2357959 "the third gene, termed OP-1 (osteogenic protein one), is new and was subsequently shown to encode the human homolog of a major component of bovine osteogenic protein"].

## Core molecular function (per project: GO:0005125 cytokine activity)

UniProt FUNCTION: "Growth factor of the TGF-beta superfamily that plays important role
in various biological processes, including embryogenesis, hematopoiesis, neurogenesis
and skeletal morphogenesis. Initiates the canonical BMP signaling cascade by associating
with type I receptor ACVR1 and type II receptor ACVR2A ... ACVR2A phosphorylates and
activates ACVR1. In turn, ACVR1 propagates signal by phosphorylating SMAD1/5/8 that
travel to the nucleus and act as activators and repressors of transcription"
[file:human/BMP7/BMP7-uniprot.txt]. So the core is a secreted signaling ligand acting on
type I/II serine-threonine kinase BMP receptors to drive SMAD1/5/8 transcription — the
same ligand pattern as TGFB1. Both GO:0005125 (cytokine activity, IBA) and GO:0008083
(growth factor activity, IDA PMID:31208997 + InterPro) are annotated and are both valid
receptor-ligand activities; the project standardises the TGF-beta superfamily ligand core
on GO:0005125 cytokine activity (as in TGFB1), and growth factor activity is retained as a
co-equally supported MF (ACCEPT), not removed.

- Receptor usage: type I ACVR1(ALK2)/BMPR1A, type II ACVR2A/BMPR2
  [source: PMID:18436533 "osteoinductive BMP activities in hMSC are elicited through the type I receptors ACVR1A and BMPR1A and the type II receptors ACVR2A and BMPR2"];
  for BMP-6/7, ACVR1A is the preferred type I and ACVR2A the more critical type II
  [source: PMID:18436533 "ACVR1A was the preferred type I receptor for BMP-6/7"].
- Chemotropic (non-canonical, PI3K) signaling in growth-cone collapse and monocyte
  chemotaxis uses type II subunits ActRIIA and BMPR2 selectively; a single ActRIIA
  residue (K76) is needed for PI3K but not SMAD output
  [source: PMID:31208997 "specific type II BMP receptor subunits, ActRIIA and BMPR2, are required for BMP7-induced growth cone collapse in developing spinal neurons and for chemotaxis of monocytes"].

## Receptor-binding MF rows (decision 4 vs co-receptor carve-out)

- **GO:0070700 BMP receptor binding, IEA (ARBA00084348)** — generic; BMP7's real
  receptors (ACVR1/BMPR1A type I; ACVR2A/BMPR2 type II) are signaling serine/threonine
  kinase receptors, so this is the decision-4 case: MODIFY to GO:0048018 receptor ligand
  activity. The specific child (cytokine activity) lives in the core, not the replacement.
- **GO:0070700 BMP receptor binding, IPI PMID:18184661, partner UniProtKB:Q03167 (TGFBR3 /
  betaglycan)** — this row's own evidence is binding to betaglycan, the NON-signaling type
  III co-receptor. Betaglycan/TGFBR3 has no kinase/signaling domain and presents ligand to
  the signaling receptors
  [source: PMID:18184661 "TbetaRIII directly and specifically binds to multiple members of the BMP subfamily, including BMP-2, BMP-4, BMP-7, and GDF-5"] [source: PMID:18184661 "TbetaRIII also enhances ligand binding to the BMP type I receptors"]
  [source: file:human/TGFBR3/TGFBR3-uniprot.txt "Interacts with TGFB1, BMP2, BMP5, BMP7 or GDF5 and inhibin A via the ligand binding domains"].
  This is the proposed carve-out (new axis beside decision 4, keying on the partner being a
  non-signaling co-receptor), exactly as TGFB1's GO:0034714 rows: KEEP_AS_NON_CORE, term
  kept.

## Protein-binding (GO:0005515) rows — all REMOVE per protein-binding policy

None of BMP7's GO:0005515 IPI partners is a signaling type I/II BMP receptor, so decision
4 does not apply; bare GO:0005515 is removed as uninformative (policy). Partners, for the
record (interactions not disputed):
- FBN1 (P35555), FBN2 (P35556) [PMID:18339631] — fibrillin microfibril targeting of the
  BMP7 growth-factor complex (prodomain-mediated matrix storage).
- ENG/endoglin (P17813) [PMID:9872992] — accessory co-receptor of the TGF-beta superfamily
  (non-signaling, like betaglycan). Captured as a bare GO:0005515 row here, not a
  receptor-specific term, so there is no receptor-specific term to keep; removed per policy.
  *Flag to coordinator:* endoglin is a second clearly non-signaling co-receptor partner; if
  the carve-out is later extended to bare protein-binding rows, this row (and the TGFBR3 one)
  would be the candidates.
- ERFE/erythroferrone (Q6PGN1) [PMID:30097509] — secreted BMP antagonist; ERFE binds BMP6
  (and related BMPs) and inhibits BMP-induced hepcidin/HAMP transcription.
- SCUBE3 (Q8IX30) [PMID:33308444] — secreted BMP co-receptor/enhancer; its loss causes a
  recessive disorder with defective BMP signaling.
- TRIM27 (P14373) [PMID:31515488, PMID:32296183] and the PMID:32296183 HuRI binary-Y2H set
  (BEGAIN Q9BUH8, CCDC125 Q86Z20, CYSRT1 A8MQ03, KHDRBS2 Q5VWX1, several KRTAPs, NOTCH2NLC
  P0DPK4) — intracellular/keratin-associated high-throughput interactome hits, uninformative
  for an extracellular ligand.

## Biological processes

- **Core process: GO:0030509 BMP signaling pathway** (IBA/IDA x4/IMP/TAS/IEA) and
  **GO:0060391 positive regulation of SMAD protein signal transduction** (IDA x5/TAS/IEA):
  ACCEPT — these are the ligand's direct signaling action.
- Everything else is a downstream, tissue-context developmental or homeostatic outcome of
  BMP7 signaling → KEEP_AS_NON_CORE, mirroring TGFB1. Prominent ones:
  - Osteogenesis: osteoblast differentiation (GO:0001649 IDA PMID:18436533), positive
    regulation of osteoblast differentiation (GO:0045669), positive regulation of bone
    mineralization (GO:0030501), skeletal system development (GO:0001501). BMP7/OP-1 is the
    archetypal osteoinductive BMP, but the direct molecular act is receptor binding + SMAD.
  - Kidney development: metanephros/mesonephros development, ureteric bud development,
    nephrogenic/metanephric mesenchyme morphogenesis — BMP7 is essential in kidney
    morphogenesis (expression-based IEP PMID:18437684, PMID:9693150) and antagonises renal
    fibrosis.
  - Renal EMT/fibrosis: GO:0001837 EMT (TAS PMID:14679171) and GO:0010718 positive
    regulation of EMT (IEA). NOTE directionality: BMP7 is best known to *counteract*
    TGF-beta1-induced EMT and reverse chronic renal injury (e.g. Zeisberg 2003,
    PMID:12808448 — found via PubMed, not cited as support here); the "positive regulation
    of EMT" ortholog IEA is context-dependent and possibly directionally misleading. Kept
    non-core; flagged.
  - Heart: heart development (IBA), endocardial cushion formation, cardiac septum/trabecula
    morphogenesis, pericardium morphogenesis, cardiac muscle tissue development, cardiac
    neural crest migration.
  - Neural: negative regulation of neuron differentiation & neuron projection morphogenesis
    (IDA PMID:16325379, choroid-plexus BMP inhibiting cerebellar progenitors), dendrite
    development / positive regulation of dendrite development (PMID:11580864 — cached title
    is about BMP-5; BMP7 is a known dendrite-promoting BMP and the curator read the full
    text; not overruled).
  - Brown adipogenesis: positive regulation of brown fat cell differentiation + positive
    regulation of transcription (IMP PMID:27923061).
  - Iron/hepcidin: cellular response to BMP stimulus (IMP PMID:18326817, hemojuvelin/HJV
    coreceptor context). GO:0071773 overlaps BMP signaling → non-core.
  - Cross-gene cautions (cached title foregrounds another family member but IDA/TAS rows
    read the full text; not overruled per CLAUDE.md): PMID:14517293 (myostatin/MSTN) and
    PMID:28124060 (BMP4) are attributed to generic transcription-regulation rows for BMP7.

## Localization

- Secreted; GO:0005576 extracellular region (IBA/IDA PMID:17977014/IEA/Reactome TAS):
  ACCEPT, core location.
- GO:0031012 extracellular matrix (IEA ortholog): KEEP_AS_NON_CORE — BMP7 complexes are
  targeted to fibrillin microfibrils in the ECM (PMID:18339631), a storage location.
- GO:0031982 vesicle (IEA ortholog): KEEP_AS_NON_CORE — generic secretory-pathway transit;
  uninformative but not overruled.
- GO:0008201 heparin binding (IEA ortholog): KEEP_AS_NON_CORE — heparan-sulfate binding
  shapes the extracellular BMP gradient; real but peripheral.

## IBA / phylogeny

No IBA row is REMOVEd or MARK_AS_OVER_ANNOTATED, and there is no IBA receptor-binding row
(GO:0070700 has only IEA + IPI), so no phylo overrule and no propagation_review is required.
The cytokine-activity (GO:0005125) and BMP-signaling-pathway (GO:0030509) IBAs share PANTHER
node PTN000218063 / PTN008528320 with experimentally characterised mammalian BMPs and are
accepted.

## PubMed queries run (2026-12-23)

- "BMP7 counteracts TGF-beta epithelial mesenchymal transition renal fibrosis" — 8 hits
  (incl. PMID:14752606, 12808448); confirms BMP7 opposes TGF-beta EMT/fibrosis in kidney.
- "BMP7 ACVR1 ALK2 ACVR2A canonical BMP signaling SMAD1/5/8" — 0 hits (too many ANDed
  terms); receptor usage instead taken from cached PMID:18436533 and the UniProt FUNCTION.
