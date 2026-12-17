---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP13A4
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q4VNC1
self_evaluation_pairwise: 
faith_pct: 100.0
n_discoveries: 8
citation_count: 8
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP13A4 (human)

## Current model (mechanistic narrative)

ATP13A4 is a P5-subfamily P-type ATPase that functions as a polyamine transporter driving cellular uptake of spermidine and spermine, thereby shaping intracellular and extracellular polyamine pools [PMID:37371498, PMID:bio_10.1101_2025.04.04.25325117]. It displays the catalytic signature of active P-type ATPases, undergoing autophosphorylation, and localizes to compartments of the endosomal system, with reported endoplasmic reticulum localization in heterologous overexpression systems [PMID:29505581, PMID:19731010]. In cancer cell models, ATP13A4 expression level sets the magnitude of polyamine import: its upregulation accounts for elevated polyamine uptake and confers polyamine-dependent phenotypes when introduced into non-tumorigenic cells, while overexpression in lung adenocarcinoma cells expands and accelerates turnover of the polyamine pool and sensitizes cells to ferroptosis and irradiation-induced death [PMID:37371498, PMID:42155747]. In the brain, ATP13A4 is expressed in neural tissue with a developmental peak during neurogenesis, and astrocytic ATP13A4 constrains extracellular polyamine levels; its loss in knockout mice redistributes brain polyamines, increases excitatory synapse number and activity, and enhances astrocyte-driven synaptogenesis, identifying extracellular spermidine as a synaptogenic cue under its control [PMID:22207337, PMID:bio_10.1101_2025.04.04.25325117]. The gene has been linked to neurodevelopmental phenotypes through a chromosomal inversion disrupting ATP13A4 in a child with language delay, and an autism-associated E646D variant abolishes the increase in intracellular calcium seen with wild-type overexpression [PMID:15925480, PMID:19731010].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005215 transporter activity, GO:0140657 ATP-dependent activity, GO:0016787 hydrolase activity
- **localization:** GO:0005768 endosome, GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-1430728 Metabolism, R-HSA-382551 Transport of small molecules
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2004 | Medium | ATP13A4 (Atp13a4) is a member of the P5 subfamily of P-type ATPases; its mRNA expression is restricted to brain and stomach in mice, unlike the broadly expressed Atp13a1-3. Amino acid sequence comparisons indicate Atp13a2-5 are orthologous to yeast Yor291w. | PMID:15381061 | Biochemical and biophysical research communications |
| 2005 | Medium | ATP13A4 encodes a cation-transporting P-type ATPase whose gene comprises 30 exons spanning 152 kb of genomic DNA on chromosome 3q, producing a 3591-bp transcript; the gene is disrupted by a chromosomal inversion breakpoint in a child with language delay. | PMID:15925480 | Genomics |
| 2010 | Medium | ATP13A4 localizes to the endoplasmic reticulum (ER) in COS-7 cells, and its overexpression causes a significant increase in intracellular calcium levels as measured by ratiometric fura-2 AM imaging; the autism-associated E646D variant fails to increase intracellular calcium, indicating a loss-of-function defect in calcium regulation. | PMID:19731010 | Cellular and molecular neurobiology |
| 2011 | Low | ATP13A4 protein is expressed in the cerebral cortex, hippocampus, brainstem, and cerebellum of adult mouse brain, and Atp13a4 mRNA is differentially expressed across these regions; expression peaks around embryonic days 15–17 during neurogenesis. | PMID:22207337 | Cellular & molecular biology letters |
| 2018 | Medium | ATP13A4 undergoes autophosphorylation, a hallmark catalytic property of P-type ATPases required for substrate transport; ATP13A4 localizes to compartments of the endosomal system and likely contains 10 transmembrane helices. ATP13A4 cannot complement deletion of either the yeast P5A ATPase SPF1 or the P5B ATPase YPK9. | PMID:29505581 | PloS one |
| 2023 | High | ATP13A4 functions as a polyamine transporter; its upregulation in MCF7 breast cancer cells is responsible for elevated cellular polyamine uptake. Overexpression of ATP13A4 in non-tumorigenic MCF10A cells confers a MCF7-like polyamine phenotype, including increased uptake of BODIPY-labeled polyamines and increased sensitivity to polyamine cytotoxicity. | PMID:37371498 | Biomolecules |
| 2025 | High | ATP13A4 drives cellular polyamine uptake in astrocytes and constrains extracellular polyamine levels; constitutive Atp13a4 knockout mice show redistribution of brain polyamines (reduced cortical levels, accumulation in cerebrospinal fluid), increased excitatory synapse number and synaptic activity, reduced astrocyte morphological complexity, and enhanced astrocyte-driven excitatory synaptogenesis. Exogenous spermidine recapitulates the synaptic effects, identifying extracellular spermidine as a synaptogenic cue controlled by astrocytic ATP13A4. | PMID:bio_10.1101_2025.04.04.25325117 | bioRxiv |
| 2026 | Medium | ATP13A4 overexpression in lung adenocarcinoma cells disrupts polyamine homeostasis by increasing overall polyamine pool size and accelerating turnover of spermidine and spermine, thereby enhancing sensitivity to ferroptosis and increasing cell death after X-ray irradiation. | PMID:42155747 | International journal of biological macromolecules |

## Citations

- PMID:15381061
- PMID:15925480
- PMID:19731010
- PMID:22207337
- PMID:29505581
- PMID:37371498
- PMID:42155747
- PMID:bio_10.1101_2025.04.04.25325117
