---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CFD
affinage_run_date: 2026-06-14T21:02:38+00:00
uniprot_accession: P00746
self_evaluation_pairwise: win
faith_pct: 
n_discoveries: 20
citation_count: 20
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for CFD (human)

## Current model (mechanistic narrative)

Complement Factor D (CFD/adipsin) is the rate-limiting serine protease of the alternative complement pathway, whose single physiological substrate is factor B presented within the C3bB complex [PMID:2734615, PMID:8845746]. CFD is unusual among serine proteases in that it does not require proteolytic cleavage of itself or serpin inactivation for control; instead its catalytic triad, specificity pocket, and substrate-binding site adopt atypical resting conformations that are realigned only upon binding C3bB, conferring substrate-induced activity [PMID:8845746]. Mature CFD cleaves factor B ~20 million-fold more efficiently when factor B is complexed with C3b than as free factor B, generating the C3 convertase that drives the pathway [PMID:37283768]. CFD itself is synthesized as a zymogen (profactor D) bearing an N-terminal activation peptide; in circulation it is continuously matured by MASP-3, while trypsin and other proteases can perform this conversion in vitro [PMID:8144940, PMID:37283768]. Serum reconstitution experiments establish CFD as the rate-limiting enzyme for alternative-pathway hemolysis, C3 deposition on bacteria, and complement-mediated bacterial killing [PMID:2734615, PMID:33841879]. CFD is filtered through the glomerulus and catabolized primarily by renal tubular cells, so renal failure causes marked plasma accumulation [PMID:3199673]. Genetic ablation studies extend its role beyond serum complement: CFD-dependent alternative-pathway activation drives complement-mediated tissue injury in lupus nephritis and light-induced photoreceptor degeneration, yet plays a protective, adaptive role in clearing apoptotic cells during alcoholic liver disease [PMID:14675043, PMID:17962484, PMID:29597356]. Beyond complement, CFD/adipsin promotes adipocyte differentiation and lipid accumulation through a C3a/C3aR signaling axis, an axis also operative in right-ventricular remodeling [PMID:27611793, PMID:36109509], and contributes to hepatocyte lipid metabolism, cardiomyocyte apoptosis, and endothelial dysfunction as documented across multiple tissue models [PMID:37841581, PMID:36351508, PMID:37188751].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016787 hydrolase activity
- **localization:** GO:0005576 extracellular region
- **pathway (Reactome):** R-HSA-168256 Immune System, R-HSA-1430728 Metabolism
- **partners:** CFB, C3, MASP3, C3AR1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1989 | High | Recombinant mouse adipsin (CFD ortholog) was shown to cleave complement factor B when complexed with activated C3, demonstrating the same enzymatic activity as human complement factor D and enabling activation of the alternative pathway of complement, resulting in red blood cell lysis. | PMID:2734615 | Science |
| 1994 | High | Human CFD is synthesized as an inactive zymogen (profactor D) with an N-terminal activation peptide (AAPPRGR or APPRGR); catalytic amounts of trypsin convert recombinant profactor D to enzymatically active factor D. Human thrombin, kallikrein, and plasmin can also activate profactor D but with lower efficiency (~1/3 specific hemolytic activity). Native profactor D was also isolated from urine of a patient with Fanconi's syndrome. | PMID:8144940 | Journal of immunology |
| 1996 | High | CFD is a unique serine protease that does not require enzymatic cleavage for proteolytic activity nor serpin inactivation for control. Instead, regulation is achieved through reversible conformational changes induced by its single natural substrate C3bB, realigning the catalytic triad, specificity pocket, and substrate binding site — all of which have atypical conformations in the resting state. Mutational studies defined structural determinants responsible for low reactivity with synthetic esters. | PMID:8845746 | Protein science |
| 1988 | High | CFD is filtered through the glomerulus and catabolized by renal tubular cells under normal circumstances, with the kidney being the primary site of CFD catabolism; the fractional metabolic rate correlates with creatinine clearance. Renal failure causes ~10-fold accumulation of factor D in plasma due to drastically reduced catabolism, not increased synthesis. | PMID:3199673 | Kidney international |
| 1993 | Medium | CFD is adsorbed by polyacrylonitrile (PAN) dialysis membranes in a dose- and time-dependent manner; CFD is catalytically inactive while adsorbed to PAN fibers but recovers full hemolytic function upon elution. PAN removes ~95% of CFD from serum passed through a dialyzer, reducing alternative pathway activation. | PMID:8479128 | Kidney international |
| 2016 | Medium | CFD (adipsin) promotes adipocyte differentiation and lipid accumulation via a C3a/C3aR signaling axis: CFD overexpression increases C3a production and induces C3aR target gene expression; C3aR knockdown suppresses adipogenesis and abolishes the pro-adipogenic effect of CFD overexpression. shRNA-mediated CFD knockdown inhibits lipid accumulation and adipocyte marker expression. | PMID:27611793 | PloS one |
| 2004 | High | Genetic deficiency of CFD in MRL/lpr lupus-prone mice prevents glomerular C3 deposition and reduces proliferative renal disease and elevated serum creatinine, establishing CFD-dependent alternative pathway activation as the proximate cause of complement-mediated kidney damage in this model. | PMID:14675043 | Kidney international |
| 2007 | High | CFD-deficient mice show significantly protected photoreceptors from light-induced degeneration, establishing that the alternative complement pathway activity (dependent on CFD) mediates rod photoreceptor death in oxidative stress-induced retinal damage. | PMID:17962484 | Investigative ophthalmology & visual science |
| 2018 | High | CFD-deficient mice fed ethanol show paradoxically increased liver injury, steatosis, and proinflammatory cytokines compared to wild-type, with accumulation of apoptotic cells and profibrotic responses, demonstrating that CFD-dependent alternative pathway amplification plays a protective, adaptive role in clearing apoptotic cells during alcoholic liver disease. | PMID:29597356 | American journal of physiology. Gastrointestinal and liver physiology |
| 2022 | High | The right ventricle predominantly expresses CFD and C3aR1; CFD knockout mice show attenuated right ventricular dysfunction and fibrosis in a model of right ventricular failure. C3a is produced from C3 via the C3 convertase containing CFD; C3aR antagonism improves right ventricular dysfunction, establishing a C3-CFD-C3aR signaling axis in right ventricular remodeling. | PMID:36109509 | Nature communications |
| 2023 | Medium | CFD is produced and secreted by glomerular endothelial cells; CFD knockdown in conditionally immortalized human glomerular endothelial cells reduces local complement activation and attenuates Ang II-induced upregulation of ICAM-1, VCAM-1, von Willebrand factor, and endothelin-1, demonstrating that endothelial-derived CFD drives local complement activation and endothelial dysfunction. | PMID:37188751 | Hypertension research |
| 2023 | High | The pro-zymogen form of CFD (pro-FD) is continuously converted to active mature CFD by circulating MASP-3. Active CFD has ~20 million-fold enhanced cleavage of FB when FB is complexed with C3b (C3bB) compared to free FB. Pro-CFD retains ~1/800th the activity of mature CFD toward C3bB and at ~50-fold physiological FD concentration can restore half-maximal AP activity in FD-depleted serum. | PMID:37283768 | Frontiers in immunology |
| 2022 | Medium | CFD production by cutaneous squamous cell carcinoma (cSCC) cells is dependent on p38 MAPK activity and is induced by IFN-γ and IL-1β; blocking CFD activity with danicopan inhibits ERK1/2 activation and attenuates cSCC cell proliferation. | PMID:35053469 | Cancers |
| 2022 | Medium | CFD derived from epicardial adipose tissue mediates cardiomyocyte apoptosis after myocardial infarction by inducing PARP-1 overactivation; CFD inhibitor (CFD-IN1) reverses cardiomyocyte apoptosis both in vitro and in vivo in a rat MI model. The apoptosis is caspase-independent (pan-caspase inhibitor Z-VAD did not prevent it). | PMID:36351508 | Cellular signalling |
| 2023 | Medium | In Graves' orbitopathy orbital fibroblasts, adipsin/CFD is induced by IGF-1 and CD40L stimulation; exogenous recombinant adipsin activates Akt, ERK, p38, and JNK signaling pathways. siRNA silencing of adipsin suppresses IGF-1-induced IL-6, IL-8, COX2, ICAM-1, CCL2 gene expression and IL-6 protein secretion, and attenuates adipocyte differentiation. | PMID:37555734 | Investigative ophthalmology & visual science |
| 2023 | Medium | HNF1α inhibits CFD expression in hepatocytes; a dominant-negative P291fsinsC HNF1α mutant reverses this inhibition, upregulating CFD. siRNA or pharmacological inhibition of CFD reduced triglyceride levels in hepatocytes, demonstrating that CFD regulates hepatocyte lipid deposition downstream of HNF1α. | PMID:37841581 | iScience |
| 2021 | Medium | Reconstitution of CFD-deficient serum with factor D dose- and time-dependently restores alternative pathway activity and complement C3 deposition on bacterial surfaces (Neisseria meningitidis, Streptococcus pneumoniae, non-typeable Haemophilus influenzae), and restores complement-mediated bacterial killing, establishing CFD as the rate-limiting enzyme for AP-mediated bactericidal activity. | PMID:33841879 | Clinical & translational immunology |
| 2025 | Medium | In a MAFLD mouse model, CRISPR knockout of CFD attenuates hepatocyte lipid deposition; danicopan (CFD pharmacological inhibitor) reduces intracellular triglycerides/cholesterol, improves glucose tolerance, and alleviates hepatic steatosis. Mechanistically, danicopan suppresses NF-κB signaling and inhibits lipid-related genes (CD36/FASN/FATP2) and inflammatory mediators (MMP12/IL-6/TNF-α). | PMID:41308544 | Molecular immunology |
| 2023 | Medium | A long-acting, pH-sensitive anti-CFD monoclonal antibody mitigated aberrant complement alternative pathway activation driven by CFD amplification in SARS-CoV-2 infection, protected endothelial cells from damage, and curtailed innate immune response in human vascular organoid and macaque COVID-19 models. | PMID:37802037 | Cell stem cell |
| 2021 | Low | In CFD-deficient mice subjected to cecal ligation and puncture sepsis, platelets show reduced GPIIb/IIIa surface expression compared to wild-type septic mice, linking CFD to platelet activation during sepsis. | PMID:34396466 | Intensive care medicine experimental |

## Citations

- PMID:14675043
- PMID:17962484
- PMID:2734615
- PMID:27611793
- PMID:29597356
- PMID:3199673
- PMID:33841879
- PMID:34396466
- PMID:35053469
- PMID:36109509
- PMID:36351508
- PMID:37188751
- PMID:37283768
- PMID:37555734
- PMID:37802037
- PMID:37841581
- PMID:41308544
- PMID:8144940
- PMID:8479128
- PMID:8845746
