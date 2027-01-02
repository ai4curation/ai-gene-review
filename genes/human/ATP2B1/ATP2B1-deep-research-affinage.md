---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP2B1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P20020
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 22
citation_count: 22
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP2B1 (human)

## Current model (mechanistic narrative)

ATP2B1 (PMCA1) is a plasma membrane Ca2+-ATPase that extrudes cytosolic Ca2+ to maintain intracellular calcium homeostasis, a function essential for embryonic development since homozygous knockout is embryolethal in mice [PMID:15178683]. Across multiple cell types its Ca2+-clearing activity sets the basal calcium tone that downstream effectors require: tissue-specific deletion in vascular smooth muscle elevates intracellular Ca2+ and blood pressure with upregulated L-type Ca2+ channels [PMID:22311909, PMID:29046519], deletion in intestinal epithelium abolishes active calcium absorption and vitamin D-responsive calcium handling [PMID:26392310], deletion in B cells raises basal and ER Ca2+ and abrogates B-cell development [PMID:33098669], and deletion in CD4+ T cells drives T-cell hyperactivation and colitis [PMID:38507609]. By keeping cytosolic Ca2+ low, ATP2B1 gates calcium/calmodulin-dependent signaling — its loss in endothelial cells alters eNOS activity and NO production [PMID:24805951, PMID:29416109] and feeds the calmodulin/eNOS/Akt insulin-sensitivity axis [PMID:29104511] — and supports Norrin/WNT7-FZD4/β-catenin signaling by suppressing calcineurin/NFAT [PMID:40777252]. Its pump activity is inhibited by phosphorylation-independent binding of 14-3-3epsilon [PMID:18029012] and by a calreticulin–calmodulin–p38MAPK feedback loop under mechanical stress [PMID:35976579], and basolateral targeting in hair cells is directed by a Leu-Ile motif in the 'b'-tail splice variant [PMID:16803870]. De novo and biallelic missense variants reduce Ca2+ export and mislocalize the protein away from the plasma membrane, causing a neurodevelopmental disorder, in one case with primary hypoparathyroidism [PMID:35358416, PMID:37926713, PMID:41853798].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0005215 transporter activity, GO:0016787 hydrolase activity
- **localization:** GO:0005886 plasma membrane, GO:0005829 cytosol
- **pathway (Reactome):** *(none)*
- **partners:** YWHAE, FZD4, CALR
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2004 | High | Homozygous knockout of Atp2b1 (PMCA1) causes embryolethality in mice, indicating an essential housekeeping or developmental function. Heterozygous knockout shows no overt phenotype. PMCA1 is distinct from PMCA4 in this essential role. | PMID:15178683 | The Journal of biological chemistry |
| 2006 | Medium | A Leu-Ile motif in 'b'-tail splice variants of PMCA1 promotes basolateral sorting in hair cells, whereas apical targeting of PMCA2 depends on the size of the A-site-spliced insert. PMCA1 is localized to the basolateral plasma membrane of hair cells, while PMCA2 is localized to stereocilia. | PMID:16803870 | Journal of cell science |
| 2007 | Medium | 14-3-3epsilon protein interacts with PMCA1 (and PMCA3) and inhibits their Ca2+-pumping activity. The interaction is phosphorylation-independent and was confirmed by co-immunoprecipitation in HeLa cells and GST-pulldown with fusion proteins. Co-expression of 14-3-3epsilon with PMCA1 in CHO cells decreased the ability of cells to restore basal Ca2+ concentration after an InsP3-induced Ca2+ transient. | PMID:18029012 | Cell calcium |
| 2000 | Medium | The 1.7-kb promoter region of the human PMCA1 gene mediates transcriptional downregulation by 1,25-dihydroxyvitamin D3 in ROS 17/2.8 osteosarcoma cells but not MDBK cells, demonstrating tissue-specific sensitivity. EMSA analysis showed that a candidate VDRE sequence in the PMCA1 promoter did not interact with VDR or RXRalpha, suggesting any positive regulatory VDRE lies outside the 1.7-kb core promoter. | PMID:11062020 | Biochemical and biophysical research communications |
| 2012 | High | Vascular smooth muscle cell (VSMC)-specific knockout of ATP2B1 in mice causes significantly elevated blood pressure (measured by tail-cuff and radiotelemetry), increased intracellular calcium concentration in VSMCs under basal and phenylephrine-stimulated conditions, and increased phenylephrine-induced vasoconstriction. Na+-Ca2+ exchanger isoform 1 expression was decreased and ATP2B4 expression was increased in KO VSMCs. | PMID:22311909 | Hypertension (Dallas, Tex. : 1979) |
| 2013 | Medium | Systemic siRNA-mediated silencing of Atp2b1 in mice via tail vein injection elevated blood pressure, increased mesenteric artery wall:lumen ratio, enhanced myogenic responses to pressure, and increased contractile responses to phenylephrine, demonstrating that ATP2B1 regulates blood pressure through control of vascular calcium and contractility. | PMID:23666421 | Journal of hypertension |
| 2014 | High | Systemic heterozygous ATP2B1 null mice exhibit elevated blood pressure, increased phenylephrine-induced vasoconstriction (abolished by NOS inhibitor), attenuated acetylcholine-induced vasorelaxation, reduced phosphorylation of eNOS at Ser-1177, and decreased nitric oxide production in endothelial cells and aorta. Neural NOS expression in VSMCs was not significantly different. This demonstrates that ATP2B1 haploinsufficiency impairs endothelial NOS activity and NO production. | PMID:24805951 | Journal of hypertension |
| 2015 | High | Intestinal epithelial cell-specific knockout of Pmca1 (Atp2b1) in mice results in reduced bone mineral density, impaired active intestinal calcium transport, and failure to upregulate calcium absorption in response to 1,25-dihydroxyvitamin D3, demonstrating that intestinal PMCA1 is required for active calcium absorption and vitamin D-responsive calcium homeostasis. | PMID:26392310 | Biochemical and biophysical research communications |
| 2017 | Medium | VSMC-specific ATP2B1 KO mice show enhanced blood pressure reduction with a single injection of nicardipine (L-type Ca2+ channel blocker) compared to ARB or alpha-blocker, and L-type calcium channel mRNA and protein are upregulated in KO VSMCs. Long-term amlodipine (CCB) but not ARB significantly decreased BP in KO vs. control mice. Neural NOS expression and urinary NO production were unchanged. This places ATP2B1 upstream of L-type Ca2+ channel upregulation as the primary mechanism of hypertension in these mice. | PMID:29046519 | Hypertension research : official journal of the Japanese Society of Hypertension |
| 2017 | Medium | ATP2B1 gene silencing in HUVECs elevates intracellular Ca2+ concentration, increases eNOS activity and NO production under basal conditions via the Ca2+/calmodulin pathway, as confirmed by BAPTA-AM (calcium chelator) and W7 (calmodulin antagonist) abolishing the effect. | PMID:29416109 | Hypertension research : official journal of the Japanese Society of Hypertension |
| 2017 | Medium | ATP2B1 gene silencing in HUVECs elevates intracellular Ca2+ and increases insulin-induced Akt activation (insulin sensitivity) via the Ca2+/calmodulin/eNOS/Akt signaling pathway. The enhanced insulin sensitivity was abolished by BAPTA-AM, W7 (calmodulin antagonist), and L-NAME (eNOS inhibitor), demonstrating the pathway: elevated Ca2+ → calmodulin → eNOS → Akt. | PMID:29104511 | International journal of biological sciences |
| 2017 | Medium | Heterozygous PMCA1 null mice develop elevated blood pressure at ≥12 months of age (not at 6 or 9 months), preceded by eutrophic remodelling of small mesenteric arteries (decreased lumen diameter, increased wall thickness) and increased mesenteric artery intrinsic tone and global intracellular calcium at both 6 and 18 months. Structural arterial changes precede the BP elevation. | PMID:28795531 | Aging cell |
| 2018 | Medium | Systemic heterozygous ATP2B1+/- mice exhibit hypocalcemia, reduced renal and intestinal ATP2B1 expression, hypercalciuria, lower intact-PTH levels, and increased bone mineral density. This demonstrates that ATP2B1 is required not only for intracellular Ca2+ regulation but also for systemic calcium homeostasis and PTH secretion. | PMID:29950683 | Hypertension research : official journal of the Japanese Society of Hypertension |
| 2020 | High | Conditional knockout of Pmca1 (Atp2b1) in B cells results in greatly reduced numbers of splenic follicular B cells, marginal zone B cells, and peritoneal B-1a cells, elevated basal Ca2+ levels, elevated ER Ca2+ stores, and reduced Ca2+ clearance. PMCA4 KO B cells showed normal Ca2+ handling and normal B-cell development. Human and mouse naïve B cells express only PMCA1 (not PMCA4), in contrast to T cells. This demonstrates that PMCA1 is the sole isoform required for B-cell Ca2+ signaling and development. | PMID:33098669 | European journal of immunology |
| 2022 | High | Nine de novo missense variants of ATP2B1, when introduced into HEK293T cells, all lead to significantly decreased Ca2+ export capacity compared to wild-type, as measured by Ca2+ imaging. The same variant set also causes incorrect intracellular localization of ATP2B1 (mislocalization away from plasma membrane). 3D structural modeling predicted destabilizing effects of the variants on the protein. | PMID:35358416 | American journal of human genetics |
| 2022 | Medium | In stretched myoblasts, calreticulin (CRT) inhibits PMCA1 activity via suppressing calmodulin (CaM), while reduced PMCA1 activity promotes CRT expression through the p38MAPK pathway, forming a positive feedback loop (CRT-CaM-PMCA1-p38MAPK-CRT) that causes Ca2+ overload and apoptosis. PMCA1 overexpression attenuated stretch-induced Ca2+ accumulation and apoptosis; PMCA1 knockdown aggravated them. | PMID:35976579 | Apoptosis : an international journal on programmed cell death |
| 2023 | Medium | Biallelic ATP2B1 variants (compound heterozygous: splice-site causing NMD + missense p.Val980Leu) cause a neurodevelopmental malformation syndrome with primary hypoparathyroidism. The correctly-spliced mRNA encoding p.Val980Leu caused decreased cellular Ca2+ extrusion in functional assays, and immunoblotting showed reduced fibroblast ATP2B1 protein. | PMID:37926713 | European journal of human genetics : EJHG |
| 2024 | Medium | A caloxin-derivative compound (PI-7) targeting ATP2B1 reduces intracellular Ca2+ levels and impairs SARS-CoV-2 infection and replication. During SARS-CoV-2 infection, PI3K/Akt signaling is activated, leading to FOXO3 inactivation and transcriptional downregulation of ATP2B1 (and ATP2A1), increasing intracellular Ca2+. Pharmacological maintenance of ATP2B1 expression by PI-7 reduces the intracellular Ca2+ pool and negatively influences SARS-CoV-2 replication. | PMID:38816514 | EMBO reports |
| 2024 | Medium | CD4+ T cell-specific knockout of ATP2B1 in mice causes colitis with diarrhea, colonic wall thickening, crypt distortion, and shorter colon, accompanied by increased T-bet (Th1 marker) and GATA3 (Th2 marker) expression in blood CD4+ T cells, and increased TNF-α and gp91 in colon. This demonstrates that ATP2B1-mediated Ca2+ removal from CD4+ T cells is required to prevent T cell hyperactivation and colitis. | PMID:38507609 | Inflammatory bowel diseases |
| 2025 | Medium | ATP2B1 (PMCA1) was identified as a proximity interactor of Frizzled4 (FZD4) in endothelial cells by proximity biotinylation. ATP2B1 depletion increased endothelial cell Ca2+ and significantly attenuated Norrin/Frizzled4-induced β-catenin signaling. These effects were recapitulated by ionomycin-mediated Ca2+ elevation and suppressed by calcineurin/NFAT inhibition. Endothelial-specific Atp2b1 deletion caused retinal vascular defects consistent with compromised Norrin/FZD4 signaling. In developing brain, WNT7A/B pathway loss-of-function phenotypes in Gpr124 KO mice were exacerbated by additional endothelial Atp2b1 deletion. | PMID:40777252 | bioRxiv : the preprint server for biology |
| 2026 | Medium | ATP2B1+ (PMCA1-expressing) CD49f+ LT-HSCs exhibit superior long-term repopulation and self-renewal capacities in vivo compared to ATP2B1- LT-HSCs, as assessed in xenograft assays. ATP2B1+ LT-HSCs show enrichment for a self-renewal program including the TFEB-endolysosomal axis by scMultiome and immunofluorescence. | PMID:42085155 | Proceedings of the National Academy of Sciences of the United States of America |
| 2026 | Medium | A novel de novo ATP2B1 missense variant (p.Thr714Pro) causes profound cytoplasmic mislocalization of the PMCA1 protein (as shown by confocal imaging of mScarlet-tagged constructs in HEK293T cells) and a 2.07-fold increase in basal intracellular Ca2+ levels (measured by Fluo-4 AM), confirming that impaired plasma membrane trafficking and calcium dyshomeostasis are the core pathomechanisms of ATP2B1-associated neurodevelopmental disorder. | PMID:41853798 | Experimental biology and medicine (Maywood, N.J.) |

## Citations

- PMID:11062020
- PMID:15178683
- PMID:16803870
- PMID:18029012
- PMID:22311909
- PMID:23666421
- PMID:24805951
- PMID:26392310
- PMID:28795531
- PMID:29046519
- PMID:29104511
- PMID:29416109
- PMID:29950683
- PMID:33098669
- PMID:35358416
- PMID:35976579
- PMID:37926713
- PMID:38507609
- PMID:38816514
- PMID:40777252
- PMID:41853798
- PMID:42085155
