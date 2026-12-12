---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ART5
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q96L15
self_evaluation_pairwise: 
faith_pct: 100.0
n_discoveries: 7
citation_count: 7
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ART5 (human)

## Current model (mechanistic narrative)

ART5 (ARTC5) is a secreted, non-GPI-anchored mono-ADP-ribosyltransferase of the ecto-ART family that uses NAD+ to transfer single ADP-ribose moieties onto the guanidino groups of arginine residues in target proteins, with expression enriched in testis [PMID:10331646, PMID:15078170]. Unlike GPI-anchored family members, ART5 lacks a C-terminal GPI-anchor signal and is released as a soluble protein [PMID:10448534, PMID:11587854]. Its catalytic behavior is bifunctional and substrate-concentration-dependent: at low NAD+ it acts predominantly as an NAD glycohydrolase, while at higher NAD+ it shifts toward transferase activity, a switch driven by stoichiometric auto-ADP-ribosylation that adds at least two ADP-ribose moieties and converts the enzyme from an NADase to a transferase [PMID:10542202]. A highly acidic C-terminal region is essential for catalysis [PMID:10331646]. Beyond its enzymatic identity, ART5 has a role in castration-resistant prostate cancer cells, where it is recruited by lncRNA FALEC to PARP1 and is indispensable for the FALEC-PARP1 interaction and PARP1-mediated self-PARylation; ART5 loss reduces cancer cell viability and restores NAD+ levels [PMID:36913068].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016740 transferase activity, GO:0016787 hydrolase activity
- **localization:** GO:0005576 extracellular region
- **pathway (Reactome):** *(none)*
- **partners:** PARP1, FALEC
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1999 | High | ART5 (murine) exhibits significant NAD glycohydrolase (NADase) activity in addition to ADP-ribosyltransferase activity. At low NAD concentrations (10 µM), ART5 functions primarily as an NADase, but at higher NAD concentrations (1 mM), transferase activity increases while NADase activity falls. This switch in catalytic activity is correlated with auto-ADP-ribosylation of ART5, which is stoichiometric, results in addition of at least two ADP-ribose moieties, and converts ART5 from an NADase to a transferase. | PMID:10542202 | The Journal of biological chemistry |
| 1999 | Medium | ART5 lacks a GPI-anchor signal sequence at its carboxyl terminus (unlike ART1 and ART2) and is predicted and confirmed to be a secreted protein rather than a GPI-anchored ectoenzyme. | PMID:10448534, PMID:11587854 | Annual review of nutrition |
| 1999 | Medium | ART5 catalyzes mono-ADP-ribosylation by transferring the ADP-ribose moiety of NAD to the guanidino group of arginine residues on target proteins, consistent with the family of NAD:arginine ADP-ribosyltransferases. A highly acidic region near the carboxy terminus is required for enzymatic activity, as disruption by in vitro mutagenesis results in loss of activity. | PMID:10331646 | Molecular and cellular biochemistry |
| 2001 | Medium | Mouse ART5 is a single-copy gene mapping to chromosome 7 at offset 49.6 cM, near Art1, Art2a, and Art2b. The gene encompasses six exons spanning 8 kb; a single long exon encodes the catalytic domain. Six splice variants were identified. The secreted ART5 protein exhibits potent NAD-glycohydrolase activity, confirmed by expression in Sf9 insect cells. | PMID:11587854 | Gene |
| 2004 | Low | ART5 expression is enriched in testis, with lower levels in heart and skeletal muscle, consistent with tissue-restricted extracellular signaling functions; it is a secretory (non-GPI-anchored) member of the ecto-ART family that uses NAD+ as substrate to transfer single ADP-ribose groups onto target proteins. | PMID:15078170 | Current medicinal chemistry |
| 2018 | Low | Human ART5 (ARTC5) is a secretory protein expressed by different cell types; protocols for monitoring ARTC5 expression and enzyme activity in soluble biological fluids are established, confirming its identity as a secreted mono-ADP-ribosyltransferase. | PMID:30097867 | Methods in molecular biology |
| 2023 | Medium | In castration-resistant prostate cancer (CRPC) cells, lncRNA FALEC directly interacts with PARP1 (by RNA pulldown and mass spectrometry) and recruits ART5 to enhance PARP1-mediated self-PARylation. Loss of ART5 decreased CRPC cell viability and restored NAD+ by inhibiting PARP1-mediated self PARylation. ART5 was found to be indispensable for FALEC-PARP1 interaction and regulation of PARP1-associated self-PARylation in vitro. | PMID:36913068 | Cellular oncology (Dordrecht, Netherlands) |

## Citations

- PMID:10331646
- PMID:10448534
- PMID:10542202
- PMID:11587854
- PMID:15078170
- PMID:30097867
- PMID:36913068
