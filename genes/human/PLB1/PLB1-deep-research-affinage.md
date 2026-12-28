---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/PLB1
affinage_run_date: 2026-06-10T06:43:35
uniprot_accession: Q6P1J6
self_evaluation_pairwise: win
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

# Affinage mechanistic annotation for PLB1 (human)

## Current model (mechanistic narrative)

PLB1 encodes a fungal phospholipase B that accounts for the major detectable lysophospholipase and phospholipase B activity in cell extracts and supernatants, deacylating glycerophospholipids—specifically phosphatidylcholine and phosphatidylethanolamine but not phosphatidylinositol [PMID:8051052]. The enzyme carries a Gly-X-Ser-X-Gly catalytic motif characteristic of lipolytic enzymes [PMID:9809417] and combines hydrolase activity with lysophospholipase transacylase activity [PMID:12595473, PMID:15826239]. Its subcellular fate is governed by two distinct sequence elements: an N-terminal leader peptide essential for secretion of all three enzymatic activities, and a C-terminal GPI anchor attachment motif that retains the bulk of activity in the cell wall, such that deleting the GPI motif redistributes activity to secreted and cytosolic fractions [PMID:15826239]. In pathogenic fungi, secreted PLB1 promotes host invasion and immune evasion: it is secreted during gastric mucosal invasion and is required for crossing the gastrointestinal tract and hematogenous dissemination in C. albicans [PMID:11535799], and in C. neoformans it releases arachidonic acid from arachidonoyl-phosphatidylcholine to drive fungal eicosanoid production and survival against macrophage defenses [PMID:12595473]. In Trichosporon asahii, PLB1 drives lung epithelial invasion by downregulating Cav1, activating JAK/STAT3 signaling, and promoting Arg2-dependent arginine synthesis to suppress antifungal defenses [PMID:41572281]. Beyond its enzymatic and virulence roles, PLB1 also functions in stress physiology: in fission yeast S. pombe it acts synergistically with the cAMP/PKA pathway in hypertonic (KCl-specific) stress responses, with cAMP pathway gain-of-function rescuing the osmosensitive defect of plb1Δ, and influences activation of the Sty1 MAPK pathway [PMID:12715160, PMID:36112198].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016787 hydrolase activity, GO:0140096 catalytic activity, acting on a protein, GO:0016740 transferase activity
- **localization:** GO:0005576 extracellular region, GO:0005618 cell wall
- **pathway (Reactome):** R-HSA-1430728 Metabolism, R-HSA-1643685 Disease
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1994 | High | The S. cerevisiae PLB1 gene encodes a protein responsible for all detectable lysophospholipase and phospholipase B activity in cell extracts and culture supernatants; a plb1Δ mutant showed no residual activity, and PLB1 is specifically responsible for deacylation products of phosphatidylcholine and phosphatidylethanolamine but not phosphatidylinositol. | PMID:8051052 | The Journal of biological chemistry |
| 1996 | Medium | In Torulaspora delbrueckii, PLB1 encodes a single gene (or polypeptide) responsible for all phospholipase B activity under both acidic and alkaline conditions; disruption of PLB1 abolishes all activity and increases cell survival during incubation in water, while PLB1 overexpression accelerates cell death, demonstrating that phospholipase B activity is a determinant of yeast survival. | PMID:8978095 | FEMS microbiology letters |
| 1998 | Medium | C. albicans PLB1 encodes a 605-amino-acid protein containing the conserved Gly-X-Ser-X-Gly catalytic motif found in lipolytic enzymes; PLB1 expression is regulated as a function of morphogenic transition (higher in blastospores and pseudohyphae than germ-tube cells) and is negatively regulated by the transcriptional repressor TUP1. | PMID:9809417 | FEMS microbiology letters |
| 2001 | Medium | C. albicans PLB1 encodes the predominant secreted phospholipase B (Plb1); Plb1 is secreted during invasion of the gastric mucosa as demonstrated by immunofluorescence and immunoelectron microscopy, and is required for crossing the gastrointestinal tract and hematogenous dissemination. | PMID:11535799 | Microbiology (Reading, England) |
| 2003 | Medium | Cryptococcus neoformans PLB1 is a secreted enzyme with lysophospholipase hydrolase and lysophospholipase transacylase activities that is required for virulence via the respiratory tract; PLB1 is required for release of arachidonic acid from arachidonoyl-phosphatidylcholine and for fungal eicosanoid production, suggesting a mechanism by which PLB1 facilitates survival against macrophage antifungal defenses. | PMID:12595473 | Infection and immunity |
| 2003 | Medium | In fission yeast S. pombe, Plb1 is required for viability under high-osmolarity conditions and for normal osmotic stress-induced gene expression; unlike Spc1 MAPK mutants, plb1Δ cells are not hypersensitive to oxidative or temperature stress, placing Plb1 in a distinct osmostress pathway. Additionally, gain-of-function in the cAMP pathway rescues the osmosensitive growth defect of plb1Δ, indicating that the cAMP pathway is a potential downstream target of Plb1. | PMID:12715160 | Molecular genetics and genomics : MGG |
| 2005 | High | Cryptococcus neoformans PLB1 contains an N-terminal leader peptide (LP) and a C-terminal GPI anchor attachment motif; the LP is essential for secretion of PLB1 and all three of its enzymatic activities (PLB, lysophospholipase, lysophospholipase transacylase), while the GPI anchor retains PLB1 in the cell wall (75–86% of activity), and deletion of the GPI motif redistributes activity to secreted and cytosolic fractions (36–54% secreted vs <5% for wild-type). | PMID:15826239 | The Biochemical journal |
| 2022 | Medium | In S. pombe, Plb1 and the cAMP/PKA pathway play synergistic roles in hypertonic stress response specifically to KCl but not sorbitol; deletion of cgs1 (constitutively active Pka1) or transcription factor rst2 partially rescues plb1Δ KCl sensitivity; Pka1-GFP localizes to nucleus and cytoplasm in plb1Δ (compared to cytoplasm only in cyr1Δ), indicating Plb1 does not regulate Pka1 nuclear localization. | PMID:36112198 | Current genetics |
| 2024 | Low | A missense mutation (92Phe→Ile) in S. pombe plb1 extends chronological lifespan; the plb1 mutation reduces cellular membrane and cell wall integrity and activates the Sty1 MAPK pathway via phosphorylation. | PMID:38424265 | Molecular genetics and genomics : MGG |
| 2026 | Medium | PLB1 from Trichosporon asahii mediates invasion of lung epithelial cells; PLB1-overexpressing T. asahii downregulates Cav1 expression in AT-II cells, activates JAK/STAT3 signaling, and promotes arginine synthesis (via Arg2), suppressing antifungal defenses; Cav1 overexpression partially reverses these effects, and Arg2 overexpression counteracts antifungal capacity restored by Cav1 overexpression. | PMID:41572281 | Respiratory research |

## Citations

- PMID:11535799
- PMID:12595473
- PMID:12715160
- PMID:15826239
- PMID:36112198
- PMID:38424265
- PMID:41572281
- PMID:8051052
- PMID:8978095
- PMID:9809417
