---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/OXTR
affinage_run_date: 2026-06-10T05:19:53
uniprot_accession: P30559
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 16
citation_count: 16
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for OXTR (human)

## Current model (mechanistic narrative)

OXTR is the oxytocin receptor, a G protein-coupled receptor that couples oxytocin binding to multiple intracellular signaling cascades and governs processes ranging from uterine contractility to social and affective behavior [PMID:33707208, PMID:34489531]. In myometrium, OXTR drives smooth muscle contraction through a Plcl2-Trpc3 pathway that lies downstream of progesterone receptor isoform B, which suppresses contractility by lowering Oxtr and Trpc3 while raising Plcl2 [PMID:33707208]; its overexpression in myometrial cells is associated with heightened contractile amplitude [PMID:22999795]. In the nervous system, distinct OXTR-expressing circuits partition behavior: septal OXTR neurons are GABAergic and project inhibitory fibers to the horizontal diagonal band to drive anxiety-like behavior [PMID:34489531], whereas OXTR neurons projecting to the nucleus accumbens from cortical, thalamic, and amygdalar sources define circuitry for social behavior [PMID:33092784]. Oxytocin acting through OXTR also down-regulates mesenteric afferent sensitivity via an enteric nNOS/NO/KATP pathway [PMID:25346204] and confers hippocampal neuroprotection in sepsis-associated encephalopathy through OXTR-ERK-STAT3 signaling that limits microglial inflammation [PMID:37648002]; in cancer-associated fibroblasts, OXTR activates nuclear ERK5 via Gαq and CDC37 to sustain a CCL26-dependent pro-invasive phenotype [PMID:36045118]. Oxtr expression is epigenetically controlled, with TET1-mediated demethylation of Oxtr CpG islands required for normal expression, maternal care, social behavior, and oxytocin-evoked synaptic responses [PMID:30518695], and with histone modifications further tuning expression in a developmental and sex-specific manner [PMID:30650536].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060089 molecular transducer activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-397014 Muscle contraction, R-HSA-112316 Neuronal System
- **partners:** GNAQ, CDC37
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2009 | Medium | OTR is expressed in enteric neurons (including intrinsic primary afferent neurons identified by NeuN co-localization) and intestinal epithelium, with developmentally regulated expression peaking at postnatal day 7; OTR protein was detected at plasmalemmal enterocyte adherens junctions by immunoelectron microscopy, suggesting a role in ENS development and epithelial biology. | PMID:19003903 | The Journal of comparative neurology |
| 2012 | Medium | OXTR is overexpressed in myometrial smooth muscle cells from adenomyosis patients compared to controls; overexpression correlates with increased uterine contractile amplitude and dysmenorrhea severity; histone deacetylase inhibitor TSA and andrographolide dose-dependently inhibit OTR expression in these cells. | PMID:22999795 | Fertility and sterility |
| 2014 | High | Oxytocin down-regulates mesenteric afferent sensitivity through the enteric OTR/nNOS/NO/KATP pathway: OTR co-localizes with nNOS in myenteric plexus neurons; OTR-mediated attenuation of bradykinin- or distension-evoked afferent discharge is blocked by NOS inhibitors (L-NAME, NPLA), N/P-type calcium channel antagonists, and KATP blocker glibenclamide. | PMID:25346204 | Neurogastroenterology and motility |
| 2018 | High | TET1 protein regulates Oxtr expression by preventing DNA hypermethylation of Oxtr CpG islands during early development; Tet1-deficient mice show reduced select Oxtr mRNA isoforms, hypermethylation of Oxtr CpG islands persisting into adulthood, impaired maternal care, impaired social behavior, and reduced synaptic responses to oxytocin stimulation. | PMID:30518695 | JCI insight |
| 2021 | High | Progesterone receptor isoform B (PGR-B) suppresses uterine contractility by reducing Oxtr and Trpc3 expression and increasing Plcl2 expression in myometrium; both PLCL1 and PLCL2 can attenuate uterine muscle cell contraction in a CRISPRa-based assay, defining an Oxtr-Plcl2-Trpc3 pathway downstream of PGR-B. | PMID:33707208 | Proceedings of the National Academy of Sciences of the United States of America |
| 2021 | High | Chemogenetic activation of septal neurons expressing OXTr induces anxiety-like but not depressive-like behavior; septal OXTr neurons express vGAT (vesicular GABA transporter) and project inhibitory GABAergic fibers to the horizontal diagonal band of Broca (HDB); optogenetic stimulation of septal OXTr→HDB projections inactivates HDB neurons and elicits anxiety-like behavior. | PMID:34489531 | Molecular psychiatry |
| 2022 | High | OXTRHigh cancer-associated fibroblasts (CAFs) promote invasion of oral squamous cell carcinoma via ERK5 nuclear transcription signaling: OXTR activates nuclear ERK5 via Gαq and CDC37 to maintain high levels of OXTR and CCL26; CCL26 is required for the invasive phenotype of CCR3+ tumors; ERK5 ablation reprograms the pro-invasive phenotype of OXTRHigh CAFs. | PMID:36045118 | Nature communications |
| 2023 | Medium | Oxytocin alleviates sepsis-associated encephalopathy cognitive/memory deficits and hippocampal synaptic dysfunction via OXTR; OXTR antagonist L-368,899 (intraperitoneal or local CA1 injection) blocks OXT-mediated neuroprotection; OXT reduces microglial phagocytosis and inflammatory cytokine release; the OXTR-ERK-STAT3 signaling pathway mediates the neuroprotective effects of OXT in SAE. | PMID:37648002 | Brain, behavior, and immunity |
| 2019 | Medium | Maternal high fat diet-induced obesity increases Oxtr mRNA expression ~2-fold in the hippocampus of male but not female offspring at GD17.5, associated with increased binding of active histone mark H3K9Ac at the Oxtr transcriptional start site specifically in male offspring. | PMID:30650536 | International journal of molecular sciences |
| 2015 | Medium | OXTR expression in placental trophoblast cells is significantly upregulated (~3–7-fold) in women who delivered vaginally (with uterine contractile activity) compared to those who delivered by cesarean section without labor, indicating that myometrial contractility upregulates trophoblast OXTR expression. | PMID:26377392 | BMC pregnancy and childbirth |
| 2019 | Medium | Perinatal BPA exposure eliminates sexually dimorphic OTR expression in three hypothalamic regions and alters OTR expression in the BNST of juvenile rats, demonstrating that endocrine disruption by BPA impacts regional brain OTR distribution in a sex-specific manner. | PMID:31251963 | Neurotoxicology |
| 2020 | Medium | Oxtr-expressing neurons in prairie vole that project to the nucleus accumbens (NAcc) were mapped using Oxtr-ires-Cre knock-in voles; Oxtr-expressing neurons projecting to NAcc originate from anterior olfactory nucleus, PFC, ACC, insular cortex, paraventricular thalamus, basolateral amygdala, and cortical amygdaloid areas, defining OXTR-dependent circuits for social behavior. | PMID:33092784 | Neuroscience |
| 2019 | Medium | OXTR DNA methylation modulates the effect of intranasal oxytocin on brain responses to social interaction (Prisoner's Dilemma fMRI); OXTR methylation did not modulate OT effects in previously reported regions (caudate, amygdala, insula) but did modulate OT effects on precuneus, visual cortex, and lateral septum, with some effects being sex-specific in rs53576 GG individuals. | PMID:30624029 | Genes, brain, and behavior |
| 2018 | Low | Increased OXTR DNA methylation is associated with attenuated resting parasympathetic tone (lower high-frequency heart rate variability), and this relationship is mediated by increased gray matter volume of the central amygdala. | PMID:30257007 | Social cognitive and affective neuroscience |
| 2022 | Medium | OXTR protein forms aggregates in MPS I and MPS II patient-derived cells; these aggregates disappear upon treatment with the enzyme deficient in the respective MPS type (causing GAG degradation), suggesting that accumulated GAGs interact with OXTR to induce aggregate formation rather than changes in OXTR expression levels. | PMID:35537249 | European journal of cell biology |
| 2017 | Low | Sequence variants in the OXTR gene, including one missense mutation, were identified in MRKHS patients with uterovaginal aplasia, suggesting OXTR mutations may impair receptor function and contribute to defective uterine development. | PMID:28815558 | Acta obstetricia et gynecologica Scandinavica |

## Citations

- PMID:19003903
- PMID:22999795
- PMID:25346204
- PMID:26377392
- PMID:28815558
- PMID:30257007
- PMID:30518695
- PMID:30624029
- PMID:30650536
- PMID:31251963
- PMID:33092784
- PMID:33707208
- PMID:34489531
- PMID:35537249
- PMID:36045118
- PMID:37648002
