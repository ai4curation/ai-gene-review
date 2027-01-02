---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/SLC39A3
affinage_run_date: 2026-06-10T07:46:34
uniprot_accession: Q9BRY0
self_evaluation_pairwise: win
n_discoveries: 12
citation_count: 12
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for SLC39A3 (human)

## Current model (mechanistic narrative)

SLC39A3 (ZIP3) is an eight-transmembrane-domain zinc importer that mediates cellular zinc entry and redistribution across multiple specialized cell types, functioning largely as an ancillary, context-dependent component of zinc homeostasis rather than in primary dietary zinc acquisition [PMID:15964816, PMID:16652366]. Genetic loss is phenotypically silent under zinc-replete conditions but, in combination with ZIP1, becomes essential for adaptation to dietary zinc deficiency during pregnancy, with expression concentrated in tissues consistent with zinc retention and redistribution [PMID:15964816, PMID:16652366]. In the lactating mammary gland ZIP3 localizes to the luminal membrane and mediates reuptake of secreted zinc from the alveolar lumen, and its loss elevates milk zinc while disrupting mammary architecture and promoting apoptosis [PMID:15634741, PMID:19458277]. In the hippocampus ZIP3 is positioned at mossy fiber terminals where it drives zinc influx into presynaptic granule cells, and its silencing slows neuronal zinc uptake and protects CA1/CA3 neurons from excitotoxic neurodegeneration after kainate-induced seizures [PMID:21209194, PMID:35169020]. ZIP3 further sets free intracellular zinc in platelets, where its loss yields a poorly mobilizable zinc pool and selective hyperactivation through GPCR (thrombin) signaling with enhanced Ca2+/PKC/CaMKII/ERK1/2 responses [PMID:37359521], and supports the encephalitogenic survival of pathogenic Th17 cells via Golgi-localized regulation of cytosolic zinc [PMID:41547159]. ZIP3 transcription is controlled by zinc status through direct promoter inputs from MTF-1 and the activator RREB1 [PMID:32858813], and concurrent RREB1 and ZIP3 downregulation accompanied by zinc loss is an early event in pancreatic carcinogenesis, where ZIP3-dependent zinc accumulation restrains proliferation [PMID:21613827, PMID:25050557, PMID:22427155].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005215 transporter activity
- **localization:** GO:0005886 plasma membrane, GO:0005794 Golgi apparatus
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-109582 Hemostasis, R-HSA-168256 Immune System
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2005 | High | Mouse ZIP3 (SLC39A3) encodes an eight-transmembrane-domain protein that functions as a zinc transporter; ZIP3-null mice exhibit increased sensitivity to embryonic malformation under zinc-deficient dietary conditions during pregnancy, but show no phenotypic abnormalities under zinc-replete conditions, indicating an ancillary role in zinc homeostasis. | PMID:15964816 | Molecular and cellular biology |
| 2005 | High | ZIP3 (SLC39A3) is localized to the cell surface of mammary epithelial cells under basal conditions and transiently relocalizes to an intracellular compartment in cells with a secretory phenotype. Gene silencing of ZIP3 decreased 65Zn uptake into mammary epithelial cells (particularly in secretory phenotype cells) and resulted in cell death, establishing ZIP3 as the primary zinc importer in this cell type. | PMID:15634741 | American journal of physiology. Cell physiology |
| 2006 | High | ZIP1 and ZIP3 together are essential for adaptation to dietary zinc deficiency during pregnancy; double-knockout of ZIP1 and ZIP3 results in 91% of embryos developing abnormally under zinc-limited conditions, while single knockouts show partial defects. Expression is predominantly in intestinal stromal cells, nephric-tubular epithelial cells, pancreatic ductal epithelial cells, and hepatocytes surrounding the central vein, suggesting these transporters function in zinc redistribution/retention rather than dietary acquisition. | PMID:16652366 | Genesis (New York, N.Y. : 2000) |
| 2009 | High | In the lactating mammary gland, ZIP3 (SLC39A3) is primarily localized to the luminal membrane of secretory mammary cells. ZIP3-null mice show higher zinc concentration in secreted milk, indicating that ZIP3 functions in reuptake of zinc from the alveolar lumen back into the mammary cell rather than in import of zinc from maternal circulation. ZIP3-null mammary glands also show altered tissue architecture, increased apoptosis, and reduced gland weight. | PMID:19458277 | American journal of physiology. Regulatory, integrative and comparative physiology |
| 2011 | High | SLC39A3 (ZIP1 and ZIP3) are predominantly expressed in the hippocampus. In ZIP1,3-deficient mice, passive zinc uptake into CA1 neurons (isolated by NMDA receptor and voltage-gated calcium channel blockade) was slowed, and CA1 neurodegeneration following kainic acid-induced seizures was greatly attenuated, establishing these transporters as mediators of zinc entry contributing to excitotoxic neurodegeneration. | PMID:21209194 | The Journal of neuroscience : the official journal of the Society for Neuroscience |
| 2011 | Medium | ZIP3 transporter and RREB1 transcription factor are consistently downregulated in pancreatic adenocarcinoma compared to normal ductal/acinar epithelium, where ZIP3 is identified as the basal membrane zinc uptake transporter. ZIP3 gene expression is silenced in adenocarcinoma, accompanied by major zinc loss. RREB1 downregulation co-occurs with ZIP3 loss. | PMID:21613827 | Cancer biology & therapy |
| 2012 | Medium | RREB1 regulates ZIP3 expression in pancreatic cells; knockdown of RREB1 reduces ZIP3 expression in Panc1 cells, and both RREB1 and ZIP3 are downregulated concurrently in pancreatic intraepithelial neoplasia (PanIN) lesions, indicating this regulatory relationship is an early event in pancreatic carcinogenesis. | PMID:22427155 | Journal of gastrointestinal cancer |
| 2014 | Medium | ZIP3 is required for zinc accumulation in pancreatic cells and for zinc-mediated inhibition of cell proliferation. RREB1 functions as a positive transcriptional regulator of ZIP3 expression in pancreatic cells. Exposure of Panc1 cells to physiological zinc concentrations increases zinc uptake and accumulation via ZIP3, inhibiting cell proliferation. | PMID:25050557 | Cancer biology & therapy |
| 2020 | Medium | MTF-1 (metal-responsive transcription factor-1) and RREB1 directly bind functional response elements in the ZIP3 promoter to regulate its transcription. Low zinc increases MTF-1 binding to its site at -1327/-1343 bp on the ZIP3 promoter, while high zinc increases RREB1-mediated transcriptional activation via the -248/-267 bp RREB1 binding site. These are direct regulatory inputs on ZIP3 expression in response to zinc status. | PMID:32858813 | International journal of molecular sciences |
| 2022 | High | In adult mouse hippocampus, ZIP3 (SLC39A3) is primarily localized to the stratum lucidum (mossy fiber terminals of dentate gyrus granule cells), distinct from ZIP1 which localizes to CA3 stratum pyramidale. ZIP3 silencing in vivo reduced zinc influx into dentate gyrus granule cells. In vivo silencing of ZIP3 (but not ZIP1) protected CA3 neurons from neurodegeneration following kainate-induced seizures, establishing ZIP3 as the transporter responsible for zinc re-uptake at the mossy fiber synapse into presynaptic granule cells. | PMID:35169020 | The Journal of neuroscience : the official journal of the Society for Neuroscience |
| 2023 | High | Loss of ZIP1 and ZIP3 in platelets results in increased free (FluoZin3-stainable) intracellular zinc that is released less efficiently upon thrombin stimulation. ZIP1/3-deficient platelets show hyperactivation in response to GPCR agonists (thrombin) but not ITAM-coupled receptor agonists, resulting in enhanced aggregation, larger thrombus volume ex vivo, and faster in vivo thrombus formation. Augmented GPCR responses are accompanied by enhanced Ca2+, PKC, CaMKII, and ERK1/2 signaling. | PMID:37359521 | Frontiers in immunology |
| 2026 | High | ZIP3 (SLC39A3) is required for the encephalitogenic function of pathogenic Th17 (pTh17) cells in EAE. When ectopically expressed, ZIP3 localizes predominantly to the Golgi apparatus. Deletion of Slc39a3 decreases cytosolic zinc levels selectively in pTh17 cells (not non-polarized CD4+ T cells), increases susceptibility to apoptosis, and reduces CD69 expression, without affecting proliferation or cytokine production. In vivo, Slc39a3 deletion in pTh17 cells reduces CNS leukocyte infiltration and EAE severity. | PMID:41547159 | Journal of trace elements in medicine and biology |

## Citations

- PMID:15634741
- PMID:15964816
- PMID:16652366
- PMID:19458277
- PMID:21209194
- PMID:21613827
- PMID:22427155
- PMID:25050557
- PMID:32858813
- PMID:35169020
- PMID:37359521
- PMID:41547159
