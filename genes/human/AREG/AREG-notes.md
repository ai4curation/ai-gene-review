# AREG (amphiregulin) review notes

Batch 8 of LIGANDS_IN_SIGNALING. No deep-research file exists and none was generated
(no API key). These notes are my own reading of the cached publications plus PubMed
searches.

## Literature searches (PubMed MCP, 2026-12-12)

- `amphiregulin regulatory T cells tissue repair` (49 hits; read PMID:26317471, PMID:24315098)
- `amphiregulin mammary gland development knockout` (12 hits; read PMID:10331984)
- `Castro cornichon TGF-alpha amphiregulin 2007` (0 hits; paper found instead as PMID:17607000, the
  reference UniProt cites for the CNIH interaction)
- `pro-amphiregulin nuclear envelope lamin` (1 hit; PMID:18946024)
- `amphiregulin heparin EGFR low affinity binding review` (1 hit; PMID:27635238)
- Metadata for PMID:2325643 and PMID:1333777 (UniProt naming references) checked.

Newly cached: PMID:17607000, 2325643, 1333777, 24315098, 26317471, 18946024, 27635238.

## Gene product

- 252-residue type I transmembrane precursor; mature growth factor is residues 101-187 with
  an EGF-like domain (UniProt). [source: PMID:2325643 "The 84-amino-acid mature protein is embedded within a 252-amino-acid transmembrane precursor"]
- First purified from conditioned medium of PMA-treated MCF-7 cells.
  [source: PMID:3413110 "It has been purified to apparent homogeneity from serum-free conditioned medium of MCF-7 human breast carcinoma cells"]
- Bifunctional: stimulates normal epithelial cells and fibroblasts, inhibits some carcinoma lines.
  [source: PMID:2325643 "it interacts with the EGF/TGF-alpha receptor to promote the growth of normal epithelial cells"]

## Molecular function: EGFR ligand

- Binds EGFR, less well than EGF. [source: PMID:2466334 "Amphiregulin binds to the EGF receptor but not as well as EGF does."]
- Low-affinity ligand class. [source: PMID:27635238 "In particular, AREG is often regarded as a low-affinity ligand for the EGFR."]
- Activates EGFR kinase. [source: PMID:1333777 "AR, like EGF or TGF-alpha stimulated the phosphorylation of the epidermal growth factor receptor (EGF-R) on tyrosine residues."]
- Couples through EGFR to ERBB2/3/4 in Ba/F3 panels.
  [source: PMID:8702723 "EGF, TGF-alpha, AR, and HB-EGF all stimulated qualitatively similar patterns of erbB family receptor tyrosine phosphorylation and coupling to physiologic responses."]
- Keratinocyte mitogen. [source: PMID:2466334 "Amphiregulin fully supplants the requirement for EGF or transforming growth factor-alpha in murine keratinocyte growth"]

Decision: core MF growth factor activity (GO:0008083); second core GO:0030297. EGFR-binding rows
(IBA, IEA) MODIFY to GO:0048018 per decision 4. The AREG IPI partners are S100A4 (twice), CYSRT1
and KRTAP10-8; none is the signalling receptor, so all four protein-binding rows are REMOVE under the
protein-binding policy, not MODIFY.

- S100A4 binds AREG with high affinity. [source: PMID:19740107 "S100A4 selectively interacted with a number of epidermal growth factor receptor (EGFR) ligands, demonstrating highest affinity for amphiregulin."]
  S100A4 is a modulator, not a co-receptor, so the betaglycan-type carve-out does not obviously apply
  either. Raised as a suggested question.

## Processing, shedding and location

- Cell-surface proAR; TACE shedding after GPCR stimulation (full text cached).
  [source: PMID:12743035 "Moreover, the expression and cell surface localization of these ligands were confirmed by flow cytometry using ectodomain-specific antibodies"]
  [source: PMID:12743035 "stimulation with the GPCR agonists LPA or carbachol specifically results in metalloprotease cleavage and release of amphiregulin (AR)"]
- AREG is required for GPCR-induced EGFR signalling and proliferation.
  [source: PMID:12743035 "AR gene silencing by siRNA or inhibition of AR biological activity by neutralizing antibodies and heparin prevents GPCR-induced EGFR tyrosine phosphorylation, downstream mitogenic signalling events, cell proliferation, migration and activation of the survival mediator Akt/PKB."]
- ER exit via the cornichon cargo receptor; transit, not residence.
  [source: PMID:17607000 "Human CNIH and Drosophila Cni are primarily localized in the endoplasmic reticulum and associate with immature TGFalpha family proteins."]
- Endocytosis of unshed proAR and inner nuclear membrane targeting.
  [source: PMID:18946024 "ProAR translocates from the plasma membrane to the inner nuclear membrane"]

Decisions: GOA has no plasma membrane row; added NEW GO:0005886 (IDA, PMID:12743035) because TM segment
plus surface flow cytometry agree. Membrane (SubCell IEA) TOO_GENERAL; cytoplasm (mouse IEA) TOO_GENERAL
under the cytoplasm policy, since the clathrin-coated endocytic vesicle membrane is kept. Reactome ER
membrane, ER-to-Golgi vesicle and ERGIC rows MARK_AS_OVER_ANNOTATED (biosynthetic transit). Nucleus (mouse
IEA) KEEP_AS_NON_CORE. Reactome R-HSA-9796057 (NFE2L2-dependent AREG expression) places AREG on the ER
membrane as the translated product; treated like the other transit rows.

## Physiology (mouse)

- Mammary ductal outgrowth. [source: PMID:10331984 "specific loss of AR severely stunted ductal outgrowth during puberty"]
- Treg-derived AREG in tissue repair. [source: PMID:26317471 "selective Treg cell deficiency in amphiregulin leads to severe acute lung damage"]
  [source: PMID:24315098 "Muscle Treg cells expressed the growth factor Amphiregulin, which acted directly on muscle satellite cells in vitro and improved muscle repair in vivo"]

None of these are in GOA for human AREG. I did not propose NEW process rows: they are mouse data and
the processes (mammary gland development, tissue repair) are organ-level outcomes of EGFR activation.

## Compara rat rows

Response to hydrogen peroxide, peptide hormone, glucocorticoid and cAMP are rat expression-induction
annotations: MARK_AS_OVER_ANNOTATED (gene regulation, not product function). Glial proliferation,
neuron projection development, osteoblast differentiation and positive regulation of phosphorylation:
KEEP_AS_NON_CORE.

## Open points for the curator

- Module: AREG belongs with the other EGFR ligands in the ERBB/EGFR signalling ligand step.
- PMID:22184114 (AGR2) extracellular-region IDA: the cached full text is truncated; accepted, deferring to
  the curator.
