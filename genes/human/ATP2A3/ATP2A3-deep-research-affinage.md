---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP2A3
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q93084
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 23
citation_count: 23
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP2A3 (human)

## Current model (mechanistic narrative)

ATP2A3 (SERCA3) is a sarco/endoplasmic reticulum Ca2+-ATPase that pumps cytosolic Ca2+ into the ER/SR lumen and operates in a distinct, tissue-restricted niche from the housekeeping SERCA isoforms [PMID:8825032, PMID:12401716]. It is an active P-type Ca2+ pump localized to the ER and nuclear envelope, but is defined by an inherently low apparent Ca2+ affinity (K0.5 ~1 µM) — roughly four-fold lower than SERCA2b — both in heterologous systems and in its native cellular context [PMID:9843705, PMID:8825032, PMID:19225163]. Alternative splicing of the 3' end generates multiple isoforms (3a–e) with distinct C-termini that, despite similar intrinsic pump kinetics, differentially shape cytosolic and ER Ca2+ handling [PMID:9593748, PMID:11956212]; the enzyme is also comparatively resistant to oxidative (H2O2) inactivation [PMID:9277339]. SERCA3 occupies specialized Ca2+ stores that perform cell-type-specific signaling tasks: in pancreatic beta-cells it governs the decay phase of glucose-induced [Ca2+]c oscillations and influences membrane-potential bursting without controlling basal Ca2+ (a role left to SERCA2b) [PMID:12401716, PMID:16381799, PMID:21885870]; in platelets it constitutes an NAADP-sensitive store whose mobilization drives an early ADP secretion pathway required for full platelet activation, hemostasis, and thrombosis [PMID:27301859, PMID:32588751]. Its expression is tightly controlled at multiple regulatory layers — by Sp1/Sp3/KLF-4 and the calcineurin/NFAT–Ets1 axis, by histone acetylation/methylation, and by METTL14-dependent m6A RNA modification [PMID:16250893, PMID:27433831, PMID:26331238, PMID:41844629] — and it has been placed upstream of angiotensin II-stimulated CYP11B2 expression and aldosterone secretion in adrenocortical cells [PMID:39618394]. Rare SERCA3 coding variants have been reported in patients with a Type II diabetes phenotype marked by beta-cell dysfunction [PMID:10525666].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0005215 transporter activity, GO:0016787 hydrolase activity
- **localization:** GO:0005783 endoplasmic reticulum, GO:0005635 nuclear envelope
- **pathway (Reactome):** *(none)*
- **partners:** TRPC1, TRPC6, ITPR2, ORAI1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1998 | High | Human SERCA3 gene (ATP2A3) contains 22 exons spanning ~50 kb on chromosome 17p, with alternative splicing of exon 21 generating three isoforms (3a, 3b, 3c) with different C-termini. Functional promoter analysis showed the GC-rich region from -135 to -31 is critical for SERCA3 transcription in Jurkat cells. Mouse SERCA3 isoforms expressed in COS-1 cells functioned as active Ca2+ pumps with different apparent Ca2+ affinities. | PMID:9593748 | The Journal of biological chemistry |
| 1998 | High | Two alternatively spliced human SERCA3 transcripts encode proteins differing at their carboxy termini by 36 amino acids. Both proteins exhibited Ca2+ uptake and ATPase activity with apparent Ca2+ affinity ~0.5 pCa unit lower than other SERCA isoforms. Their subcellular distribution was indistinguishable from SERCA2b, localizing to nuclear envelope and endoplasmic reticulum. A variant (huS3-I) with Ala-673 displayed ~10-fold lower Ca2+ transport capacity than huS3-II (Thr-673). | PMID:9843705 | The American journal of physiology |
| 1995 | Medium | SERCA3 exhibits a remarkably low affinity for Ca2+ (K0.5 > 1 µM) when expressed in COS cells, substantially higher than other SERCA family members. SERCA3 is highly expressed in blood cells (platelets, lymphocytes, mast cells), arterial endothelial cells, and cerebellar Purkinje neurons. | PMID:8825032 | Bioscience reports |
| 1997 | High | SERCA3 is significantly more resistant to inactivation by hydrogen peroxide than SERCA2b. IC50 values for peroxide inhibition of Ca2+ uptake were ~274 µM for SERCA3 vs. ~69 µM for SERCA2b; similar differences observed for Ca2+-Mg2+-ATPase activity and acylphosphate formation assays. | PMID:9277339 | The American journal of physiology |
| 1996 | High | SERCA3 is specifically expressed in Purkinje neurons of the rat cerebellum (cell body and dendritic processes), but not in other brain regions, as established by SERCA3-specific antibodies, in situ hybridization, and single-cell RT-PCR. Purkinje neurons express ~3-fold less SERCA3 mRNA than SERCA2 mRNA. | PMID:8883949 | Brain research. Molecular brain research |
| 2002 | High | SERCA3 is restricted to beta-cells in the mouse pancreas. SERCA3 ablation (knockout) abolishes the slow descending phase of glucose-induced [Ca2+]c oscillations and increases oscillation amplitude, demonstrating that SERCA3 is specifically required during the decay of each Ca2+ oscillation (re-sequestering Ca2+ pumped during the upstroke). SERCA2b, not SERCA3, controls basal [Ca2+]c. SERCA3 ablation increased insulin secretion at 15 mM glucose without impairing overall glucose homeostasis. | PMID:12401716 | Diabetes |
| 2002 | High | Five human SERCA3 isoforms (h3a–e) and a rat SERCA3b/c isoform differ at their C-termini due to alternative splicing. All SERCA3 isoforms pump Ca2+ with similar affinities when stably overexpressed in HEK-293 cells, but they differentially modulate cytosolic Ca2+ concentration and ER Ca2+ content. Hypertension, PKC, calcineurin, and retinoic acid receptor signaling differentially control rat and human splice variant expression. | PMID:11956212 | The Journal of biological chemistry |
| 2003 | High | The monoclonal antibody PL/IM430 inhibits human SERCA3 Ca2+ transport and ATPase activity (maximal inhibition ~73–81%; half-maximal at ~6–8 µg/ml) but does NOT uncouple Ca2+ transport from ATP hydrolysis. Partial proteolysis, GST fusion protein mapping, and mutagenesis identified amino acids Pro8 and Glu192 in the actuator domain as essential for the PL/IM430 epitope. PL/IM430 is proposed to inhibit SERCA3 by sterically preventing actuator domain movement in the E2 conformation. | PMID:12540840 | The Journal of biological chemistry |
| 2005 | High | Glucose-induced mixed [Ca2+]c oscillations in mouse beta-cells result from compound membrane potential bursting. SERCA3 knockout abolishes mixed [Ca2+]c oscillations and alters spontaneous electrical activity (lack of compound bursting, lower-frequency but larger membrane potential depolarization phases), demonstrating that SERCA3-dependent ER Ca2+ uptake participates in controlling beta-cell membrane potential during glucose stimulation. | PMID:16381799 | American journal of physiology. Cell physiology |
| 2006 | High | Histamine up-regulates SERCA3 (but not SERCA2b) transcription in endothelial cells via the H1 receptor and the calcineurin/NFAT pathway. NFAT does not directly bind the SERCA3 promoter but activates Ets-1, which drives SERCA3 gene expression. SERCA3 up-regulation increased the rate of cytosolic Ca2+ elimination consistent with enhanced low-affinity Ca2+-ATPase activity. | PMID:16250893 | The Biochemical journal |
| 2009 | High | Endogenous human SERCA3, measured in Jurkat T lymphocytes and freshly isolated human tonsil lymphocytes using a two-component kinetic model validated with recombinant proteins and the PL/IM430 inhibitory antibody, has an inherently lower apparent Ca2+ affinity (~1.0–1.1 µM) than SERCA2b (~0.26 µM) in its native cellular context. | PMID:19225163 | American journal of physiology. Cell physiology |
| 2007 | Medium | Upon depletion of intracellular Ca2+ stores in human platelets, SERCA3 (located in acidic granules/stores) forms macromolecular complexes with hTRPC1, hTRPC6, type II IP3 receptor, and Orai1, as detected by co-immunoprecipitation. These interactions are disrupted by microtubule depolymerization, implicating microtubule integrity in SERCA3-containing complex assembly. | PMID:18191041 | Biochimica et biophysica acta |
| 2011 | High | In pancreatic beta-cells, SERCA2b and SERCA3 together take up Ca2+ upon [Ca2+]c increase. Strong Ca2+ influx (high K+) triggers a Ca2+ release from the ER that depends specifically on SERCA3, as this release is absent in SERCA3-/- beta-cells. SERCA3 ablation does not impair ER Ca2+ uptake driven by cell metabolism acceleration and does not induce ER stress. [Ca2+]c and ER Ca2+ oscillations are synchronized in phase in response to glucose. | PMID:21885870 | Diabetes |
| 1999 | High | SERCA3 ablation in mice does not impair smooth muscle contractility or endothelium-independent function of tracheal smooth muscle, but significantly slows the rate of epithelium-dependent, substance P-induced relaxation (t1/2 = 61.6 s in SERCA3-/- vs. 34.3 s in wild-type). This relaxation is epithelial cell-mediated and primarily dependent on eicosanoids (abolished by indomethacin), with a partial contribution from nitric oxide synthase. | PMID:10444520 | The American journal of physiology |
| 2016 | High | SERCA3-dependent Ca2+ stores specifically control an ADP secretion pathway required for full platelet activation. SERCA3 knockout mice show prolonged tail bleeding, delayed thrombus formation in vivo, defective platelet aggregation, dense granule (ADP) secretion, and Ca2+ mobilization at low agonist concentrations. ADP (but not serotonin) rescues these defects. Dense granule structure and content are normal, and the SERCA3-specific inhibitor TBHQ (but not thapsigargin) recapitulates the KO phenotype, confirming catalytically active SERCA3 is required for ADP secretion. This pathway is independent of αIIbβ3 engagement. | PMID:27301859 | Blood |
| 2020 | High | Ca2+ mobilization from SERCA3-dependent stores in platelets is specifically triggered by NAADP (not IP3). An early (within 5–10 s of stimulation) ADP secretion pathway exclusively depends on NAADP-driven Ca2+ mobilization from SERCA3 stores; blocked by the NAADP receptor antagonist Ned-19 and stimulated by permeant NAADP. IP3/phospholipase-C inhibition does not affect this early SERCA3-dependent ADP secretion. A secondary ADP secretion wave involves both IP3/SERCA2b and NAADP/SERCA3 pathways. | PMID:32588751 | Circulation research |
| 2016 | High | ATP2A3 proximal promoter activity in epithelial cancer cells is regulated by transcription factors Sp1, Sp3, and KLF-4, which bind to elements within the first -135 bp and drive basal expression and differentiation-induced up-regulation. This was established by promoter deletion constructs, site-directed mutagenesis, and DNA-protein binding assays in KATO-III cells. | PMID:27433831 | Molecular carcinogenesis |
| 2005 | Medium | Biotin supplementation represses SERCA3 gene (ATP2A3) transcription in Jurkat cells by ~50%, with repressor elements located 731–1312 bp upstream of the transcription start site. Reduced SERCA3 expression decreased ER Ca2+ sequestration by 14–24%, impaired IL-2 secretion, and triggered unfolded protein response (increased UPR marker proteins), demonstrating a functional link between SERCA3-dependent ER Ca2+ uptake and ER protein folding. | PMID:16109482 | The Journal of nutritional biochemistry |
| 2015 | Medium | In breast cancer cell lines (MDA-MB-231), histone deacetylase inhibitors (NaB, TSA) increase H3K9 acetylation and decrease H3K9 trimethylation at the ATP2A3 promoter, stimulating SERCA3 expression through a chromatin remodeling mechanism. DNA methylation (assessed by 5-aza-2'-deoxycytidine) does not alter SERCA3 expression in these lines. | PMID:26331238 | Molecular carcinogenesis |
| 1999 | Low | Four rare missense mutations in the SERCA3 coding sequence (Gln108His, Val648Met, Arg674Cys, Ile753Leu) were identified in Caucasian Type II diabetic patients with unusual phenotype (normal weight, marked hyperglycemia, beta-cell dysfunction). Mutations at Val648, Arg674, and Gln108 may affect the E1P–E2P transition during the SERCA3 enzyme cycle. | PMID:10525666 | Diabetologia |
| 1999 | Medium | Avian SERCA3 (ChkSERCA3) expression in monocyte-lineage cells is down-regulated by 1,25(OH)2D3 in a dose-dependent manner independent of de novo protein synthesis, placing SERCA3 as a direct transcriptional target of 1,25(OH)2D3 signaling in osteoclast precursors. | PMID:10413590 | Experimental cell research |
| 2024 | Medium | In human adrenocortical cells, silencing ATP2A3 decreased basal CYP11B2 expression 3.51-fold and aldosterone secretion 1.46-fold, and reduced angiotensin II-stimulated CYP11B2 expression 1.77-fold and aldosterone secretion 1.94-fold. Angiotensin II treatment increased ATP2A3 expression 9.15-fold. Ca2+ inhibitors enhanced the suppressive effect of ATP2A3 silencing on CYP11B2 expression, placing SERCA3 upstream of CYP11B2/aldosterone production via Ca2+ signaling. | PMID:39618394 | Hypertension (Dallas, Tex. : 1979) |
| 2026 | Medium | METTL14-mediated m6A modification positively regulates ATP2A3 mRNA expression in dopaminergic neurons. Conditional knockout of Mettl14 in mice significantly reduces ATP2A3 expression, exacerbating ER Ca2+ dysregulation, oxidative stress, and dopaminergic neuron death. Restoring METTL14 in vivo alleviates motor deficits and neurodegeneration, placing SERCA3 downstream of m6A RNA epigenetic control. | PMID:41844629 | NPJ Parkinson's disease |

## Citations

- PMID:10413590
- PMID:10444520
- PMID:10525666
- PMID:11956212
- PMID:12401716
- PMID:12540840
- PMID:16109482
- PMID:16250893
- PMID:16381799
- PMID:18191041
- PMID:19225163
- PMID:21885870
- PMID:26331238
- PMID:27301859
- PMID:27433831
- PMID:32588751
- PMID:39618394
- PMID:41844629
- PMID:8825032
- PMID:8883949
- PMID:9277339
- PMID:9593748
- PMID:9843705
