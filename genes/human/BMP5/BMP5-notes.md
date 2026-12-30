# BMP5 (human, UniProt P22003) — curation notes

Gene review for the LIGANDS_IN_SIGNALING project (batch 10, "BMP/GDF ligands II",
PANTHER PTHR11848). Canonical worked example followed: `genes/human/TGFB1`. The
already-merged BMP4/BMP6/GDF2/BMP10 reviews predate decision 4 and were NOT mirrored.

## What BMP5 is

BMP5 is a secreted member of the BMP subfamily of the TGF-beta superfamily. It is made
as a 454-aa precursor (signal 1-30, propeptide 31-316, mature chain 317-454) that is
cleaved on a pair of basic residues; the mature C-terminal cystine-knot domain dimerizes
(interchain disulfide at Cys418) and is the active ligand. Secreted (UniProt SUBCELLULAR
LOCATION: Secreted). TGF_beta/cystine-knot cytokine fold (Pfam PF00019 TGF_beta,
PF00688 TGFb_propeptide; PANTHER PTHR11848:SF139).

UniProt FUNCTION (P22003, verbatim): "Growth factor of the TGF-beta superfamily that
plays essential roles in many developmental processes, including cartilage and bone
formation or neurogenesis (PubMed:11580864, PubMed:29321139). Initiates the canonical
BMP signaling cascade by associating with type I receptor BMPR1A and type II receptor
BMPR2 (PubMed:11580864). In turn, BMPR1A propagates signal by phosphorylating SMAD1/5/8
that travel to the nucleus and act as activators and repressors of transcription of
target genes ... Can also signal through non-canonical pathway such as MAPK p38 signaling
cascade to promote chondrogenic differentiation (PubMed:20402566). Promotes the
expression of HAMP, this is repressed by its interaction with ERFE (PubMed:30097509)."

Classic genetics: the mouse *short ear* (*se*) skeletal-morphogenesis locus is Bmp5
(Kingsley et al. 1992, [PMID:1339316] — not cached; identification of *se* as a BMP of
the TGF-beta superfamily), establishing the osteogenic/chondrogenic skeletal role. The
original human cloning paper purified BMP5 from bone-inductive bovine bone extract
[source: PMID:2263636 "The three human bone morphogenetic proteins (BMPs) we describe herein, BMP-5, BMP-6, and BMP-7, show extensive sequence similarity to BMP-2, a molecule that by itself is sufficient to induce de novo bone formation in vivo"] and implicated them in
osteogenic activity [source: PMID:2263636 "The additive or synergistic contribution of these BMP-2-related molecules to the osteogenic activity associated with demineralized bone is strongly implicated by the presence of these growth factors in the most active fractions"].

## Core molecular function and signaling mechanism

Core MF = **cytokine activity (GO:0005125)**, the project-standard ligand MF for all
eight BMP/GDF ligands in this batch (mirrors TGFB1). BMP5 is the activating ligand of a
type I / type II BMP-receptor serine/threonine kinase complex:

- Receptor usage: binds type I receptor BMPR1A (ALK3) and type II receptor BMPR2
  (UniProt FUNCTION, PubMed:11580864). The dendrite paper confirms a BMPR-IA requirement:
  [source: PMID:11580864 "The signaling pathway that mediates the dendrite-promoting activity of BMP-5 may involve binding to BMPR-IA and activation of Smad-1"] and a BMPR-IA-Fc decoy
  blocks activity. The historical IDA GO:0070700 row (PMID:7811286) assayed the type I
  receptor CFK-43a (ALK3/BMPR1A), which "binds BMP-2 and BMP-4" with high affinity and
  "binds other BMP family members with lower affinity" — BMP5 binding was characterized in
  the full text (MGI-curated); the row is a signalling-receptor binding row → decision 4.
- Downstream: canonical SMAD1/5/8 phosphorylation [source: PMID:11580864 "addition of BMP-5 causes these neurons to extend multiple dendritic processes, which is preceded by an increase in phosphorylation of the Smad-1 transcription factor"], plus non-canonical p38 MAPK/ERK
  [source: PMID:20402566 "BMP5 transiently activated p38 mitogen-activated protein kinase (MAPK) and extracellular signal-regulated kinase signaling"].

Core processes: **BMP signaling pathway (GO:0030509)** and **positive regulation of SMAD
protein signal transduction (GO:0060391)**, both with IDA support (PMID:11580864).

## Secondary / context-dependent roles (all non-core, downstream of receptor signaling)

