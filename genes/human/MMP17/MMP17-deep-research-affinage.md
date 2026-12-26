---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/MMP17
affinage_run_date: 2026-06-10T02:59:50
uniprot_accession: Q9ULZ9
self_evaluation_pairwise: win
n_discoveries: 16
citation_count: 15
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for MMP17 (human)

## Current model (mechanistic narrative)

MMP17 (MT4-MMP) is a GPI-anchored, cell-surface matrix metalloproteinase that regulates tissue remodeling and stem-cell niche function through both proteolytic and non-catalytic scaffolding activities [PMID:10567400, PMID:25963716, PMID:34795242]. It is the first GPI-anchored MMP, attached to the membrane via a sequence-dependent GPI unit and releasable by PI-PLC, and is also shed by an endogenous metalloproteinase [PMID:10567400]. The enzyme matures through furin cleavage in the Golgi to a membrane-resident form, carries a single N-glycosylation site at Asn318, and its hemopexin domain harbors an intrinsic inhibitory signal that restrains trafficking and enzyme maturation [PMID:28531887, PMID:16686598]. At the surface it forms homophilic oligomers and is internalized by a clathrin-independent, CDC42/RhoA-dependent CLIC/GEEC route into early endosomes for autodegradation or recycling [PMID:26663028]. Catalytically, MT4-MMP has TNFα-convertase activity and a narrow ECM substrate range limited largely to fibrinogen/fibrin, and notably does not activate pro-MMP2, distinguishing it from other membrane-type MMPs; its activity is inhibited by TIMP-1, -2, and -3 [PMID:10799478]. Its physiological substrates include osteopontin, whose cleavage controls vascular smooth muscle cell maturation via JNK signaling such that loss of Mmp17 produces dysfunctional VSMCs and susceptibility to angiotensin-II-induced thoracic aortic aneurysm, and PERIOSTIN, whose cleavage by smooth-muscle-derived MMP17 supports BMP-antagonist supply, intestinal stem cell maintenance, YAP activity, and epithelial repair after injury [PMID:25963716, PMID:34795242]. A human R373H mutation that blocks MMP17 expression links the gene to the aortic vessel-wall phenotype [PMID:25963716]. Independently of proteolysis, MT4-MMP directly associates with EGFR to enhance EGFR phosphorylation and drive proliferation through CDK4/Rb [PMID:25320013]. In disease, tumor-derived (not host) MT4-MMP requires its catalytic activity to drive the angiogenic switch and metastasis, and it deficiency accelerates atherosclerosis through CCR5-dependent patrolling-monocyte recruitment [PMID:22262494, PMID:29500407].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016787 hydrolase activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005886 plasma membrane, GO:0005794 Golgi apparatus, GO:0005768 endosome
- **pathway (Reactome):** *(none)*
- **partners:** EGFR, TKS5, PDGFRA
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1999 | High | MT4-MMP (MMP17) is a GPI-anchored proteinase — the first GPI-anchored member of the MMP family. [3H]ethanolamine labeling incorporated into the GPI unit in a sequence-dependent manner, and phosphatidylinositol-specific phospholipase C treatment released MT4-MMP from the cell surface of transfected cells. MT4-MMP is also shed from the cell surface by an endogenous metalloproteinase. | PMID:10567400 | The Journal of biological chemistry |
| 1999 | Medium | The originally reported human MT4-MMP cDNA (Puente et al. 1996) lacked the full ORF and failed to express protein. A new major transcript with an extended open reading frame was identified by 5' RACE and encodes 67 and 71 kDa translation products — the functional MT4-MMP protein. | PMID:10471807 | FEBS letters |
| 2000 | High | Mouse MT4-MMP catalytic domain has TNF-alpha convertase activity: it efficiently cleaves a peptide spanning the pro-TNFα cleavage site, cleaves a GST-pro-TNFα fusion protein in vitro, and sheds pro-TNFα when co-transfected in COS-7 cells. However, it does not activate pro-MMP2 and shows very limited activity against ECM components except fibrinogen and fibrin. Catalytic activity is inhibited by TIMP-1, -2, and -3. | PMID:10799478 | The Journal of biological chemistry |
| 2000 | Medium | MT4-MMP expressed in COS-7 cells localizes to the cell surface but does not activate pro-MMP2, distinguishing it functionally from MT1-, MT2-, and MT3-MMP. | PMID:10799478 | The Journal of biological chemistry |
| 2005 | Medium | MT4-MMP is required for IL-1-induced aggrecanolysis in bovine cartilage explants. Blocking GPI-anchor synthesis with mannosamine (inhibiting MT4-MMP membrane anchoring) blocked IL-1-mediated aggrecan cleavage, MT4-MMP induction, and ADAMTS4 processing (p68→p53 conversion and release). This supports MT4-MMP-mediated processing of resident ADAMTS4 as the mechanism of aggrecanolysis. | PMID:15780640 | Osteoarthritis and cartilage |
| 2006 | High | The hemopexin domain of MT4-MMP, when substituted into MT1-MMP chimeras, blocks propeptide processing, prevents trafficking to the plasma membrane (retained in ER), and abolishes pro-MMP2 activation and gelatin degradation. The MT4-MMP hemopexin domain therefore carries an intrinsic inhibitory signal for enzyme maturation and trafficking. | PMID:16686598 | The Biochemical journal |
| 2007 | Medium | In vivo, MT4-MMP is expressed primarily in cerebrum, lung, spleen, intestine and uterus; specifically in neurons (cerebrum), smooth muscle cells (intestine, uterus), and macrophages (lung alveolar/intraperitoneal space). LPS-induced TNF-α release from MT4-MMP-null macrophages was not different from wild-type, and MT4-MMP mRNA was repressed by LPS stimulation — arguing against a dominant role as a TNFα sheddase in macrophages in vivo. | PMID:17825051 | Genes to cells : devoted to molecular & cellular mechanisms |
| 2012 | High | The proteolytic activity of MT4-MMP is required for its pro-angiogenic and pro-metastatic effects in breast cancer. Glutamic acid 249→Alanine active-site mutation abolished the MT4-MMP-induced angiogenic switch, tumor growth acceleration, and lung colonization. Tumor-derived (not host-derived) MT4-MMP drives angiogenesis; MT4-MMP-deficient host mice were unaffected. | PMID:22262494 | International journal of cancer |
| 2014 | Medium | MT4-MMP directly associates with EGFR at the cell surface and enhances EGFR phosphorylation in response to TGFα and EGF, driving cancer cell proliferation through CDK4 activation and retinoblastoma protein inactivation. These effects on proliferation and EGFR activation do not require MT4-MMP metalloprotease activity. | PMID:25320013 | Cancer research |
| 2015 | High | MMP17/MT4-MMP cleaves osteopontin, and this cleavage regulates vascular smooth muscle cell maturation via c-Jun N-terminal kinase (JNK) signaling during aorta wall development. Loss of Mmp17 in mice results in dysfunctional VSMCs and altered ECM, leading to increased susceptibility to angiotensin-II-induced thoracic aortic aneurysm. Re-expression of catalytically active Mmp17 or the N-terminal osteopontin fragment rescued part of the vessel-wall phenotype. | PMID:25963716 | Circulation research |
| 2016 | Medium | MT4-MMP forms homophilic complexes (oligomers and dimers) at the cell surface. It is internalized via the clathrin-independent carriers/GPI-enriched early endosomal compartments (CLIC/GEEC) pathway into early endosomes, where it is either autodegraded or recycled to the cell surface. Internalization was reduced by CDC42 or RhoA siRNA silencing but not by caveolin-1 or clathrin pathway inhibitors. | PMID:26663028 | The FEBS journal |
| 2017 | Medium | MT4-MMP in melanoma cells is processed by furin cleavage in the Golgi apparatus. The 69 kDa form is the intracellular precursor and the 58 kDa form is the mature protein present at the cell membrane. Asn318 was identified as the single N-glycosylation site of MT4-MMP. | PMID:28531887 | Cellular physiology and biochemistry |
| 2018 | High | MT4-MMP deficiency in mice increases adhesion of patrolling monocytes to inflamed endothelia, elevates Mafb+AIM+ macrophage accumulation at early atherosclerotic lesions, and accelerates atherosclerosis. MT4-MMP-null Mafb+AIM+ macrophages show higher AIM and CD36 expression, increased resistance to apoptosis, and avid acLDL binding. CCR5 inhibition blocks the enhanced recruitment of MT4-MMP-null patrolling monocytes and alleviates atherosclerosis acceleration. | PMID:29500407 | Nature communications |
| 2019 | Medium | MT4-MMP promotes invadopodia formation and amoeboid-like cell movement in head and neck cancer cells. Mechanistically, MT4-MMP binds Tks5 and PDGFRα, leading to Src activation (invadopodia), and stimulates Rho and Cdc42 GTPases (amoeboid movement). MT4-MMP expression increased gelatin degradation in 3D assays. | PMID:31813546 | Biochemical and biophysical research communications |
| 2021 | High | MMP17, exclusively expressed by smooth muscle cells in the intestine, is required for intestinal epithelial repair after inflammation- or irradiation-induced injury. MMP17 affects intestinal epithelial reprogramming indirectly by cleaving the matricellular protein PERIOSTIN, and smooth muscle-derived MMP17 promotes BMP antagonist supply essential for intestinal stem cell maintenance and YAP activity. | PMID:34795242 | Nature communications |
| 2023 | Medium | MMP17 expressed in smooth muscle cells and lamina propria macrophages of the intestine extrinsically regulates goblet cell maturation. Mmp17 KO mice show elevated goblet-cell-associated genes (CLCA1, RELM-β) and increased resistance to low-dose Trichuris muris helminth infection. The mechanism does not appear to involve NOTCH pathway changes or altered cytokine levels. | PMID:37869014 | Frontiers in immunology |

## Citations

- PMID:10471807
- PMID:10567400
- PMID:10799478
- PMID:15780640
- PMID:16686598
- PMID:17825051
- PMID:22262494
- PMID:25320013
- PMID:25963716
- PMID:26663028
- PMID:28531887
- PMID:29500407
- PMID:31813546
- PMID:34795242
- PMID:37869014
