---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/FLRT1
affinage_run_date: 2026-06-09T23:54:43
uniprot_accession: Q9NZU1
self_evaluation_pairwise: win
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

# Affinage mechanistic annotation for FLRT1 (human)

## Current model (mechanistic narrative)

FLRT1 is a glycosylated type I transmembrane protein that couples cell-cell adhesion to FGF receptor signalling during neural development [PMID:10644439, PMID:16872596]. Its extracellular region engages multiple partners: the leucine-rich repeat domain mediates homophilic localization to cell-cell contacts and heterophilic trans-interactions with latrophilin adhesion-GPCRs and Unc5 guidance receptors, the latter resolved structurally as a FLRT:Unc5:latrophilin ternary complex that further oligomerizes into a higher-order super-complex controlling adhesion [PMID:16872596, PMID:27091502], while the fibronectin type III domain binds FGFR1 in cis with micromolar affinity [PMID:28698826]. FGFR1 kinase, together with a Src family kinase, phosphorylates cytoplasmic tyrosine residues of FLRT1; a phosphorylation-deficient Y3F mutant drives ligand-independent chronic MAPK activation, and FLRT1 with FGFR activation promotes neurite and dendrite outgrowth through MAPK, establishing a phosphorylation-dependent feedback loop [PMID:20421966]. In the developing cortex, FLRT1/3-mediated intercellular adhesion constrains migrating neuron speed and lateral dispersion, thereby suppressing cortical folding, and these adhesive properties cooperate with progenitor dynamics to determine gyrification [PMID:28475893, PMID:40877293].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098631 cell adhesion mediator activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology, R-HSA-1500931 Cell-Cell communication
- **partners:** FGFR1, LPHN3, UNC5D, FLRT3, SRC
- **complexes:** FLRT:Unc5:latrophilin ternary complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1999 | Medium | FLRT1 is a type I transmembrane protein containing 10 leucine-rich repeats flanked by cysteine-rich regions, a fibronectin/collagen-like domain, and an intracellular tail; when expressed in SF9 and COS-1 cells it migrates as a ~90-kDa glycosylated protein. | PMID:10644439 | Genomics |
| 2006 | Medium | FLRT1 (and other FLRT family members) localizes to cell-cell contacts (co-localizing with the focal adhesion marker vinculin) in a homophilic manner, and all three FLRTs physically interact with FGFR1 and can be induced by FGF-2 activation, implicating FLRT1 as a regulator of FGF receptor signalling. | PMID:16872596 | Developmental biology |
| 2010 | High | FLRT1 is phosphorylated on cytoplasmic tyrosine residues by FGFR1 kinase, with a non-receptor Src family kinase (SFK) also implicated (possibly acting via potentiation of FGFR1 kinase activity rather than directly). A phosphorylation-deficient mutant (Y3F-FLRT1) causes ligand-independent chronic MAPK activation suppressible by FGFR1 or Src inhibitors. FLRT1 alone induces a multipolar phenotype in SH-SY5Y neuroblastoma cells, whereas FLRT1 combined with FGFR activation (or Y3F-FLRT1) drives neurite outgrowth via MAPK activation, replicated in primary hippocampal dendrite outgrowth assays. FGFR1, FLRT1, and activated Src co-localize and traffic toward the soma. | PMID:20421966 | PloS one |
| 2016 | High | FLRT proteins (including FLRT1-3) interact with both latrophilin adhesion-GPCRs (Lphn1-3) and Unc5 guidance receptors. Crystal structures of the FLRT2:Unc5D:Lphn3 ternary complex reveal a 1:1:2 stoichiometry (Lphn3 dimerizes when bound to FLRT2:Unc5), and this complex further dimerizes into a 2:2:4 'super-complex' via a binding motif in the Unc5D TSP1 domain. Unc5D interacts with FLRT2 in cis to control cell adhesion in response to trans-presented Lphn3. | PMID:27091502 | Nature communications |
| 2017 | High | Genetic deletion of FLRT1 and FLRT3 together in mice reduces intercellular adhesion of migrating cortical neurons, increases neuron migration speed, and causes clustering in the cortical plate, resulting in macroscopic cortical sulcus formation with preserved laminar organization and normal radial glial morphology—demonstrating that FLRT1/3-mediated intercellular adhesion directly constrains neuron migration and cortex folding. | PMID:28475893 | Cell |
| 2017 | Medium | The FnIII domain of FLRT1 (as well as FLRT2 and FLRT3) directly binds FGFR1 in a cis interaction, with all three FnIII domains showing µM-range affinity for FGFR1 as measured by Surface Plasmon Resonance; a strand-strand cystine bridge within the FnIII fold significantly contributes to its structural stability. | PMID:28698826 | PeerJ |
| 2025 | High | Combining FLRT1/3 double knockout (reduced neuronal adhesion, faster migration) with additional deletion of Cep83 (intermediate progenitor expansion) greatly enhances sulcus formation, while combining it with Fgf10 deletion (apical progenitor expansion, relatively fewer FLRT-mutant neurons) enhances gyrus formation—establishing that FLRT1/3 adhesive properties and cell density/migration cooperate with progenitor dynamics to determine cortical gyrification. | PMID:40877293 | Nature communications |

## Citations

- PMID:10644439
- PMID:16872596
- PMID:20421966
- PMID:27091502
- PMID:28475893
- PMID:28698826
- PMID:40877293
