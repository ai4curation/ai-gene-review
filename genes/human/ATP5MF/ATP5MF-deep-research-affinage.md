---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP5MF
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P56134
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 5
citation_count: 5
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP5MF (human)

## Current model (mechanistic narrative)

ATP5MF (ATP5J2) encodes the f subunit of the mitochondrial ATP synthase, positioned at the base of the enzyme's peripheral stalk, where it governs supramolecular organization of the complex rather than its core catalytic chemistry: its loss leaves other ATP synthase subunits and synthetic/hydrolytic activity intact but disrupts crista architecture and reduces permeability transition pore size, with re-expression restoring both mitochondrial morphology and PTP-dependent swelling [PMID:33979610]. Through these structural and bioenergetic roles, ATP5MF integrates into broader mitochondrial signaling: it physically interacts with mitochondrial Connexin 43 in osteocytes in a manner linked to hemichannel-mediated ion and ATP transfer across the inner membrane [PMID:36346745], and it associates with calcium-handling and fission machinery (MCU, VDAC1, TRPML1, DRP1), undergoing MCU-dependent upregulation and oligomerization that drives mitochondrial fission under environmental PFOS stress [PMID:39983639]. Consistent with a dependency on intact mitochondrial function, silencing ATP5MF impairs membrane potential and mitochondrial structure and suppresses proliferation, migration, and xenograft growth in triple-negative breast cancer cells [PMID:39402579]. No structural model of the f subunit within the human enzyme or its mode of recruitment to partner complexes has been characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005198 structural molecule activity
- **localization:** GO:0005739 mitochondrion
- **pathway (Reactome):** R-HSA-1430728 Metabolism
- **partners:** GJA1, MCU, VDAC1, TRPML1, DRP1
- **complexes:** mitochondrial ATP synthase

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2021 | High | The f subunit (ATP5J2/ATP5MF) is localized at the base of the ATP synthase peripheral stalk. Its downregulation via RNA interference does not alter the amounts of other ATP synthase subunits or ATP synthase synthetic/hydrolytic activity, but does cause abnormal crista organization and decreases permeability transition pore (PTP) size. Re-expression of the f subunit in knockdown cells rescues mitochondrial morphology and PTP-dependent swelling, establishing a direct role for the f subunit in ATP synthase dimer stability, cristae organization, and regulation of PTP size. | PMID:33979610 | Cell reports |
| 2022 | Medium | Mitochondrial Connexin 43 (mtCx43) physically interacts with ATP5J2 (ATP synthase subunit F) in osteocytes, as confirmed by Förster resonance energy transfer (FRET) and protein pull-down assay. This interaction is associated with mtCx43 hemichannel-mediated regulation of mitochondrial ATP generation through K+, H+, and ATP transfer across the mitochondrial inner membrane. | PMID:36346745 | eLife |
| 2015 | Low | ATP5J2 was identified as a component of native Connexin 43 (Cx43) protein complexes isolated from healthy human articular chondrocytes, but not from osteoarthritis patient samples, detected by immunoaffinity purification and LC-MS/MS proteomics, with validation by Western blot and immunolocalization. | PMID:25903580 | Molecular & cellular proteomics : MCP |
| 2025 | Medium | Under PFOS exposure in human hepatocytes (MIHA) and mouse liver, ATP5J2 interacts with MCU (mitochondrial calcium uniporter), VDAC1, TRPML1, and DRP1. PFOS upregulates ATP5J2, which undergoes oligomerization. Knockdown of ATP5J2 alleviates PFOS-induced mitochondrial fission. Knockdown of MCU reverses the PFOS-induced increase in ATP5J2, placing MCU upstream of ATP5J2 in the pathway regulating mitochondrial fission. | PMID:39983639 | Journal of hazardous materials |
| 2024 | Medium | Silencing ATP5MF in TNBC cell lines (MDA-MB-231 and BT-549) by siRNA reduced cell growth, colony formation, and migration in vitro, and hindered xenograft tumor growth in vivo. ATP5MF knockdown also impaired mitochondrial functions, including decreased mitochondrial membrane potential as measured by JC-1 staining and structural changes detected by electron microscopy. | PMID:39402579 | Journal of translational medicine |

## Citations

- PMID:25903580
- PMID:33979610
- PMID:36346745
- PMID:39402579
- PMID:39983639
