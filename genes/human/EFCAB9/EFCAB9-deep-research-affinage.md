---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/EFCAB9
affinage_run_date: 2026-06-09T23:54:42
uniprot_accession: A8MZ26
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 6
citation_count: 5
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for EFCAB9 (human)

## Current model (mechanistic narrative)

EFCAB9 is a cytoplasmic, bifunctional EF-hand Ca2+ sensor that serves as a pH and Ca2+ tuning element of the sperm CatSper calcium channel and is required for hyperactivated sperm motility and male fertility [PMID:31056283]. It binds the CatSper subunit CATSPERζ directly through a conserved IQ-like motif in a Ca2+-dependent, pH-sensitive manner, dissociating at elevated pH, and this interaction is evolutionarily conserved across divergent species [PMID:31056283, PMID:33946695]. Structurally, EFCAB9 assembles with CATSPERζ and ARMH2 into a cytosolic ternary subcomplex resolved by cryo-EM, and it further associates with the C2-domain subunit C2CD6, integrating it into the extended CatSper complex [PMID:34919125, PMID:41271765]. Through these interactions EFCAB9 enables pH-dependent and Ca2+-sensitive CatSper channel activation and the stable linear organization of CatSper Ca2+ signaling nanodomains along the flagellum; its loss abolishes channel gating, disrupts nanodomain arrangement, and eliminates the clockwise swim-path chirality of sperm [PMID:31056283, PMID:35438819, PMID:41271765].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140299 molecular sensor activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-1474165 Reproduction
- **partners:** CATSPERZ, ARMH2, C2CD6
- **complexes:** CatSper channel complex, EFCAB9-ARMH2-CATSPERζ ternary subcomplex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2019 | High | EFCAB9 is a cytoplasmic, bifunctional Ca2+ sensor that directly interacts with CATSPERζ (a subunit of the CatSper channel) in a Ca2+-dependent manner and dissociates from it at elevated pH, thereby modulating both CatSper channel activity and the linear organization of CatSper Ca2+ signaling nanodomains along the sperm tail. | PMID:31056283 | Cell |
| 2019 | High | Loss of EFCAB9 in knockout mice abolishes pH-dependent and Ca2+-sensitive activation of the CatSper channel and disrupts the linear arrangement of Ca2+ signaling nanodomains, resulting in compromised sperm motility and male subfertility. | PMID:31056283 | Cell |
| 2021 | Medium | A conserved IQ-like motif in CATSPERζ is required for its interaction with EFCAB9, and recombinant opossum EFCAB9 can interact with mouse CATSPERζ despite high sequence divergence, indicating evolutionary conservation of this pH-tuned Ca2+ sensor–channel subunit interaction. | PMID:33946695 | Cells |
| 2022 | Medium | EFCAB9 interacts with C2CD6, a newly identified CatSper subunit containing a calcium-dependent C2 domain; this interaction places EFCAB9 within an extended CatSper complex whose integrity is required for proper nanodomain organization on the flagellar membrane. | PMID:34919125 | Development (Cambridge, England) |
| 2022 | Medium | CatSper-mediated Ca2+ influx regulated by EFCAB9 controls the clockwise swim-path chirality of sperm; loss of EFCAB9 abolishes this chirality, as does pharmacological CatSper inhibition, establishing EFCAB9 as necessary for this motility parameter. | PMID:35438819 | FASEB journal |
| 2025 | High | EFCAB9 forms a cytosolic ternary subcomplex with ARMH2 and CATSPERζ within the CatSper channel, contributing to stable linear nanodomain assembly along the sperm tail and to pH/Ca2+ sensitivity of the channel; this was revealed by cryo-EM structural analysis combined with mass spectrometry. | PMID:41271765 | Nature communications |

## Citations

- PMID:31056283
- PMID:33946695
- PMID:34919125
- PMID:35438819
- PMID:41271765
