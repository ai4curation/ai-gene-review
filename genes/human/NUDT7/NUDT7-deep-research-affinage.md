---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/NUDT7
affinage_run_date: 2026-06-10T05:19:52
uniprot_accession: P0C024
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 10
citation_count: 10
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for NUDT7 (human)

## Current model (mechanistic narrative)

NUDT7 is a peroxisomal Nudix hydrolase that cleaves the diphosphate bond of free CoA and acyl-CoAs to yield 3',5'-ADP and the corresponding 4'-phosphopantetheine derivative, thereby setting the size and composition of the peroxisomal CoA pool [PMID:11415433]. Catalysis depends on intact Nudix and CoA-signature motifs and requires Mg2+ or Mn2+ at alkaline pH; a splice variant lacking 20 residues downstream of the Nudix motif is inactive, and the closely related isoform Nudt19 shares this chemistry but is biochemically distinguishable (e.g., selective inhibition by chenodeoxycholic acid) [PMID:11415433, PMID:29378847]. By degrading acyl-CoAs, NUDT7 governs peroxisomal fatty acid oxidation, bile acid synthesis, and hepatic lipid homeostasis: hepatic overexpression lowers short-chain acyl-CoAs, choloyl-CoA, bile acid content, and peroxisomal beta-oxidation [PMID:30846528], whereas its deletion raises liver CoA through accumulation of medium-chain dicarboxylic acyl-CoAs and remodels the bile acid pool toward tauromuricholic acid with increased fecal cholesterol excretion [PMID:36436558]. Loss of NUDT7 drives metabolite accumulation that activates downstream signaling in multiple tissues: palmitic acid accumulation elevates H3K4me3 at PPARgamma promoters to stimulate hepatic de novo lipogenesis [PMID:36185359] and activates colonic Wnt/beta-catenin signaling [PMID:32131398], while acetyl-CoA accumulation (in combination with Acot12 loss) upregulates FOXM1 to drive chondrocyte senescence [PMID:37908734]; in chondrocytes NUDT7 loss also causes peroxisomal dysfunction, lipid accumulation, IL-1beta induction, and apoptosis through a PGAM1-dependent axis [PMID:30143643]. Independently of its hydrolase activity, NUDT7 interacts with UBA52 and targets it for proteasomal degradation, blocking UBA52-mediated polyubiquitination of SREBF1, thereby stabilizing SREBF1, promoting lipid droplet formation, and suppressing type I interferon signaling [PMID:41608635].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016787 hydrolase activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005777 peroxisome
- **pathway (Reactome):** R-HSA-1430728 Metabolism
- **partners:** UBA52, SREBF1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2001 | High | Mouse NUDT7alpha is a peroxisomal CoA diphosphatase that hydrolyzes CoA, CoA esters, and oxidized CoA, yielding 3',5'-ADP and the corresponding 4'-phosphopantetheine derivative as products. Kinetic parameters: Km = 240 µM and kcat = 3.8 s⁻¹ with CoA; activity is optimal at pH 8.0 with 5 mM Mg²⁺ or Mn²⁺; fluoride is inhibitory (IC50 = 20 µM). A splice variant, NUDT7beta, lacking 20 amino acids downstream of the nudix motif, is enzymatically inactive. | PMID:11415433 | The Biochemical journal |
| 2018 | High | Nudt19 and Nudt7 both hydrolyze the diphosphate bond of free CoA and acyl-CoAs to form 3',5'-ADP and 4'-(acyl)phosphopantetheine, but they are biochemically distinct: chenodeoxycholic acid specifically inhibits Nudt19 by competing with CoA but does not bind Nudt7. Exchange of Nudix and CoA signature motifs between the two isoforms dramatically decreases kcat, and substitutions of conserved residues within these motifs identify amino acids with different roles in CoA binding and hydrolysis in each enzyme. | PMID:29378847 | The Journal of biological chemistry |
| 2019 | High | Liver-specific overexpression of Nudt7 in mice decreases the concentration of short-chain acyl-CoAs and choloyl-CoA in fasted livers (when endogenous Nudt7 activity is lowest), and this correlates with a significant decrease in hepatic bile acid content and in the rate of peroxisomal fatty acid oxidation, as measured by targeted/untargeted metabolomics and fatty acid oxidation assays in intact hepatocytes. | PMID:30846528 | Journal of lipid research |
| 2018 | Medium | Knockdown of NUDT7 in normal human chondrocytes disrupts lipid homeostasis. Nudt7-/- mice show significant lipid accumulation via peroxisomal dysfunction, upregulation of IL-1β expression, and apoptotic chondrocyte death. Genome-wide analysis identifies PGAM1 as a significantly upregulated gene upon NUDT7 loss; PGAM1 overexpression phenocopies NUDT7 knockdown (lipid accumulation, IL-1β upregulation, apoptosis), and co-introduction of NUDT7 reverses PGAM1's negative effects. | PMID:30143643 | Nature communications |
| 2022 | Medium | Deletion of Nudt7 in male mice fed a Western diet increases total liver CoA levels, specifically through accumulation of medium-chain dicarboxylic acyl-CoAs produced from β-oxidation of dicarboxylic fatty acids. Under conditions of elevated chenodeoxycholic acid synthesis, Nudt7 deletion promotes tauromuricholic acid production, decreasing the hydrophobicity index of the intestinal bile acid pool and increasing fecal cholesterol excretion. | PMID:36436558 | The Journal of biological chemistry |
| 2022 | Medium | Heterozygous deletion of Nudt7 in hepatocytes increases palmitic acid accumulation, which elevates H3K4me3 on PPARγ promoters, activates PPARγ, and stimulates de novo lipogenesis (increased hepatic triglyceride and fatty acid levels, impaired glucose tolerance and insulin sensitivity). | PMID:36185359 | iScience |
| 2020 | Medium | Loss of NUDT7 in the colon of AOM/DSS-treated mice leads to lipid accumulation and activation of Wnt/β-catenin signaling (upregulation of β-catenin and downstream targets Myc, Ccnd1, Nos2). Palmitic acid accumulation in Nudt7-/- colon was identified as a driver; application of palmitic acid-conjugated chitosan patches to normal mouse colon induced β-catenin expression and CRC-related genes. | PMID:32131398 | Cancers |
| 2023 | Medium | Double knockout of Acot12 and Nudt7 in mice leads to accumulation of acetyl-CoA, which upregulates the transcription factor FOXM1 and drives chondrocyte senescence and cartilage breakdown. This senescence phenotype is reversed by siFoxM1 or by acetyl-CoA scavenging. | PMID:37908734 | Theranostics |
| 2010 | Low | Overexpression of pig NUDT7 in rat L6 myoblasts significantly reduces heme content (14.2 vs. 63.9 pmol/10⁵ cells), indicating that NUDT7 downregulates heme biosynthesis in skeletal muscle, likely by degrading succinyl-CoA (a rate-limiting substrate for heme synthesis). | PMID:20619544 | Meat science |
| 2026 | Medium | NUDT7 interacts with the ubiquitin-ribosomal fusion protein UBA52 and targets it for proteasomal degradation. This prevents UBA52-mediated K11/K27/K48 polyubiquitination of SREBF1, thereby stabilizing SREBF1, promoting lipid droplet formation, and enhancing PRRSV replication. NUDT7 also inhibits type I interferon signaling and expression of interferon-stimulated genes. | PMID:41608635 | International journal of biological sciences |

## Citations

- PMID:11415433
- PMID:20619544
- PMID:29378847
- PMID:30143643
- PMID:30846528
- PMID:32131398
- PMID:36185359
- PMID:36436558
- PMID:37908734
- PMID:41608635
