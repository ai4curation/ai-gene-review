---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/SVIL
affinage_run_date: 2026-06-10T10:51:54
uniprot_accession: O95425
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 4
citation_count: 4
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for SVIL (human)

## Current model (mechanistic narrative)

SVIL (supervillin) is a membrane- and F-actin-associated scaffolding protein that physically couples the actin cytoskeleton to the plasma membrane and coordinates actomyosin-dependent processes [PMID:9867483]. It has a bipartite architecture: an N-terminus carrying nuclear localization signals and a C-terminus bearing villin-homologous actin-binding sequences plus a headpiece [PMID:9867483]. During cytokinesis, PLK1 phosphorylates SVIL at Ser238, driving its localization to the central spindle and association with PRC1; in this position SVIL bridges the central spindle and the contractile ring, and its N-terminal myosin-II-binding region is required to activate myosin II at the equatorial cortex for cleavage furrow ingression [PMID:23750008]. Beyond cytokinesis, SVIL influences cellular phenotype and motility through actomyosin-linked signaling: its loss in vascular smooth muscle cells shifts cells toward a synthetic phenotype via KLF4/PDGF signaling and alters migration through the RhoA/ROCK pathway [PMID:36475054], and in ovarian cancer cells SVIL supports TGFβ1/Smad2/3 activation to promote proliferation, EMT, and cisplatin resistance under hypoxia [PMID:39197416].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0008092 cytoskeletal protein binding, GO:0060090 molecular adaptor activity
- **localization:** GO:0005886 plasma membrane, GO:0005856 cytoskeleton
- **pathway (Reactome):** R-HSA-1640170 Cell Cycle, R-HSA-162582 Signal Transduction
- **partners:** PRC1, PLK1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1998 | Medium | Human supervillin (SVIL) is a 205-kDa F-actin binding protein that is tightly associated with both actin filaments and plasma membranes, forming a high-affinity link between the actin cytoskeleton and the membrane. The protein has a bipartite structure: the NH2-terminus contains nuclear localization signals, and the COOH-terminus contains actin-binding sequences homologous to villin segments 2-6 plus the headpiece. | PMID:9867483 | Genomics |
| 2013 | High | PLK1 phosphorylates SVIL at Ser238, which promotes SVIL localization to the central spindle and association with PRC1. Phosphorylated SVIL acts as a molecular link between the central spindle and the contractile ring to coordinate myosin II activation at the equatorial cortex during cytokinetic furrowing. SVIL's myosin-II-binding region (N-terminus) is required for myosin II activation; deletion of this region (ΔMyo-SVIL), but not the actin-binding region (ΔAct-SVIL), reduced myosin II activation and caused furrowing defects. Expression of a non-phosphorylatable S238A-SVIL mutant inhibited myosin II activation and induced aberrant furrowing. | PMID:23750008 | Journal of cell science |
| 2022 | Medium | SVIL knockdown in vascular smooth muscle cells (vSMCs) via CRISPR/Cas9 induced phenotypic modulation to the synthetic phenotype via Krüppel-like factor 4 and platelet-derived growth factor signaling, and affected vSMC migration via the RhoA/ROCK pathway. | PMID:36475054 | Neurology. Genetics |
| 2024 | Medium | SVIL knockdown inhibited activation of the TGFβ1/Smad2/3 pathway in ovarian cancer cells under hypoxic conditions, attenuating cell proliferation, migration, invasion, EMT, and increasing cisplatin-induced apoptosis. In nude mouse in situ tumor models, SVIL knockdown significantly inhibited tumor growth and metastasis. | PMID:39197416 | Gynecologic oncology |

## Citations

- PMID:23750008
- PMID:36475054
- PMID:39197416
- PMID:9867483
