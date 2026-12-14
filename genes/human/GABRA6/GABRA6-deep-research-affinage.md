---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/GABRA6
affinage_run_date: 2026-06-09T23:54:44
uniprot_accession: Q16445
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 6
citation_count: 6
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for GABRA6 (human)

## Current model (mechanistic narrative)

GABRA6 encodes the α6 subunit of GABAA receptors, an inhibitory ligand-gated chloride channel, and assembles into both αβγ and αβδ receptor complexes whose gating and surface expression depend on intact α6 subunit function [PMID:21930603]. The childhood-absence-epilepsy-associated mutation R46W impairs receptor function across complex types: in α6(R46W)β2γ2L receptors it slows deactivation and increases desensitization, while in α6(R46W)β2δ receptors it abolishes desensitization and accelerates deactivation, and in both cases it reduces single-channel mean open times, burst durations, current density, and the surface expression of α6, β2, and δ subunits—heterozygous coexpression yields intermediate phenotypes by altering subunit incorporation ratios [PMID:21930603]. Beyond its core channel role, GABRA6 expression and protein activity are modulated by distinct regulatory inputs: in cortical neurons of a TBI+PTSD model, Smad3/4 signaling upregulates Gabra6, and the protein interacts with Homer1 to activate downstream cAMP signaling, with Gabra6 knockdown, Homer1 deletion, or an antibody against Gabra6 site 218 each reducing PTSD-related outcomes [PMID:39665190]; in cerebellum, the antisense lncRNA ARBAG cleaves GABRA6 mRNA at a complementary region to shift isoform ratios toward a dysfunctional product not recruited for insulin-mediated synapse strengthening [PMID:37498167]. The human GABRA6 gene maps to distal chromosome 5q in a tight cluster with GABRA1 and GABRG2, a synteny conserved in the mouse chromosome 11 cluster [PMID:8020978, PMID:9105679].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005215 transporter activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-112316 Neuronal System, R-HSA-162582 Signal Transduction
- **partners:** GABRB2, GABRG2, GABRD, HOMER1
- **complexes:** GABAA receptor

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2011 | High | The CAE-associated GABRA6 mutation R46W impairs gating and assembly of both α6(R46W)β2γ2L and α6(R46W)β2δ receptors expressed in HEK 293T cells: mutant receptors show reduced current density; α6(R46W)β2γ2L currents desensitize more and deactivate slower; α6(R46W)β2δ receptors do not desensitize but deactivate faster; both have reduced single-channel mean open times and burst durations. Surface levels of coexpressed α6(R46W), β2, and δ (but not γ2L) subunits are decreased. Heterozygous coexpression produces intermediate macroscopic amplitudes by altering subunit incorporation ratios. | PMID:21930603 | The Journal of physiology |
| 2024 | Medium | In a mouse TBI+PTSD model, Smad3/4 complex activation drives upregulation of Gabra6 expression in cortical neurons. Gabra6 protein interacts with Homer1, activating downstream cAMP signaling. Knockdown of cortical Gabra6 mitigated PTSD-related behavioral outcomes, and Homer1KO-Nestin mice showed reduced PTSD susceptibility. A monoclonal antibody targeting site 218 of Gabra6 ameliorated PTSD development. | PMID:39665190 | Advanced science (Weinheim, Baden-Wurttemberg, Germany) |
| 2023 | Medium | The antisense lncRNA ARBAG controls GABRA6 mRNA isoform ratios in cerebellum: the GG genotype of rs4454083 stabilizes ARBAG lncRNA, whose increased abundance leads to cleavage of GABRA6 mRNA at the complementary region, producing a dysfunctional GABRA6 protein not recruited for insulin-mediated synapse strengthening. This was demonstrated in human cerebellar cell lines and iPSCs. | PMID:37498167 | Human molecular genetics |
| 1994 | High | The human GABRA6 gene was localized to distal chromosome 5q and shown to be tightly linked to GABRA1 (alpha 1-subunit gene) and GABRG2 (gamma 2-subunit gene), establishing clustering of these GABAA receptor subunit genes on chromosome 5q. | PMID:8020978 | Genomics |
| 1997 | Medium | The mouse Gabra6 gene is tightly linked to the Gabra1-Gabrg2 subunit cluster on mouse chromosome 11, demonstrating conserved synteny with the human chromosome 5q cluster. | PMID:9105679 | Brain research. Molecular brain research |
| 2003 | Low | In Canavan disease knockout mice lacking aspartoacylase, microarray and real-time RT-PCR showed GABRA6 expression is reduced 119-fold compared to wild-type, accompanied by lower GABA levels, suggesting GABRA6 expression is coupled to normal brain GABA metabolism and its loss contributes to Canavan disease pathophysiology. | PMID:12909286 | Brain research bulletin |

## Citations

- PMID:12909286
- PMID:21930603
- PMID:37498167
- PMID:39665190
- PMID:8020978
- PMID:9105679