- **Skeletal/cartilage:** chondrogenic differentiation and growth-plate hypertrophy
  [source: PMID:20402566 "BMP5 is clearly chondrogenic ... BMP5 accelerates expression of hypertrophy markers"]; osteogenic (short-ear).
- **Proliferation (context-dependent, both signs):** stimulates DNA synthesis in human
  periodontal ligament cells [source: PMID:15516325 "BMP-4, -5 and -6 enhanced DNA synthesis dose-dependently"] and promotes insulin+ pancreatic epithelial colonies [source: PMID:11865031 "bone morphogenetic proteins (BMPs-4, -5 and -6) promote the development of cystic epithelial colonies"]; but inhibits adrenocortical carcinoma cell proliferation and
  steroidogenesis [source: PMID:19584291 "BMP treatment resulted in inhibition of cell proliferation and viability"] [source: PMID:19584291 "steroidogenic function ... was profoundly reduced"] [source: PMID:19584291 "reduction of AKT phosphorylation ... under insulin-like growth factor costimulation"].
- **Renoprotective / anti-fibrotic:** [source: PMID:21319131 "BMP-5 attenuated TGF-ß-induced EMT, TNF-α-induced apoptosis and migration of mononuclear cells"] (all NAS).
- **Neural:** dendritic growth in sympathetic neurons (PMID:11580864); BMP5/7 required for
  midbrain dopaminergic neurogenesis in mouse [source: PMID:29321139 "BMP5/7-deficient mice (Bmp5-/-; Bmp7-/-) lack mDA neurons due to reduced neurogenesis"].
- **Iron / hepcidin:** BMP5 induces hepcidin (HAMP); erythroferrone (ERFE) is a decoy that
  blocks this [source: PMID:30097509 "ERFE specifically abrogated the induction of hepcidin by BMP5, BMP6, and BMP7"].
- **Cardiac developmental terms** (endocardial cushion, pericardium, cardiac septum,
  trabecula, cardiac muscle) are Ensembl/ISS ortholog transfers from mouse Bmp5 (P49003,
  verified = BMP5_MOUSE) curated by BHF-UCL — kept as non-core developmental outcomes.

## Interaction-partner rows (GO:0005515, both REMOVE per protein-binding policy)

- Q6PGN1 = **ERFE_MOUSE** (erythroferrone), PMID:30097509 — real, informative extracellular
  antagonist interaction, but the bare term GO:0005515 is uninformative; removal does not
  dispute the interaction (iron/hepcidin biology recorded above).
- Q6FHY5 = **MEOX2** (human, mesenchyme homeobox 2, nuclear TF), PMID:32296183 — HuRI binary
  Y2H interactome high-throughput hit; nuclear/uninformative partner. REMOVE.

## Isoforms
Two isoforms (P22003-1 displayed; P22003-2 lacks 369-405, VSP_056841). No isoform-specific
GO annotations; isoform 2 deletes part of the mature cystine-knot domain. Not modeled as
functionally distinct here (annotations do not resolve an isoform-specific function).

## PubMed MCP queries run
- `Bmp5 short ear mouse skeleton` → 10 hits incl. PMID:1339316 (Kingsley 1992, short-ear=Bmp5),
  PMID:7958439 (Green), PMID:8806002.
- `BMP5 short ear skeletal BMPR1A receptor` → 0 (too many ANDed terms).
Cached publications used: 2263636, 7811286, 11580864 (full text), 11865031, 15516325,
19584291, 21319131, 30097509, 32296183, 20402566, 29321139.

## Action summary (decision 4 + co-receptor carve-out)
- MODIFY to GO:0048018 receptor ligand activity: both GO:0070700 BMP receptor binding rows
  (partner ALK3/BMPR1A is a signalling type I receptor → decision 4). Specific child
  cytokine activity goes in the core function, replacement is the parent GO:0048018.
- No co-receptor carve-out rows for BMP5 (no non-signalling co-receptor binding row in GOA;
  TGFBR3/betaglycan can bind BMP5 per the TGFBR3 record but BMP5 carries no such GOA row).
- Core MF cytokine activity (GO:0005125); growth factor activity (GO:0008083, InterPro IEA)
  kept as non-core (true but the project standardizes the ligand's core MF on cytokine
  activity; no specific evidence to make growth factor activity core here).
- No NEW rows proposed (participation test: BMP5's own work is ligand binding + SMAD
  activation, both already annotated; developmental outcomes are downstream).
