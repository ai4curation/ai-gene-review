---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/FEM1A
affinage_run_date: 2026-06-09T23:54:43
uniprot_accession: Q9BSK4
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

# Affinage mechanistic annotation for FEM1A (human)

## Current model (mechanistic narrative)

FEM1A is a substrate-recognition subunit of CUL2-RING E3 ubiquitin ligase complexes (CRL2FEM1A) that selectively recognizes arginine C-terminal degrons (Arg/C-degrons) to target substrate proteins for ubiquitin-proteasome degradation [PMID:33398168]. Crystal structures of FEM1 proteins bound to Arg/C-degron-bearing substrates established that FEM1A, FEM1B, and FEM1C target distinct classes of Arg/C-degron, conferring paralog-specific substrate selectivity [PMID:33398168]. A defined physiological substrate is Stem-Loop Binding Protein (SLBP): FEM1A, FEM1B, and FEM1C engage distinct degrons in the SLBP N-terminus and, together with cyclin F, drive its cell-cycle-regulated, oscillating degradation, a regulatory interaction conserved across C. elegans and D. melanogaster [PMID:28118078]. The substrate-binding activity is mediated by an N-terminal ankyrin (ANK) repeat domain that constitutes the most conserved region of the protein and identifies FEM1A as the mammalian homolog of the C. elegans sex-determination regulator FEM-1 [PMID:9828124, PMID:11733146]. FEM1A additionally localizes to mitochondria in muscle cells and associates with the prostaglandin E2 EP4 receptor [PMID:19406122], and its expression is induced during myocyte differentiation while being downregulated in rhabdomyosarcoma [PMID:16254458]; the functional significance of these contexts is not mechanistically characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0060090 molecular adaptor activity, GO:0016874 ligase activity
- **localization:** GO:0005739 mitochondrion
- **pathway (Reactome):** R-HSA-392499 Metabolism of proteins, R-HSA-1640170 Cell Cycle
- **partners:** SLBP, CUL2, FEM1B, FEM1C, EP4 (PTGER4)
- **complexes:** CRL2FEM1A (CUL2-RING E3 ubiquitin ligase)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2021 | High | FEM1A (as part of CRL2FEM1A/B/C complexes) acts as a substrate adapter that recognizes arginine C-terminal degrons (Arg/C-degrons) on substrate proteins to mediate their ubiquitin-proteasome degradation. Crystal structures of FEM1 proteins in complex with Arg/C-degron-bearing substrates revealed that FEM1A/C and FEM1B selectively target distinct classes of Arg/C-degrons. | PMID:33398168 | Nature chemical biology |
| 2017 | High | FEM1A, FEM1B, and FEM1C are substrate recognition subunits of CUL2-RING E3 ubiquitin ligase complexes that interact with and mediate the degradation of Stem-Loop Binding Protein (SLBP) during the cell cycle. FEM1A/B/C interact with a region in SLBP's N-terminus using distinct degrons, and an SLBP mutant unable to interact with all four ligases (FEM1A/B/C + cyclin F) shows elevated, non-oscillating expression. The FEM1–SLBP regulatory interaction is evolutionarily conserved across C. elegans and D. melanogaster. | PMID:28118078 | Cell cycle (Georgetown, Tex.) |
| 2009 | Medium | Fem1a protein is localized within mitochondria of C2C12 myoblasts and cardiac muscle cells, and its expression is upregulated in mouse hearts after myocardial infarction (ischemia-reperfusion injury). Fem1a also functions as a cellular partner of the EP4 receptor for prostaglandin E2. | PMID:19406122 | FEBS letters |
| 1998 | Medium | Mouse Fem1a encodes a protein containing seven sequential ANK (ankyrin) repeat motifs, functioning as a homolog of the C. elegans sex-determination signal-transducing regulator FEM-1; the ANK repeat domain is the region of highest conservation between species. | PMID:9828124 | Genomics |
| 2001 | Medium | Human FEM1A encodes a 617 amino acid protein containing six N-terminal ankyrin repeat elements, maps to chromosome 19p13.3 (5q23.1), and is the human ortholog of C. elegans fem-1 and mouse Fem1a, with 65% identity to mouse Fem1a and 34% identity to C. elegans FEM-1. | PMID:11733146 | Gene |
| 2005 | Medium | FEM1A expression is activated during myocyte differentiation of C2C12 myoblasts, predominantly in terminally differentiating cells (not in quiescent reserve/satellite-like cells), and FEM1A is consistently downregulated in human rhabdomyosarcoma (RMS) cell lines and in primary RMS from multiple mouse genetic models (Ptch1+/-, p53-/-, p53+/-;Ptch1+/-, HGF/SF-Ink4a/Arf-/-). | PMID:16254458 | Tumour biology |
| 2005 | Low | Mouse Fem1a protein is expressed in androgen-producing secondary interstitial cells of the ovary, with a marked increase in expression after puberty, suggesting a role in ovarian androgen production. | PMID:16390781 | Gynecological endocrinology |

## Citations

- PMID:11733146
- PMID:16254458
- PMID:16390781
- PMID:19406122
- PMID:28118078
- PMID:33398168
- PMID:9828124
