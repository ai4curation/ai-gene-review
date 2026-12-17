---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/GBP5
affinage_run_date: 2026-06-10T01:55:21
uniprot_accession: Q96PP8
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 18
citation_count: 18
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for GBP5 (human)

## Current model (mechanistic narrative)

GBP5 is an IFN-γ-inducible large GTPase that functions as a selective rheostat for NLRP3 inflammasome assembly, promoting caspase-1 maturation and IL-1β/IL-18 release in response to soluble priming agents and pathogenic bacteria but not crystalline stimuli [PMID:22461501]. Across multiple tissue contexts this inflammasome-promoting activity drives pathology—chondrocyte pyroptosis and matrix degradation in osteoarthritis [PMID:38229660], macrophage-driven intestinal inflammation [PMID:38903915], cardiomyocyte pyroptosis after myocardial infarction [PMID:40636987], and hepatocyte death in liver injury [PMID:34958688, PMID:34042221]. GBP5 also amplifies inflammatory and interferon signaling by binding NEMO to enhance NF-κB-dependent antiviral and proinflammatory output during influenza infection [PMID:28376501] and by binding STAT1 directly to facilitate its nuclear translocation and downstream cytokine expression, acting as a STAT1 co-activator rather than a direct transcription factor [PMID:40055493]. A C-terminal prenylation/isoprenylation motif governs Golgi/membrane localization and is required for antiviral activity: GBP5 restricts RSV by bridging the host protein KRT9 to the RSV SH viroporin to drive SH secretion, a function dependent on the C-terminus but independent of GTPase activity, and the same motif controls rhabdovirus restriction [PMID:32796072, PMID:39835811, PMID:42013170]. GBP5 transcription is activated by IRF1, BATF, and HDAC3 and repressed by ERRγ, all acting at the GBP5 promoter [PMID:34042221, PMID:38229660, PMID:38903915, PMID:40636987]. In tumor settings GBP5 promotes malignancy through the Src/ERK1/2/MMP3 axis in glioblastoma [PMID:33608513] and through IFN-γ/STAT1- and TNF-α/NF-κB-linked programs in breast and gastric cancer [PMID:33916322, PMID:37168340]. RSV counteracts GBP5 by inducing the E3 ligase DZIP3, which targets GBP5 for K48-linked ubiquitination and proteasomal degradation [PMID:32796072].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0003924 GTPase activity, GO:0060089 molecular transducer activity, GO:0098772 molecular function regulator activity, GO:0060090 molecular adaptor activity
- **localization:** GO:0005794 Golgi apparatus
- **pathway (Reactome):** R-HSA-168256 Immune System, R-HSA-162582 Signal Transduction, R-HSA-5357801 Programmed Cell Death
- **partners:** NEMO, STAT1, KRT9, DZIP3
- **complexes:** NLRP3 inflammasome

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2012 | High | GBP5 promotes selective NLRP3 inflammasome assembly and activation in response to pathogenic bacteria and soluble (but not crystalline) inflammasome priming agents. Gbp5-knockout mice showed pronounced caspase-1 and IL-1β/IL-18 cleavage defects in vitro and impaired Nlrp3-dependent inflammatory responses in vivo, establishing GBP5 as a non-NLR/ALR rheostat for NLRP3 inflammasome activation. | PMID:22461501 | Science |
| 2017 | Medium | GBP5 inhibits influenza A virus replication by interacting with the NF-κB-essential modulator (NEMO) complex and stimulating NF-κB signaling, thereby enhancing expression of virus-induced interferon and IFN-related effectors as well as proinflammatory factors (IL-6, IL-8, TNF-α, COX-2, iNOS). | PMID:28376501 | Journal of innate immunity |
| 2020 | High | GBP5 inhibits RSV replication by promoting secretion/release of the RSV small hydrophobic (SH) viroporin protein from cells. The C-terminal prenylation/isoprenylation motif is required for Golgi localization of GBP5, and GBP5-C583A or GBP5-ΔC mutants that lose Golgi localization cannot inhibit RSV. GTPase activity is dispensable for RSV inhibition. RSV G protein counteracts GBP5 by upregulating the E3 ubiquitin ligase DZIP3, which induces GBP5 degradation via K48 ubiquitination and the proteasomal pathway. | PMID:32796072 | Journal of virology |
| 2021 | Medium | GBP5 drives glioblastoma malignancy via activation of the Src/ERK1/2/MMP3 signaling axis. GBP5 overexpression promoted proliferation, migration, and invasion of GBM cells in vitro and in vivo, while GBP5 silencing had opposite effects; the Src/ERK1/2/MMP3 pathway was identified as essential for these effects. | PMID:33608513 | Cell death & disease |
| 2021 | Medium | GBP5 knockdown in TNBC cells suppresses cellular migration and inhibits the IFN-γ/STAT1 and TNF-α/NF-κB signaling axes, and reduces PD-L1 expression, demonstrating that GBP5 promotes metastatic potential and immune evasion in TNBC via these signaling pathways. | PMID:33916322 | Biomedicines |
| 2022 | High | GBP5 induces hepatocyte apoptosis through activation of both the calpain/caspase-12/caspase-3 (intrinsic) and TNFα/caspase-8/caspase-3 (extrinsic) apoptosis pathways. Liver-specific GBP5 overexpression was sufficient to induce liver injury and inflammation; Gbp5 knockout ameliorated GalN/LPS-induced liver injury. GBP5 expression depends at least partially on NIK/NF-κB2 signaling. | PMID:34958688 | FASEB journal |
| 2021 | Medium | BATF directly transcriptionally activates GBP5 expression, and GBP5 overexpression promotes NLRP3 inflammasome activation and production of pro-inflammatory cytokines leading to hepatocyte cell death in LPS-induced liver injury. | PMID:34042221 | FASEB journal |
| 2023 | Medium | IRF1 binds to the GBP5 promoter region and transcriptionally enhances GBP5 expression, as confirmed by dual luciferase reporter and ChIP assays. GBP5 then promotes NLRP3 inflammasome-mediated chondrocyte pyroptosis, extracellular matrix degradation, and IL-1β/IL-18 production in osteoarthritis. | PMID:38229660 | Journal of orthopaedic translation |
| 2023 | Medium | GBP5 is regulated by the IFNγ-JAK1-STAT1 axis and induces CXCL8 expression in gastric cancer cells; CXCL8 in turn activates JAK1-STAT1 signaling to form a positive feedback loop promoting gastric cancer cell proliferation and migration. | PMID:37168340 | American journal of cancer research |
| 2023 | Medium | Sinomenine (SIN) directly binds GBP5 (KD = 3.486 µM), as shown by solvent-induced protein precipitation, proteomics, molecular docking, and binding affinity assays, and suppresses NLRP3 pathway activity via GBP5/P2X7R-NLRP3 signaling. | PMID:37482570 | Acta pharmacologica Sinica |
| 2025 | High | GBP5 binds directly to STAT1 and facilitates its nuclear translocation, thereby enhancing expression of STAT1 itself and its downstream effectors (including cytokines driving ILC expansion). GBP5 does not directly drive gene transcription but acts as a co-activator of STAT1 signaling. Loss of Gbp5 reduced colonic inflammation and decreased ILC numbers in colitis mice; STAT1 overexpression reversed the reduced cytokine expression caused by GBP5 deficiency. | PMID:40055493 | Communications biology |
| 2024 | Medium | HDAC3 transcriptionally regulates IFN-γ-induced GBP5 expression in CX3CR1-positive macrophages; HDAC3 overexpression upregulates GBP5 promoter reporter activity, and HDAC3 inhibition decreases GBP5 transcription. GBP5 in turn mediates NLRP3 inflammasome activation in macrophages driving intestinal inflammation. | PMID:38903915 | International journal of medical sciences |
| 2025 | Medium | ERRγ binds to the GBP5 promoter and inhibits GBP5 transcription in cardiomyocytes; cardiomyocyte-specific ERRγ overexpression reduced NLRP3 inflammasome assembly and pyroptosis, and these protective effects were reversed by GBP5 overexpression, establishing GBP5 as a direct downstream target of ERRγ in post-MI inflammation. | PMID:40636987 | FASEB journal |
| 2025 | High | KRT9 (keratin 9) is required for GBP5-mediated anti-RSV activity. Affinity mass spectrometry identified KRT9 as a GBP5-interacting protein; a direct interaction between KRT9 and GBP5 (but not between KRT9 and RSV-SH) was confirmed. GBP5 acts as a bridge between KRT9 and RSV-SH to trigger RSV-SH transport/secretion. The GBP5 C-terminal domain (required for this interaction) explains why C583A and ΔC mutants cannot inhibit RSV. KRT1, KRT5, and KRT6C did not affect the GBP5 anti-RSV process. | PMID:39835811 | Journal of virology |
| 2025 | Medium | GBP5 overexpression enhances CD73 expression via HIF-1α-dependent transcriptional activation (confirmed by dual-luciferase reporter assay), establishing a GBP5→HIF-1α→CD73→adenosine→cAMP/p-CREB compensatory anti-inflammatory feedback loop that partially restrains NLRP3-driven inflammation in acute lung injury. GBP5 knockdown suppressed both NLRP3 inflammasome activation and CD73/ADORA2A expression. | PMID:42174290 | Inflammation |
| 2002 | Medium | Murine GBP5 encodes a 590-aa protein with GTP-binding motifs identical to human GBP1 and a C-terminal isoprenylation sequence. An alternatively spliced isoform lacking the second GTP-binding motif and differing at the C-terminus was also identified. The gene is located on chromosome 3 near MuGBP-2 and MuGBP-3. | PMID:12396730 | Journal of interferon & cytokine research |
| 2004 | Medium | Human GBP5 is expressed as at least three splicing variants (GBP-5a, -5b, -5ta) encoding two distinct proteins. GBP-5ta lacks the C-terminal isoprenylation site (truncated by 97 aa). Protein expression in normal tissues is restricted to peripheral blood monocytes. IFN-γ treatment did not alter GBP-5ta or GBP-5a/b protein expression in CTCL cell lines. | PMID:15175044 | Journal of investigative dermatology |
| 2026 | Medium | Loss of the GBP5 prenylation/isoprenylation motif in Pipistrellus/Eptesicus bat lineages is associated with altered GBP5 subcellular localization and loss of antiviral restriction against rhabdoviruses. Resurrection of the prenylation motif in Eptesicus fuscus GBP5 restored subcellular localization but not complete antiviral activity, indicating that the C-terminal prenylation motif governs Golgi/membrane localization and partial antiviral function, but additional determinants are required for full restriction. | PMID:42013170 | PLoS biology |

## Citations

- PMID:12396730
- PMID:15175044
- PMID:22461501
- PMID:28376501
- PMID:32796072
- PMID:33608513
- PMID:33916322
- PMID:34042221
- PMID:34958688
- PMID:37168340
- PMID:37482570
- PMID:38229660
- PMID:38903915
- PMID:39835811
- PMID:40055493
- PMID:40636987
- PMID:42013170
- PMID:42174290
