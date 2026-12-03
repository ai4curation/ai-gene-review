---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ARPC5L
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9BPX5
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 8
citation_count: 10
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ARPC5L (human)

## Current model (mechanistic narrative)

ARPC5L is an alternative isoform subunit of the Arp2/3 actin-nucleating complex whose incorporation confers branch-specific properties distinct from its paralog ARPC5, allowing the same machinery to drive different actin-dependent processes depending on stimulus and context [PMID:36662867]. At the structural level, ARPC5L versus ARPC5 incorporation defines the stability of ARPC1 within branch junctions and tunes actin network ultrastructure and protrusion characteristics, and the two isoforms differentially position Ena/VASP family elongators to produce isoform-specific effects on migration [PMID:36662867]. ARPC5L confers stimulus selectivity in the nucleus: in CD4 T cells it drives TCR-induced nuclear actin polymerization downstream of nuclear calcium-calmodulin and N-WASP signaling, whereas replication-stress-induced nuclear actin requires ARPC5 instead [PMID:37162507]. ARPC5L also acts as a force-dependent partner of the focal-adhesion protein talin 1, binding a cryptic mechanosensitive site exposed between talin rod helix bundles R1 and R2 under tension to mediate ECM stiffness sensing and substrate-dependent cell spreading [PMID:39167642, PMID:38328095, PMID:39344156, PMID:38895381]. Functionally, ARPC5L-containing Arp2/3 complex is required for the enhanced single-cell migration persistence driven by combined PI3K activation and KMT2D loss in mammary epithelial cells [PMID:38786098], while it is dispensable for macrophage phagocytosis and host-microbiota homeostasis, a role specific to ARPC5 [PMID:bio_10.1101_2024.07.18.604111].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0008092 cytoskeletal protein binding, GO:0005198 structural molecule activity, GO:0140299 molecular sensor activity
- **localization:** GO:0005634 nucleus, GO:0005829 cytosol
- **pathway (Reactome):** *(none)*
- **partners:** TLN1, ARPC1, WASL, PKD2
- **complexes:** Arp2/3 complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2023 | High | ARPC5L specifically drives nuclear actin polymerization upon TCR activation in CD4 T cells, while ARPC5 is required for cytoplasmic actin dynamics. TCR-induced nuclear actin polymerization requires nuclear calcium-calmodulin signaling and N-WASP upstream of ARPC5L. In contrast, DNA replication stress-induced nuclear actin polymerization specifically requires ARPC5 but not ARPC5L. | PMID:37162507 | eLife |
| 2023 | High | ArpC5L and ArpC5 differentially regulate Arp2/3 complex-dependent cell migration by defining structural stability of ArpC1 in branch junctions, determining protrusion characteristics, and affecting actin network ultrastructure. ArpC5 isoforms also differentially position Ena/VASP family actin elongators, which mediate isoform-specific effects on actin assembly, placing ArpC5/ArpC5L and Ena/VASP in a shared signaling pathway enhancing cell migration. | PMID:36662867 | Science advances |
| 2024 | High | Mutation of a mechanosensitive site between talin 1 rod-domain helix bundles R1 and R2 promotes binding of the Arp2/3 complex subunit ARPC5L to a cryptic site in talin, and this interaction mediates altered ECM stiffness sensing in cells. Cells bearing these talin mutations spread and exert tension on compliant substrates in an ARPC5L-dependent manner. | PMID:39167642, PMID:38328095 | Science advances |
| 2024 | Medium | Tension applied to the talin rod domain via a DNA-based molecular clamp induces binding of ARPC5L to a cryptic site within the talin structure, as shown by pull-down assays, demonstrating that ARPC5L binding to talin is force-dependent. | PMID:39344156, PMID:38895381 | ACS nano |
| 2024 | Medium | In mammary epithelial cells (MCF10A), combined PI 3-kinase activation (H1047R) and KMT2D inactivation induces ARPC5L gene expression, and ARPC5L depletion fully abolishes the enhanced single-cell migration persistence exhibited by these double-mutant cells, placing ARPC5L-containing Arp2/3 complex downstream of these oncogenic signals in mediating migration. | PMID:38786098 | Cells |
| 2024 | Medium | Loss of Arpc5l (but not Arpc5) in the murine hematopoietic system does NOT cause intestinal inflammation or impair macrophage phagocytosis and bacterial killing, establishing that Arpc5l-containing Arp2/3 complexes are dispensable for mononuclear phagocyte function and host-microbiota homeostasis, in contrast to Arpc5. | PMID:bio_10.1101_2024.07.18.604111 | bioRxiv |
| 2016 | Low | ARPC5L was identified as a component of PKD2 protein complexes in cytosolic and Golgi-enriched fractions, alongside the canonical Arp2/3 complex subunits, suggesting ARPC5L-containing Arp2/3 complexes interact with PKD2. | PMID:27559607 | Journal of proteome research |
| 2014 | Low | ARPC5L was found to be dephosphorylated in osteosarcoma SaOS-2 cells treated with the Src inhibitor SI-83, concomitant with impaired cell migration and adhesion, suggesting that phosphorylation of ARPC5L may contribute to Src-driven cytoskeletal dynamics and metastatic behavior. | PMID:24615350 | Molecular bioSystems |

## Citations

- PMID:24615350
- PMID:27559607
- PMID:36662867
- PMID:37162507
- PMID:38328095
- PMID:38786098
- PMID:38895381
- PMID:39167642
- PMID:39344156
- PMID:bio_10.1101_2024.07.18.604111
