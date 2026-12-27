---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATL1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q8WXF7
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 13
citation_count: 13
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATL1 (human)

## Current model (mechanistic narrative)

ATL1 (atlastin-1) is an oligomeric integral-membrane GTPase that catalyzes homotypic fusion of endoplasmic reticulum tubules to build and maintain the polygonal ER network, with a dedicated role in neuronal process formation [PMID:14506257, PMID:24908668, PMID:25761634]. It spans the membrane via two transmembrane domains that orient both the N-terminal GTP-binding domain and C-terminal domain to the cytoplasm, and it self-associates into oligomers [PMID:14506257]. Membrane fusion proceeds through nucleotide-dependent dimerization: crystal structures of the G and middle domains captured two conformations sharing a common G-domain dimer, and dimer formation in solution requires GTP or transition-state analogs rather than GDP alone, driving an extended-to-crossover conformational change that draws apposed membranes together [PMID:21220294]. Purified ATL1 is sufficient to remodel liposomes into branched tubules and polygonal networks and to catalyze fusion in vitro, activities blocked by GDP and dynasore [PMID:19573020, PMID:25761634]. Beyond ER shaping, ATL1 cooperates with VCP and its cofactor p47 so that tubular ER morphology supports efficient protein synthesis and dendritic spine formation, and ER fusion activity sustains lipid (phosphatidylcholine and cholesterol) synthesis tied to the membrane reservoir [PMID:26984393, PMID:bio_10.1101_2025.04.12.648519]. In neurons ATL1 localizes to the cis-Golgi, axonal growth cones, varicosities and branch points, and is required for axon formation and elongation, binding the partners NIPA1 and p24/REEP1 in this context [PMID:14506257, PMID:16537571, PMID:20816793]. ATL1 mutations cause SPG3A hereditary spastic paraplegia: disease variants variously impair GTP hydrolysis, dimerization, membrane fusion, or protein stability, although at least one common variant retains full in vitro activity, indicating fusion deficit is a key but not obligatory contributor to disease [PMID:16537571, PMID:25761634, PMID:17427918]. Patient iPSC-derived cortical neurons show impaired axon growth, synaptic protein/calcium deficits and axonal degeneration that are rescued by microtubule-binding agents or by LXR-agonist restoration of lipid and synaptic programs [PMID:24908668, PMID:41250225].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0003924 GTPase activity, GO:0140657 ATP-dependent activity
- **localization:** GO:0005783 endoplasmic reticulum, GO:0005794 Golgi apparatus, GO:0031410 cytoplasmic vesicle
- **pathway (Reactome):** R-HSA-1852241 Organelle biogenesis and maintenance, R-HSA-1266738 Developmental Biology
- **partners:** NIPA1, VCP, REEP1, TMED2, SPAST
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2003 | High | ATL1 (atlastin-1) is an integral membrane protein with two transmembrane domains, both N-terminal GTP-binding and C-terminal domains exposed to the cytoplasm. It self-associates to form oligomers (likely tetramers) in vivo, as demonstrated by yeast two-hybrid, co-immunoprecipitation, gel-exclusion chromatography, and chemical cross-linking. It localizes predominantly to the cis-Golgi in cultured cortical neurons, as shown by co-localization with Golgi markers and immunogold electron microscopy. | PMID:14506257 | The Journal of biological chemistry |
| 2006 | High | ATL1 is highly enriched in vesicular structures within axonal growth cones, varicosities, and axonal branch points in cultured cortical neurons. Knockdown of ATL1 by shRNA reduces the number of neuronal processes and impairs axon formation and elongation during development. Several SPG3A missense mutations have impaired GTPase activity, and may act in a dominant-negative manner by forming mixed oligomers with wild-type atlastin-1. | PMID:16537571 | Human molecular genetics |
| 2007 | Medium | ATL1 mutations in the GTPase domain interfere with Golgi maturation by preventing ER-derived vesicle budding, while mutations in other regions disrupt fission of ER-derived vesicles or their migration to Golgi targets. ATL1 co-immunoprecipitates p24 (a member of the p24/emp/gp25L family that regulates vesicle budding), suggesting a functional relationship in the early secretory pathway. | PMID:17321752 | Molecular and cellular neurosciences |
| 2009 | Medium | Purified ATL1 transforms phosphatidylserine liposomes into branched tubules and polygonal networks of tubules and vesicles in vitro, an activity inhibited by GDP and the dynamin inhibitor dynasore. GTPase domain mutations T162P and R217C decrease but do not completely prevent this membrane remodeling activity. ATL1 is incorporated into ER microsome-derived vesicles, implicating it in vesicle formation. | PMID:19573020 | Journal of neurochemistry |
| 2011 | High | Crystal structures of ATL1 comprising the G and middle domains were solved in two different conformations, both revealing dimeric assemblies with a common GDP-bound G domain dimer. Dimer formation in solution occurs only in the presence of GTP and transition state analogs (not GDP alone), consistent with nucleotide-dependent dimerization. Solution scattering data indicate the protein adopts an extended dimeric conformation upon nucleotide binding. Several HSP-associated mutations affect this nucleotide-dependent dimerization mechanism. | PMID:21220294 | Proceedings of the National Academy of Sciences of the United States of America |
| 2010 | Medium | ATL1 and NIPA1 are direct binding partners, demonstrated by co-immunoprecipitation and confocal co-localization. Their endogenous expression and trafficking are mutually dependent on coexpression. HSP-causing mutations in atlastin-1 (R239C, R495W) cause sequestration of atlastin-1:NIPA1 complexes in the Golgi complex, while NIPA1 mutations (T45R, G106R) cause sequestration in the ER. Both atlastin-1 and NIPA1 mutations reduce axonal and dendritic sprouting in cultured rat cortical neurons. | PMID:20816793 | Molecular and cellular neurosciences |
| 2014 | Medium | ATL1 mediates homotypic fusion of ER tubules to form the polygonal ER network. A disease-associated mutation (P342S) in the hinge region between the GTPase and assembly domains impairs this function. SPG3A patient iPSC-derived neurons show impaired axon growth, and this defect can be rescued by microtubule-binding agents, establishing that tubular ER interactions with the microtubule cytoskeleton are important for axon growth in SPG3A. | PMID:24908668 | Human molecular genetics |
| 2015 | High | ATL1 is sufficient to catalyze membrane fusion and required for ER network formation. Biochemical analysis of SPG3A disease variants showed that some variants have clear deficits in GTP hydrolysis, dimer formation, and membrane fusion, but at least two disease variants (including the most frequently identified in SPG3A HSP patients) displayed wild-type levels of activity in all assays, including co-redistribution of ER-localized REEP1. This indicates that a deficit in membrane fusion activity of ATL1 is a key contributor but is not required for HSP causation. | PMID:25761634 | Molecular biology of the cell |
| 2016 | High | ATL1 cooperates with VCP (valosin-containing protein) and its cofactor p47 to regulate tubular ER formation, which in turn influences the efficiency of protein synthesis and controls dendritic spine formation in neurons. Knockdown or disease-mutation knockin of ATL1 reduces dendritic spine density. Augmenting protein synthesis (via leucine supplementation) ameliorates dendritic spine defects caused by ATL1 deficiency, placing ATL1 upstream of ER morphology and protein synthesis in dendritic spinogenesis. | PMID:26984393 | Nature communications |
| 2007 | Medium | An in-frame deletion (p.del436N) in ATL1 does not affect GTPase activity or interactions between atlastin and spastin, but causes a significant reduction in ATL1 protein levels in patient lymphoblasts, supporting a loss-of-function mechanism for this HSP mutation. | PMID:17427918 | Annals of neurology |
| 2025 | Medium | ATL-mediated ER fusion activity is essential for sustained lipid synthesis (phosphatidylcholine and cholesterol). In ATL-deleted mice, reduced ER membrane area correlates with decreased phosphatidylcholine and cholesterol synthesis. At calyx-type synapses in ATL-deleted mice, a reduced membrane reservoir (fewer presynaptic vesicles) leads to defective synaptic function and deafness, linking ATL1/ATL2 ER-shaping activity to synaptic vesicle pool maintenance. | PMID:bio_10.1101_2025.04.12.648519 | bioRxiv |
| 2022 | Low | ATL1 inhibits proliferation, migration, and invasion of trophoblast (HTR-8/SVneo) cells through inhibition of the mTOR signaling pathway. Downregulation of ATL1 increased p-p70S6K and p-mTOR levels, while upregulation decreased them. Rapamycin (mTOR inhibitor) reversed the promotive effect of ATL1 knockdown on proliferation and invasion. | PMID:36193555 | Journal of biochemical and molecular toxicology |
| 2025 | Medium | SPG3A patient iPSC-derived cortical projection neurons show significant reductions in synaptic genes and proteins (compared to controls), reduced calcium activity, and axonal degeneration. Treatment with LXR623 (an LXR agonist) rescues synaptic protein levels, calcium activity, and axonal degeneration, and restores lipid and synaptic gene expression patterns, implicating lipid metabolism and synaptic dysfunction as downstream consequences of ATL1 loss. | PMID:41250225 | Acta neuropathologica communications |

## Citations

- PMID:14506257
- PMID:16537571
- PMID:17321752
- PMID:17427918
- PMID:19573020
- PMID:20816793
- PMID:21220294
- PMID:24908668
- PMID:25761634
- PMID:26984393
- PMID:36193555
- PMID:41250225
- PMID:bio_10.1101_2025.04.12.648519
