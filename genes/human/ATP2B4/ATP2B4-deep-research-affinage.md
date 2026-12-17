---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP2B4
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P23634
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 21
citation_count: 21
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP2B4 (human)

## Current model (mechanistic narrative)

ATP2B4 (PMCA4) is a plasma-membrane Ca2+-extrusion ATPase that acts as the dominant pump clearing cytosolic Ca2+ in multiple cell types and, in parallel, serves as a membrane scaffold organizing Ca2+-signaling microdomains [PMID:15178683, PMID:21965681, PMID:28714864]. Its primary transcript is alternatively spliced into PMCA4a and PMCA4b, which differ in their C-terminal regulatory domain and show distinct tissue distributions and basal activities [PMID:1531651]; during sperm maturation an a/b isoform switch tunes Ca2+ turnover [PMID:21187283]. In sperm, PMCA4 localizes to the principal piece alongside CatSper, and its loss causes Ca2+ overload and failure of hyperactivated motility, producing male infertility [PMID:15178683], while it also forms a Ca2+-dependent quaternary complex with eNOS, nNOS, and Caveolin1 that restrains nitrosative stress [PMID:28247940]. In cardiomyocytes it tethers nNOS to a caveolar microdomain, where its delocalization shifts local cGMP/cAMP balance to raise contractility [PMID:21965681, PMID:23880607]. Beyond pumping, PMCA4 couples Ca2+ handling to proliferation and differentiation programs: its efflux activity drives G1-phase progression in vascular smooth muscle through splice-variant-specific control of Cyclin D1 and AP-2β [PMID:24448801], and in cancer cells it restrains migration, EMT via an NFATc1–ZEB1 axis, and macropinocytosis, and modulates apoptosis and DNA-damage responses [PMID:32860837, PMID:31963119, PMID:38597132, PMID:42185253]. An erythroid-specific enhancer and regulatory non-coding variants set ATP2B4 expression in red blood cells, controlling RBC Ca2+ homeostasis [PMID:28714864, PMID:35563239, PMID:28216081]. A familial spastic paraplegia-associated R268Q missense mutation reduces Ca2+ extrusion capacity, linking PMCA4 dysfunction to disease [PMID:25798335].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005215 transporter activity, GO:0140657 ATP-dependent activity, GO:0016787 hydrolase activity, GO:0060090 molecular adaptor activity
- **localization:** GO:0005886 plasma membrane, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-162582 Signal Transduction, R-HSA-1640170 Cell Cycle, R-HSA-5653656 Vesicle-mediated transport, R-HSA-5357801 Programmed Cell Death
- **partners:** NNOS, ENOS, CAV1, CD147, GAT3, CALMODULIN, ELAVL1
- **complexes:** PMCA4-eNOS-nNOS-Caveolin1 quaternary complex, PMCA4/GAT3/calmodulin lipid-raft complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2004 | High | PMCA4 (ATP2B4) is localized to the principal piece of the sperm tail, co-localizing with the CatSper Ca2+ channel, and its loss in Pmca4-/- mice causes failure to achieve hyperactivated sperm motility and male infertility despite normal spermatogenesis; increased mitochondrial condensation in null sperm indicated Ca2+ overload, consistent with PMCA4's role as the dominant Ca2+ extrusion pump in sperm. | PMID:15178683 | The Journal of biological chemistry |
| 1992 | High | PMCA4 primary transcripts are alternatively spliced to produce at least two isoforms (PMCA4a and PMCA4b); PMCA4b contains an inserted exon after the calmodulin-binding domain that shifts the reading frame, truncating the C-terminal regulatory domain; each splice variant shows distinct tissue distribution with PMCA4a present in all tissues and PMCA4b restricted to excitable tissues. | PMID:1531651 | The Journal of biological chemistry |
| 2001 | High | PMCA4 is required for TNF-induced cell death in L929 cells; retrovirus-insertion mutagenesis of PMCA4 caused abnormally elevated intracellular Ca2+ following TNF stimulation, which promoted lysosome exocytosis and inhibited the TNF-induced increase in volume of acidic compartments (VAC), thereby conferring resistance to TNF-induced death. | PMID:11713265 | Molecular and cellular biology |
| 2011 | High | PMCA4 acts as a structural scaffold that tethers neuronal NOS (nNOS) to a caveolar microdomain in cardiomyocytes; in PMCA4-/- hearts >36% of membrane-associated nNOS is delocalized to the cytosol, reducing microdomain cGMP, decreasing PDE2 activity, elevating local cAMP, increasing L-type Ca2+ channel activity and ryanodine receptor phosphorylation, and thereby increasing cardiac contractility. | PMID:21965681 | The Journal of biological chemistry |
| 2017 | High | ATP2B4 is the primary Ca2+ extrusion pump in red blood cells; an erythroid-specific enhancer drives its expression, and CRISPR-Cas9 deletion of this enhancer reduces ATP2B4 expression and causes abnormally elevated intracellular Ca2+ in erythroid cells; Atp2b4-/- mice display increased mean corpuscular hemoglobin concentration (MCHC). | PMID:28714864 | The Journal of clinical investigation |
| 2014 | High | Ca2+ efflux activity of PMCA4 is required for G1-phase progression in vascular smooth muscle cells (VSMCs); PMCA4 knockout VSMCs show impaired DNA synthesis and G1 arrest; PMCA4a and PMCA4b splice variants differentially regulate downstream mediators (AP-2β and p15/Cyclin D1 respectively) of cell cycle progression; a PMCA4b mutant with only 10% of normal Ca2+ efflux activity cannot rescue G1 arrest. | PMID:24448801 | The Journal of biological chemistry |
| 2017 | High | PMCA4 physically associates with eNOS and nNOS in sperm; Co-IP and FRET show PMCA4 forms a quaternary complex with eNOS, nNOS, and Caveolin1 in a Ca2+-dependent manner; in Pmca4-/- sperm, NOS activity and peroxynitrite levels are elevated ~2-fold, causing increased apoptosis in germ cells and asthenospermia. | PMID:28247940 | Journal of cellular physiology |
| 2016 | Medium | CD147 interacts with PMCA4 via its transmembrane domain and Ig-like domain II; this interaction is required for CD147-dependent inhibition of IL-2 expression in T cells via a calcium-independent mechanism; CD147 does not control membrane localization of PMCA4. | PMID:26729804 | Journal of immunology |
| 2015 | Medium | The familial spastic paraplegia-associated R268Q missense mutation in PMCA4 reduces Ca2+ extrusion capacity; SH-SY5Y neuroblastoma cells overexpressing R268Q PMCA4 show significantly higher cytosolic Ca2+ surge after depolarization and elevated steady-state Ca2+ after SERCA inhibition compared with wild-type PMCA4. | PMID:25798335 | Brain and behavior |
| 2010 | Medium | During sperm maturation in the bovine epididymis, PMCA4 splice variants switch from predominantly PMCA4b in testis/caput/corpus to predominantly PMCA4a in cauda epididymidis; PMCA4a (which has higher basal activity and is more effective at returning Ca2+ to resting levels) is transferred to sperm membranes in the cauda, suggesting this isoform switch facilitates the higher Ca2+ turnover needed for sperm to traverse the female genital tract. | PMID:21187283 | The Journal of biological chemistry |
| 2013 | Medium | PMCA4 is correctly targeted to the plasma membrane and co-localizes with caveolin-3 in cardiomyocytes; a PMCA4-GCaMP2 fusion construct directly monitors local Ca2+ dynamics near the pump, showing higher signal amplitude and faster decay than a pump-inactive mutant; β-adrenergic stimulation specifically enhances Ca2+ signals near active PMCA4. | PMID:23880607 | Journal of molecular and cellular cardiology |
| 2020 | Medium | PMCA4 inhibition in gastric cancer cells increases ZEB1 expression and promotes nuclear accumulation of NFATc1; EMT induced by PMCA4 knockdown is prevented by knockdown of NFATc1 or ZEB1, or by cyclosporine A treatment, placing PMCA4 upstream of an NFATc1-ZEB1 signaling axis that controls epithelial-mesenchymal transition. | PMID:32860837 | Biochimica et biophysica acta. Molecular cell research |
| 2020 | Medium | PDGF-BB signaling through MEK/ERK downregulates PMCA4 protein abundance in pulmonary arterial smooth muscle cells; PMCA4 suppression attenuates Ca2+ clearance after Ca2+ entry, promotes cell proliferation, and increases cell migration via focal adhesion formation; knockdown of PMCA4 in rats increases right ventricular systolic pressure and pulmonary artery wall thickness. | PMID:32966125 | American journal of physiology. Cell physiology |
| 2020 | Medium | PMCA4 knockdown in MIA PaCa-2 pancreatic cancer cells reduces cytosolic Ca2+ clearance, decreases cell migration, and sensitizes cells to apoptosis without affecting cell growth or major metabolic parameters. | PMID:31963119 | Cancers |
| 2024 | Medium | ATP2B4 (PMCA4) is required for EGF-induced macropinocytosis in A431 cells; ATP2B4 knockout inhibits ruffle closure and macropinosome formation without affecting ruffle formation, and reduces EGF-stimulated Ca2+ oscillations; this function depends on PMCA4 Ca2+ pump activity and is independent of C-terminal PDZ domain-binding motif interactions. | PMID:38597132 | Genes to cells |
| 2010 | Medium | PMCA4 is present in both detergent-resistant membrane (lipid raft/DRM) and detergent-soluble fractions of bovine sperm; it co-localizes with caveolin in the midpiece; Ca2+-ATPase activity in detergent-soluble fractions is more strongly enhanced by the seminal vesicle protein PDC-109 than in DRM fractions, indicating functional compartmentalization of PMCA4 in sperm membranes. | PMID:20050939 | International journal of andrology |
| 2022 | Medium | CRISPR/Cas9-mediated deletion of an ATP2B4 regulatory region containing five malaria-associated SNPs decreased ATP2B4 transcript and protein levels and increased intracellular Ca2+ concentration in K562 cells, demonstrating that these non-coding variants functionally regulate ATP2B4 expression. | PMID:35563239 | International journal of molecular sciences |
| 2017 | Medium | A minor haplotype in the predicted second promoter region of ATP2B4 correlates with significantly reduced PMCA4b protein levels in erythrocytes and lower Ca2+ extrusion capacity; no coding missense mutations were found, indicating the mechanism is transcriptional/regulatory rather than structural. | PMID:28216081 | Cell calcium |
| 2026 | Medium | ATP2B4 stabilizes ELAVL1 (HuR), which in turn maintains mRNA stability of histone H1.0; loss of ATP2B4 in pancreatic cancer cells causes histone H1.0 downregulation, chromatin decompaction, increased DNA damage, and enhanced radiosensitivity; this mechanism was identified by TurboID proximity labeling mass spectrometry and immunoprecipitation. | PMID:42185253 | Cell death discovery |
| 2025 | Medium | PMCA4 and GAT3 interact within lipid raft microdomains in glioma cells; PMCA4 knockdown increases resting Ca2+ and Ca2+ accumulation in lipid rafts, impairing glioma cell migration and invasion; GAT3 interacts with calmodulin (a key PMCA4 regulator), and long-term GABA treatment disrupts the PMCA4/GAT3 complex; GABA-stimulated Ca2+ events in lipid rafts drive CaMKII-dependent CREB phosphorylation at Ser133. | PMID:40580687 | Cell calcium |
| 2022 | Low | MM-derived exosomal miR-4261 is transferred to red blood cells and directly targets ATP2B4, downregulating PMCA4 expression; this causes calcium overload in RBCs, confirmed by dual-luciferase reporter assay establishing the miR-4261/ATP2B4 targeting relationship. | PMID:36091107 | Frontiers in oncology |

## Citations

- PMID:11713265
- PMID:15178683
- PMID:1531651
- PMID:20050939
- PMID:21187283
- PMID:21965681
- PMID:23880607
- PMID:24448801
- PMID:25798335
- PMID:26729804
- PMID:28216081
- PMID:28247940
- PMID:28714864
- PMID:31963119
- PMID:32860837
- PMID:32966125
- PMID:35563239
- PMID:36091107
- PMID:38597132
- PMID:40580687
- PMID:42185253
