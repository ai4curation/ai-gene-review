---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ARRB1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P49407
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 25
citation_count: 23
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ARRB1 (human)

## Current model (mechanistic narrative)

ARRB1 (β-arrestin 1) is a multifunctional adaptor/scaffold that, beyond its canonical role in quenching G-protein-coupled receptor signaling, acts as a context-dependent regulator of autophagy, transcription, metabolism, and cell survival across diverse tissues [PMID:24988431, PMID:21212384, PMID:24837709]. In its founding function it binds phosphorylated active receptors to terminate signaling: arrestin short isoforms bind both inactive and active phosphorylated rhodopsin/opsin and quench transducin activation on a subsecond timescale [PMID:12194979], and arrestin-mediated receptor deactivation operates in the same pathway as PP2A-dependent rhodopsin dephosphorylation to sustain photoreceptor viability [PMID:35861670]. Structural and biophysical work on the mGluR8–β-arrestin1 complex defines a steric desensitization mechanism in which β-arrestin1 stabilizes active receptor conformations through combined 'tail' and 'core' interactions. ARRB1 nucleates autophagosome formation by interacting with BECN1/Beclin 1 and PIK3C3/Vps34, promoting their assembly and PIK3C3 kinase activity under ischemic stress in neurons [PMID:24988431] and in nucleus pulposus cells [PMID:38838859]; in HBV-related hepatocellular carcinogenesis ARRB1 couples with HBx and LC3 to drive autophagic flux and CDK2–CCNE1-dependent G1/S transition [PMID:33866937]. ARRB1 also translocates to the nucleus, where it binds E2F transcription factors with EP300 to activate survival/proliferative genes (CDC6, TYMS, BIRC5) and SCF/c-Kit ligand downstream of nicotine [PMID:21212384, PMID:25401222], and maps genome-wide to regulate HIF1A targets SDHA and FH to drive aerobic glycolysis [PMID:24837709]. As a metabolic and signaling hub it tunes glycolytic versus oxidative flux via MPC1 and GLUT1 [PMID:33920080], scaffolds PI3K/Akt downstream of EP4 to protect mucosal integrity [PMID:28432343], facilitates Golgi-directed maturation of pro-GDF15 [PMID:31857195], and suppresses stress signaling by binding ASK1 to block TRAF6-mediated K6-polyubiquitination [PMID:32445435] and by binding p-eIF2α to inhibit the ATF4–CHOP ER stress axis [PMID:38252352]. ARRB1 promotes NOTCH1 ubiquitination and degradation through a DTX1 complex, functioning as a tumor suppressor in T-ALL [PMID:31822496]. Its activity is itself controlled by post-translational modification and transcriptional regulation: P300-mediated lactylation at K195 upregulates S100A9 and drives mitochondrial dysfunction after subarachnoid hemorrhage [PMID:40445496], and EHMT2-deposited H3K9me2 silences ARRB1 to derepress Hedgehog signaling [PMID:38573544].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060090 molecular adaptor activity, GO:0098772 molecular function regulator activity, GO:0140110 transcription regulator activity, GO:0042393 histone binding
- **localization:** GO:0005634 nucleus, GO:0005829 cytosol, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-9612973 Autophagy, R-HSA-74160 Gene expression (Transcription), R-HSA-162582 Signal Transduction, R-HSA-1430728 Metabolism, R-HSA-392499 Metabolism of proteins
- **partners:** BECN1, PIK3C3, E2F1, NOTCH1, DTX1, ASK1, MAP1LC3, GNAI1
- **complexes:** BECN1-PIK3C3 autophagic core complex, ARRB1-NOTCH1-DTX1 complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2014 | High | ARRB1 interacts with BECN1/Beclin 1 and PIK3C3/Vps34 (two major components of the BECN1 autophagic core complex) under ischemic (OGD) but not normal conditions in neurons, and loss of ARRB1 impairs the BECN1-PIK3C3 interaction and reduces PIK3C3 kinase activity, thereby suppressing autophagosome formation and promoting neuronal apoptosis/necrosis in cerebral ischemia. | PMID:24988431 | Autophagy |
| 2011 | High | Nicotine induces nuclear translocation of ARRB1 in NSCLC cells; nuclear ARRB1 binds E2F transcription factors and, together with EP300 and acetylated histone H3, occupies promoters of E2F-regulated survival/proliferative genes (CDC6, TYMS, BIRC5), driving their transcriptional activation and mediating nicotine's mitogenic and antiapoptotic effects. | PMID:21212384 | Journal of the National Cancer Institute |
| 2014 | High | Nuclear ARRB1 in prostate cancer cells regulates HIF1A transcriptional activity under normoxic conditions (pseudohypoxia) by controlling the expression of succinate dehydrogenase A (SDHA) and fumarate hydratase (FH), thereby shifting cellular metabolism toward aerobic glycolysis; this was established by genome-wide chromatin binding mapping (ChIP-seq) combined with gene expression profiling. | PMID:24837709 | The EMBO journal |
| 2019 | High | ARRB1 interacts with GDF15 precursor (pro-GDF15) and facilitates its transportation to the Golgi apparatus for cleavage and maturation; loss of ARRB1 impairs this process, reduces mature GDF15, and accelerates NASH, while re-expression of ARRB1 together with pro-GDF15 overexpression is synergistically protective. | PMID:31857195 | Journal of hepatology |
| 2019 | High | ARRB1 promotes NOTCH1 ubiquitination and degradation in T-ALL cells through simultaneous interactions with NOTCH1 and the E3 ubiquitin ligase DTX1, acting as a tumor suppressor; this function is suppressed by oncomiR miR-223 which targets the 3'-UTR of ARRB1. | PMID:31822496 | Cancer research |
| 2021 | High | ARRB1 interacts with HBx and the autophagic scaffold protein MAP1LC3/LC3, promoting autophagic flux and autophagosome formation; this ARRB1-mediated autophagy drives cell cycle progression by maintaining CDK2 phosphorylation and CDK2-CCNE1 complex activity, thereby promoting G1/S transition in HBV-related hepatocellular carcinogenesis. | PMID:33866937 | Autophagy |
| 2020 | High | ARRB1 directly interacts with ASK1 in hepatocytes and inhibits TRAF6-mediated Lysine 6-linked polyubiquitination of ASK1, preventing ASK1 activation and downstream signaling during hepatic ischemia/reperfusion injury; inhibition of ASK1 abolished the disruptive effect of ARRB1 deficiency, confirming ASK1 as a required effector of ARRB1 function. | PMID:32445435 | Journal of cellular and molecular medicine |
| 2024 | Medium | ARRB1 directly binds phosphorylated eIF2α (p-eIF2α) and eIF2α, as shown by co-immunoprecipitation, and this interaction inhibits ER stress signaling (p-eIF2α-ATF4-CHOP axis) and downstream apoptosis (cleaved caspase-3) in APAP-induced hepatotoxicity. | PMID:38252352 | Cell biology and toxicology |
| 2021 | Medium | ARRB1 knockout in bladder cancer stem cell-like cells decreases glycolytic rate and induces metabolic reprogramming toward oxidative phosphorylation by increasing mitochondrial pyruvate carrier MPC1 protein levels and reducing GLUT1 protein levels and glucose uptake; ARRB1 overexpression in KO cells reverses this phenotype. | PMID:33920080 | Cancers |
| 2017 | Medium | EP4 receptor activation by PGE2 upregulates β-arrestin1 (ARRB1), which in turn scaffolds PI3K/Akt signaling to protect colonic mucosal integrity; ARRB1-deficient mice show markedly downregulated PI3K and p-Akt expression during DSS-induced colitis. | PMID:28432343 | Scientific reports |
| 2021 | Medium | ET-1 activates ETA/ETB receptors to trigger mesothelial-to-mesenchymal transition (MMT) via β-arrestin1-dependent MAPK and NF-kB pathways; silencing of β-arrestin1 impairs ET-1-induced MC proliferation, upregulation of mesenchymal markers (fibronectin, α-SMA, N-cadherin, vimentin), NF-kB-dependent Snail activity, and SOC transmesothelial migration. | PMID:34926453 | Frontiers in cell and developmental biology |
| 2025 | Medium | P300 mediates lactylation of ARRB1 at lysine 195 following subarachnoid hemorrhage, increasing ARRB1 protein expression and upregulating S100A9, which promotes mitochondrial dysfunction and neuronal apoptosis; a K195R mutation abolishes this effect, and P300 knockdown is rescued by ARRB1 overexpression. | PMID:40445496 | Neurochemical research |
| 2025 | Medium | ARRB1 is identified as an essential adaptor for patchouli alcohol (PA)-induced autophagic cell death in NSCLC; PA specifically disrupts the GNAI1-ARRB1 protein-protein interaction (confirmed by DARTS, CETSA, molecular docking), and loss of ARRB1 abolishes downstream inhibition of ERK/JAK2-STAT3/mTOR pro-survival pathways. | PMID:42088441 | International journal of biological sciences |
| 2025 | Medium | ARRB1 nuclear translocation in lung epithelial cells is induced by simulated space radiation and/or microgravity via changes in intracellular calcium concentration, which promotes CAMK2G-ARRB1 interaction; nuclear ARRB1 then enhances CA9 transcriptional activity to facilitate malignant transformation. | PMID:41339621 | NPJ microgravity |
| 2025 | Medium | ARRB1 transcriptionally activates NPAS2 by binding to sites within the NPAS2 promoter region; this ARRB1-NPAS2 axis promotes malignant behaviors and glycolysis in lung adenocarcinoma cells, as NPAS2 knockdown effects are partially restored by ARRB1 overexpression. | PMID:38584327 | Clinical and experimental pharmacology & physiology |
| 2024 | Medium | EHMT2 epigenetically suppresses ARRB1 transcription by binding the ARRB1 promoter and depositing H3K9me2 modification; reduced ARRB1 in turn fails to inhibit the Hedgehog pathway (GLI1, PTCH1), promoting OSCC cancer stem cell properties; ARRB1 overexpression counteracts EHMT2-driven Hedgehog activation. | PMID:38573544 | Molecular biotechnology |
| 2024 | Medium | ARRB1 interacts with Beclin 1 (BECN1) in nucleus pulposus cells, and ARRB1 knockdown suppresses formation of the Beclin1-PIK3C3 core complex, impairing autophagic flux; ARRB1 overexpression promotes autophagy, reduces extracellular matrix degradation and apoptosis, and delays IVDD progression in rats. | PMID:38838859 | Biochimica et biophysica acta. Molecular cell research |
| 2002 | High | The arrestin splice variant p44 (Arr1-370A) and truncated Arr(3-367) bind not only phosphorylated active rhodopsin but also inactive phosphorylated rhodopsin and opsin, making them membrane-bound in the dark (unlike full-length arrestin); upon photoexcitation these short arrestins are handed over from inactive to active phosphorylated rhodopsin and quench Gt activation on a subsecond timescale. | PMID:12194979 | The Journal of biological chemistry |
| 2022 | Medium | In rod photoreceptors lacking Arr1 (arrestin), PP2A deficiency accelerates retinal degeneration and further reduces maximal rod photoresponse amplitude; this genetic epistasis demonstrates that PP2A-mediated rhodopsin dephosphorylation acts in the same pathway as Arr1-mediated receptor deactivation, and that both are required for rod photoreceptor viability. | PMID:35861670 | Investigative ophthalmology & visual science |
| 2025 | High | Cryo-EM structures of mGluR8 complexed with β-arrestin1 reveal transducer-specific active states of mGluR8; single-molecule FRET shows β-arr1 stabilizes active mGluR8 conformations; mGluRs couple to β-arr1 with 2:1 or 2:2 stoichiometry via combined 'tail' and 'core' interactions; molecular dynamics supports a steric desensitization mechanism involving interactions with both subunits and the lipid bilayer. | — | bioRxiv |
| 2025 | Low | All-atom molecular dynamics simulations show that V2Rpp engages β-arr1 more stably than β-arr2, with isoform-specific residue contacts triggering distinct allosteric conformational changes including differential interdomain rotations; β-arr1 shows stronger allosteric coupling between V2Rpp and c-edge loop 2, consistent with enhanced membrane association of β-arr1. | — | bioRxiv |
| 2016 | Medium | ARRB1 overexpression in NSCLC cells enhances activation of ATR and Chk1 kinases and increases γH2AX phosphorylation following treatment with DNA-damaging agents (cisplatin, etoposide), leading to increased DNA damage and apoptosis; ARRB1 knockdown abrogates this DNA damage response. | PMID:28035404 | Oncology reports |
| 2014 | Medium | ARRB1 is required for nicotine-induced upregulation of stem cell factor (SCF/c-Kit ligand) in NSCLC cells via E2F1; depletion of ARRB1 or E2F1 abrogates nicotine-promoted self-renewal of side-population (SP) stem-like cells, and E2F1 directly induces SCF transcription. | PMID:25401222 | Oncotarget |
| 2025 | Medium | ARRB1-Δexon13 splice isoform (lacking exon 13) binds glycolytic proteins ENO1 and ALDOA and regulates glycolysis in glioblastoma cells more potently than the full-length ARRB1-OE isoform; inhibition of glycolysis with 2-DG suppresses the malignancy-promoting effects of ARRB1-Δexon13. | PMID:40486495 | Biochemistry and biophysics reports |
| 2025 | Medium | Association of IGF1R with ARRB1 peaks at 60 min of Aβ treatment in neuronal cells, coinciding with maximal pERK activity; ARRB1 knockdown in IGF1R-overexpressing cells reduces cAMP, indicating that the IGF1R-ARRB1 interaction contributes to cAMP regulation under Aβ conditions; IGF1R inhibitor PPP blocks the IGF1R-ARRB1 interaction and alters ERK/cAMP status. | PMID:39969678 | Molecular neurobiology |

## Citations

- PMID:12194979
- PMID:21212384
- PMID:24837709
- PMID:24988431
- PMID:25401222
- PMID:28035404
- PMID:28432343
- PMID:31822496
- PMID:31857195
- PMID:32445435
- PMID:33866937
- PMID:33920080
- PMID:34926453
- PMID:35861670
- PMID:38252352
- PMID:38573544
- PMID:38584327
- PMID:38838859
- PMID:39969678
- PMID:40445496
- PMID:40486495
- PMID:41339621
- PMID:42088441
