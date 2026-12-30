---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP2C1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P98194
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 31
citation_count: 32
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP2C1 (human)

## Current model (mechanistic narrative)

ATP2C1 encodes SPCA1, a thapsigargin-insensitive P-type ATPase that pumps cytosolic Ca2+ and Mn2+ into the Golgi lumen to govern intra-Golgi and cytosolic ion homeostasis and secretory pathway function [PMID:15336968, PMID:14632183]. In keratinocytes SPCA1 is the dominant Golgi Ca2+ pump, and heterozygous loss-of-function mutations cause Hailey-Hailey disease through impaired Golgi Ca2+ refill and reduced maximal luminal Ca2+ [PMID:10615129, PMID:10767338, PMID:14632183]; many disease alleles preferentially cripple Mn2+ over Ca2+ transport and can trigger UPR and mis-localization in complementation assays [PMID:31455819]. Luminal Ca2+ delivered by SPCA1 is functionally coupled to secretory sorting: sphingomyelin in the TGN membrane promotes SPCA1 Ca2+ flux that drives Ca2+-dependent oligomerization of Cab45 to package secretory cargo, and cofilin-1 recruits F-actin to the SPCA1 phosphorylation domain to support TGN Ca2+ import and cargo sorting [PMID:30393074, PMID:25179631]. SPCA1-supplied luminal Ca2+ also activates TGN proprotein convertases required to process glycoproteins and receptors such as IGF1R and viral envelope proteins, the latter making SPCA1 essential for maturation and spread of multiple enveloped virus families [PMID:20837466, PMID:29024641]. Through its Mn2+ pumping activity SPCA1 maintains Golgi Mn2+ homeostasis, stabilizing the Mn2+-handling protein TMEM165 against lysosomal degradation, and by controlling cytosolic Ca2+ it modulates surface trafficking of ZIP8/ZIP14 Mn2+ importers [PMID:31652305, PMID:35787370]. SPCA1 is required for Golgi ribbon integrity and intra-Golgi transport, and at the organism level its loss is embryonic-lethal with Golgi stress, while it drives neuronal differentiation and neuroepithelial apical constriction via myosin II and cofilin-1-dependent actin dynamics [PMID:20604898, PMID:17597066, PMID:19793975, PMID:30228103]. Cryo-EM structures spanning the catalytic cycle define a distinct Ca2+ release mechanism involving separation of transmembrane helices 4L and 6, and an N-terminal EF-hand-like motif binds Ca2+ to regulate autophosphorylation and ion turnover [PMID:37258749, PMID:30923126].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0005215 transporter activity, GO:0016787 hydrolase activity
- **localization:** GO:0005794 Golgi apparatus, GO:0031410 cytoplasmic vesicle
- **pathway (Reactome):** R-HSA-5653656 Vesicle-mediated transport, R-HSA-392499 Metabolism of proteins, R-HSA-382551 Transport of small molecules, R-HSA-1643685 Disease
- **partners:** CFL1, ORAI1, TMEM165, CAB45/SDF4
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2000 | High | ATP2C1 encodes a P-type Ca2+-transport ATPase that sequesters calcium into the Golgi apparatus; heterozygous loss-of-function mutations in ATP2C1 cause Hailey-Hailey disease, associated with impaired cytoplasmic calcium regulation in keratinocytes and attenuation of the normal epidermal calcium gradient in vivo. | PMID:10615129, PMID:10767338 | Nature genetics |
| 2003 | High | Human ATP2C1 (SPCA1) protein (~115 kDa) localizes to the Golgi apparatus in keratinocytes and is responsible for maintaining Golgi Ca2+ stores; Hailey-Hailey disease keratinocytes show slower Golgi Ca2+ refill and a lower maximum Golgi Ca2+ concentration, demonstrating the physiological role of ATP2C1 in controlling intraorganelle Ca2+ levels. | PMID:14632183 | The Journal of investigative dermatology |
| 2003 | High | SPCA1 mediates Ca2+ uptake into a subfraction of the Golgi apparatus in HeLa cells; RNAi-mediated knockdown of SPCA1 reduces Golgi Ca2+ accumulation and decreases frequency of baseline cytosolic Ca2+ oscillations in response to histamine, demonstrating SPCA1's contribution to cytosolic Ca2+ signal shaping. | PMID:12804581 | Biochemical and biophysical research communications |
| 2003 | Medium | Keratinocytes rely predominantly on SPCA1 (rather than SERCA) to load the Golgi with Ca2+, whereas in COS-1 cells SERCA is the predominant Golgi Ca2+ pump; SPCA1-overexpressing COS-1 cells recapitulate the Ca2+ signaling phenotype of keratinocytes including prolonged latency of cytosolic Ca2+ signals, reflecting extra Ca2+ buffering by the SPCA1-containing store. | PMID:12810057 | Cell calcium |
| 2004 | Medium | SPCA1 (ATP2C1) transports both Ca2+ and Mn2+ into the Golgi lumen and plays a role in cytosolic and intra-Golgi Ca2+ and Mn2+ homeostasis; it is distinct from SERCA and is thapsigargin-insensitive. | PMID:15336968 | Biochemical and biophysical research communications |
| 2004 | High | ATP2C1 (PMR1 in beta cells) localizes to both microsomal and dense-core secretory vesicle fractions in pancreatic beta cells; siRNA-mediated depletion inhibits Ca2+ uptake into ER and secretory vesicles (~20%), markedly enhances L-type Ca2+ channel flux, augments glucose-stimulated insulin secretion, and alters cytosolic Ca2+ oscillation kinetics, demonstrating a role partially non-overlapping with SERCA in beta-cell Ca2+ homeostasis and insulin secretion. | PMID:14747290 | Diabetes |
| 2004 | High | ATP2C1 knockdown by siRNA impairs post-translational processing of thyroglobulin (a secretory glycoprotein) and ER-associated degradation of mutant thyroglobulin, while degradation of a nonglycosylated misfolded substrate is unaffected; ATP2C1 deficiency also renders cells hypersensitive to ER stress without basally elevating ER chaperones or activating the UPR (PERK, ATF6, or Ire1/XBP1). | PMID:15623514 | The Journal of biological chemistry |
| 2005 | Medium | SPCA1, not SERCA, is the primary intracellular Ca2+ pump mediating progesterone-induced Ca2+ oscillations in human spermatozoa; SPCA1 protein localizes to the region behind the nucleus extending into the midpiece of sperm, whereas SERCA is undetectable in these cells. | PMID:15811949 | Journal of cell science |
| 2006 | Medium | ATP2C1 is specifically expressed in the basal layer of normal epidermis; siRNA-mediated knockdown of ATP2C1 induces keratinocyte differentiation markers (K10 keratin and involucrin), while a manganese-selective ionophore (Br-A23187) but not a calcium ionophore (A23187) recapitulates this effect, suggesting ATP2C1 maintains basal keratinocytes in an undifferentiated state primarily through Mn2+ sequestration in the Golgi. | PMID:16621454 | Journal of dermatological science |
| 2007 | High | Complete loss of Atp2c1 (Spca1-/-) in mice causes lethal Golgi stress with dilated Golgi membranes, reduced Golgi stacking, increased Golgi-associated vesicles, increased apoptosis, and embryonic death by gestational day 10.5; heterozygous adult mice develop squamous cell tumors of keratinized epithelia, demonstrating that SPCA1 is essential for Golgi homeostasis and that haploinsufficiency predisposes to cancer. | PMID:17597066 | The Journal of biological chemistry |
| 2009 | High | SPCA1 knockdown in N2a neuroblastoma cells and primary hippocampal neurons impairs Golgi Ca2+ homeostasis, disrupts trafficking of Golgi-resident and plasma membrane-targeted proteins, delays neuronal differentiation (fewer and shorter neurites), and causes cell death upon complete suppression, establishing SPCA1 as required for neural polarity and differentiation. | PMID:19793975 | The Journal of neuroscience |
| 2010 | High | SPCA1 localizes predominantly to the lateral rims of Golgi cisternae, tubular non-compact zones connecting Golgi stacks, and tubular trans-Golgi network regions; SPCA1 knockdown causes Golgi fragmentation (loss of cis-most and trans-most cisternae), inhibits exit of VSV-G protein from the Golgi, and delays retrograde redistribution of Golgi glycosylation enzymes to the ER induced by brefeldin A, demonstrating SPCA1 is required for intra-Golgi transport and Golgi ribbon maintenance. | PMID:20604898 | Traffic |
| 2010 | Medium | SPCA1 inhibition in MDA-MB-231 basal-like breast cancer cells alters processing of IGF1R by proprotein convertases in the secretory pathway (accumulation of inactive pro-IGF1R in the TGN, reduced functional IGF1Rβ), without altering global cytosolic Ca2+ signaling or ER stress, demonstrating SPCA1 controls Ca2+-dependent enzyme activity in the Golgi lumen to regulate proprotein processing. | PMID:20837466 | The Journal of biological chemistry |
| 2012 | Medium | ATP2C1/SPCA1 knockdown in keratinocytes up-regulates tight junction proteins claudins 1 and 4 even at low extracellular Ca2+, and causes delayed translocation of desmoplakin and desmoglein 3 with increased intracellular accumulation, indicating SPCA1 specifically regulates claudin expression and desmosomal/tight junction protein trafficking. | PMID:22639968 | Experimental dermatology |
| 2012 | High | Bis-phenol selectively inhibits human SPCA1d Ca2+-ATPase activity (IC50 ~0.13 µM) with 62-fold greater potency than hSERCA2b (IC50 ~8.1 µM), and can mobilize Ca2+ from thapsigargin-insensitive stores in intact cells, establishing bis-phenol as a selective SPCA1 inhibitor. | PMID:22796571 | Biochemical and biophysical research communications |
| 2013 | High | PMR-1 (C. elegans ortholog of SPCA1/ATP2C1) is required for embryonic cell migration; pmr-1 mutant embryos show reduced migration rates of ventral neuroblasts and other blastomeres, and genetic interaction experiments show that changing activity of IP3R (itr-1) or RyR (unc-68) modulates lethality, placing pmr-1 in a Ca2+ channel network regulating cell migration. | PMID:23696750 | PLoS genetics |
| 2014 | High | Cofilin-1 (CFL-1) recruits F-actin to the phosphorylation domain (P-domain) of SPCA1 at the TGN; a 132-amino-acid portion of the SPCA1 P-domain interacts with actin in a CFL-1-dependent manner. Mutagenesis of four residues constituting the CFL-1 binding site in SPCA1 impairs Ca2+ import into the TGN and secretory cargo sorting. | PMID:25179631 | The Journal of cell biology |
| 2016 | Medium | ATP2C1 inactivation in keratinocytes increases oxidative stress and activates Notch1; RNA-seq of HHD patient lesional keratinocytes shows consistent down-regulation of the DNA damage response (DDR); Notch1 activation downstream of oxidative stress induced by ATP2C1 loss drives keratinocyte differentiation and represses DDR gene expression, identifying an ATP2C1/NOTCH1 axis in epidermal homeostasis. | PMID:27528123 | Scientific reports |
| 2017 | High | Genome-wide haploid knockout screen identifies SPCA1 as required for maturation and spread of viruses from Paramyxoviridae, Flaviviridae, and Togaviridae families; SPCA1 Ca2+ transport activity is required because it activates proprotein convertases in the TGN that cleave viral glycoproteins; SPCA1-deficient cells accumulate uncleaved, non-functional viral glycoproteins and fail to support viral spread. | PMID:29024641 | Cell host & microbe |
| 2017 | Medium | In zebrafish, ATP2C1 expression provides compensatory Mn2+ transport protection in embryos lacking the Mn efflux transporter Slc30a10; wild-type or mutant SLC30A10 expression can inhibit the protective effect of ATP2C1 in response to Mn challenge in both zebrafish and HeLa cells, indicating ATP2C1 functions as a Mn2+ transport buffer that can substitute for SLC30A10. | PMID:28692648 | PLoS genetics |
| 2018 | High | SPCA1 activity couples secretory protein sorting to sphingomyelin synthesis in the TGN: sphingomyelin in the TGN membrane promotes SPCA1-mediated Ca2+ flux into the TGN lumen, which drives Ca2+-dependent oligomerization of the secreted Ca2+-binding protein Cab45, enabling Cab45 to package client secreted proteins into sphingomyelin-enriched vesicular carriers for export to the cell surface. | PMID:30393074 | Developmental cell |
| 2018 | High | Loss of Spca1 in mice impairs neuroepithelial cell apical constriction during neural tube closure, not primarily through apoptosis; SPCA1 promotes apical constriction by regulating myosin II localization and actin dynamics through cofilin-1, with cofilin-1 acting as a downstream effector of SPCA1 function. | PMID:30228103 | Development |
| 2018 | Medium | SPCA1 overexpression induces STIM1-independent, Orai1-dependent cytosolic Ca2+ influx (store-independent Ca2+ entry, SICE) and co-localizes with Orai1 near the plasma membrane as shown by TIRF microscopy; this functional coupling elevates Ca2+ in non-ER stores and induces Golgi swelling with nuclear translocation of TFE3 (Golgi stress marker); HHD-associated SPCA1 mutations differentially impair Ca2+ transport, Orai1 activation, or both. | PMID:29555205 | Biochimica et biophysica acta. Molecular cell research |
| 2019 | High | SPCA1a has an N-terminal EF-hand-like motif that binds Ca2+ and regulates pump activity: Ca2+ binding to this motif promotes autophosphorylation and SPCA1a activity, modulates substrate ion affinity, and accounts for a biphasic activation curve and lower apparent Ca2+ affinity relative to SPCA2. SPCA1a has lower Ca2+ affinity and a ~2-fold higher Ca2+ turnover rate compared with Mn2+; mutation of the EF-hand-like motif lowers Ca2+ turnover rate and increases substrate affinity. | PMID:30923126 | The Journal of biological chemistry |
| 2019 | High | TMEM165 stability depends on SPCA1's Mn2+ pumping activity: TMEM165 is constitutively degraded in lysosomes in the absence of SPCA1; among SPCA1 mutants, only Q747A (which favors Mn2+ over Ca2+ transport) rescues TMEM165 abundance and Golgi localization; SERCA2b overexpression also rescues TMEM165, indicating Mn2+ homeostasis in the Golgi lumen governs TMEM165 stability. | PMID:31652305 | The Biochemical journal |
| 2019 | Medium | In yeast complementation assays, fourteen HHD-associated ATP2C1 missense mutations preferentially impair Mn2+ transport over Ca2+ transport (12/14 fail to complement Mn2+ sensitivity; 13/14 partially complement high-Ca2+ requirement); nine mutations show cold-sensitive complementation; twelve mutations induce the unfolded protein response (UPR) in the absence of wild-type ATP2C1, and four cause hSPCA1 mis-localization to the vacuolar membrane; co-expression of wild-type ATP2C1 or ATP2A2 prevents UPR induction and mis-localization. | PMID:31455819 | Scientific reports |
| 2021 | Medium | UVA irradiation increases SPCA1 expression in human dermal fibroblasts via MAPK/c-jun pathway; c-jun binds the SPCA1 promoter and transcriptionally up-regulates SPCA1; SPCA1 knockdown aggravates UVA-induced senescence by elevating intracellular Ca2+, increasing ROS, and increasing MAPK activity, while SPCA1 overexpression reduces Ca2+ overload, lowers ROS, and suppresses MAPK, establishing a negative feedback loop. | PMID:34239867 | Frontiers in cell and developmental biology |
| 2022 | High | SPCA1 knockdown in brain microvascular endothelial cells increases cytoplasmic Ca2+, which in turn increases plasma membrane localization of ZIP8 and ZIP14 metal transporters (via surface biotinylation and immunofluorescence), resulting in enhanced Mn2+ uptake; conversely, SPCA1 overexpression or gain-of-function mutant decreases cytoplasmic Ca2+ and reduces Mn2+ accumulation, demonstrating that SPCA1 regulates ZIP-mediated Mn2+ uptake through cytoplasmic Ca2+ control of transporter membrane trafficking. | PMID:35787370 | The Journal of biological chemistry |
| 2023 | High | Six cryo-EM structures of human SPCA1 in a near-complete conformational cycle reveal unique conformational changes during ATP binding and phosphorylation compared to other P-type II ATPases; transmembrane helix 4L and 6 separation causes conformational distortion of the Ca2+-binding site constituting a distinct Ca2+ release mechanism; the CaE2P intermediate state is resolved, providing the structural basis for Ca2+ entry and release in hSPCA1. | PMID:37258749 | Cell research |
| 2005 | Medium | Transcription factors Sp1 and YY1 directly bind the region +21/+57 of the ATP2C1 promoter and transactivate it; Ca2+ stimulation increases nuclear Sp1 and ATP2C1 mRNA in normal keratinocytes, but both increases are suppressed in HHD patient keratinocytes, indicating impaired transcriptional upregulation contributes to keratinocyte-specific pathogenesis. | PMID:15955096 | The Journal of investigative dermatology |
| 2020 | Medium | TMEM165 expression is more sensitive to MnCl2-induced degradation in HHD patient fibroblasts and keratinocytes (with partial SPCA1 deficiency) than in controls; ICP-MS and GPP130 Golgi Mn2+ sensor demonstrate cytosolic Mn2+ accumulation in MnCl2-supplemented HHD fibroblasts, linking SPCA1 Mn2+ pumping function to TMEM165 stability in a pathological context. | PMID:32335229 | Biochimie |

## Citations

- PMID:10615129
- PMID:10767338
- PMID:12804581
- PMID:12810057
- PMID:14632183
- PMID:14747290
- PMID:15336968
- PMID:15623514
- PMID:15811949
- PMID:15955096
- PMID:16621454
- PMID:17597066
- PMID:19793975
- PMID:20604898
- PMID:20837466
- PMID:22639968
- PMID:22796571
- PMID:23696750
- PMID:25179631
- PMID:27528123
- PMID:28692648
- PMID:29024641
- PMID:29555205
- PMID:30228103
- PMID:30393074
- PMID:30923126
- PMID:31455819
- PMID:31652305
- PMID:32335229
- PMID:34239867
- PMID:35787370
- PMID:37258749
