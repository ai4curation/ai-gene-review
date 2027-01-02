---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CTSG
affinage_run_date: 2026-06-09T22:57:19
uniprot_accession: P08311
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 3
citation_count: 3
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for CTSG (human)

## Current model (mechanistic narrative)

Cathepsin G (CTSG) is a myeloid serine protease whose proteolytic activity has been linked to chromatin remodeling during monocyte differentiation and to tumor-suppressive signaling [PMID:34017121, PMID:37151875]. Together with neutrophil elastase (ELANE) and proteinase 3 (PRTN3), CTSG cleaves the histone H3 amino terminus (H3ΔN) in primary human monocytes; this mark is abundant in monocytes and lost upon macrophage differentiation, and simultaneous depletion of the three proteases abolishes H3ΔN and increases chromatin accessibility, implicating CTSG-mediated H3 cleavage as an epigenetic priming mechanism in the monocyte-to-macrophage transition [PMID:34017121]. CTSG expression is not confined to mature myeloid cells: its regulatory elements are active in hematopoietic stem/progenitor cells, and endogenous Ctsg is functionally expressed across early myeloid progenitors [PMID:23056333]. In colorectal cancer, CTSG acts as a tumor suppressor, restraining proliferation and tumor growth by suppressing the Akt/mTOR/Bcl2 anti-apoptotic axis, with Akt inhibition epistatically abolishing the pro-survival effects of CTSG loss [PMID:37151875].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-4839726 Chromatin organization
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2021 | High | Cathepsin G (CTSG), along with neutrophil elastase (ELANE) and proteinase 3 (PRTN3), catalyzes proteolytic cleavage of the histone H3 amino terminus (H3ΔN) in human peripheral blood monocytes. This histone mark is abundant in monocytes and becomes largely undetectable upon differentiation into macrophages, correlating with NSP repression. Simultaneous depletion of all three NSPs in monocytic cells caused H3ΔN loss and increased chromatin accessibility, implicating CTSG-mediated H3 cleavage as an epigenetic mechanism that primes chromatin during monocyte-to-macrophage differentiation. | PMID:34017121 | Nature immunology |
| 2023 | Medium | CTSG overexpression suppressed colorectal cancer (CRC) cell proliferation and tumor growth in vitro and in vivo, acting via suppression of Akt/mTOR signaling and elevation of apoptotic markers including Bcl2 downregulation. Pharmacological inhibition of Akt (MK2206) abolished the pro-survival effects of CTSG silencing, placing CTSG upstream of the Akt/mTOR/Bcl2 anti-apoptotic axis. | PMID:37151875 | International journal of biological sciences |
| 2012 | Medium | CTSG regulatory elements drive expression of PML-RARA not only in promyelocytes but also in hematopoietic stem/progenitor cells (KLS: Kit+Lin−Sca+) in Ctsg-PML-RARA transgenic mice. Endogenous Ctsg is expressed in KLS cells, and PML-RARA targeted to the Ctsg locus exerts biological effects on multi-lineage competitive repopulation and alters the transcriptional signature of early myeloid progenitors (CMPs and GMPs), demonstrating that CTSG is expressed and functionally active in multipotent progenitors, not solely in promyelocytes. | PMID:23056333 | PloS one |

## Citations

- PMID:23056333
- PMID:34017121
- PMID:37151875
