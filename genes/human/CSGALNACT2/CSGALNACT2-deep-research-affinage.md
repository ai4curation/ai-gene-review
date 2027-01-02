---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CSGALNACT2
affinage_run_date: 2026-06-09T22:57:19
uniprot_accession: Q8N6G5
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

# Affinage mechanistic annotation for CSGALNACT2 (human)

## Current model (mechanistic narrative)

CSGALNACT2 encodes a Golgi type II membrane N-acetylgalactosaminyltransferase that elongates, rather than initiates, chondroitin and chondroitin sulfate chains: it transfers GalNAc with strong activity toward the glucuronic acid of chondroitin poly- and oligosaccharides via a β1-4 linkage, while showing only weak initiation activity on the tetrasaccharide linkage region and failing to alter glycosaminoglycan composition on a syndecan-4/FGF-1 chimera in cells [PMID:12446672]. Beyond its biosynthetic role, CSGALNACT2 restricts ovarian cancer cell migration, invasion, and tumor progression by upregulating DUSP1, which suppresses MAPK/ERK signaling [PMID:38082211]. Note that several entries in this corpus describe GalNAc-T2 (GALNT2), a distinct mucin-type O-glycosylation initiating enzyme that operates by a UDP-GalNAc-dependent induced-fit mechanism [PMID:29601100], glycosylates substrates including the IgA1 hinge region and the insulin receptor [PMID:30759204, PMID:35304331], and contributes to energy homeostasis [PMID:35304331, PMID:37862385]; these findings concern a different enzyme and do not characterize the chondroitin sulfate transferase encoded by CSGALNACT2.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity
- **localization:** GO:0005794 Golgi apparatus
- **pathway (Reactome):** R-HSA-1474244 Extracellular matrix organization
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2002 | High | CSGalNAcT-2 (CSGALNACT2) is a type II membrane protein with N-acetylgalactosaminyltransferase activity that preferentially elongates chondroitin and chondroitin sulfate chains (strong activity toward glucuronic acid of chondroitin poly- and oligosaccharides with β1-4 linkage), but has much weaker initiation activity toward the tetrasaccharide linkage structure (GlcA-Gal-Gal-Xyl-O-methoxyphenyl) compared to CSGalNAcT-1. Transfection of CSGalNAcT-2 into CHO cells did not alter glycosaminoglycan composition on a syndecan-4/FGF-1 chimera, confirming it does not initiate chondroitin sulfate synthesis. | PMID:12446672 | The Journal of biological chemistry |
| 2018 | High | GalNAc-T2 (encoded by GALNT2/CSGALNACT2 alias context — note: this paper concerns the O-glycosylation enzyme GalNAc-T2, a distinct enzyme from the chondroitin synthase CSGalNAcT-2). The F104S mutant of GalNAc-T2, not located at the active site, abolishes peptide substrate binding without affecting UDP-GalNAc binding, as shown by STD-NMR. Crystal structure of F104S bound to UDP-GalNAc combined with MD simulations revealed that the flexible loop is disordered in the mutant. 19F NMR demonstrated that wild-type GalNAc-T2 adopts an active conformation only in the presence of UDP-GalNAc, establishing a UDP-GalNAc-dependent induced-fit catalytic mechanism. | PMID:29601100 | Chemistry (Weinheim an der Bergstrasse, Germany) |
| 2019 | Medium | GalNAc-T2 glycosylates the IgA1 hinge region through a semi-ordered process: the catalytic domain selects four initial sites based on amino-acid sequence recognition, and both the catalytic and lectin domains contribute to subsequent site selections that depend on prior glycosylation. The lectin domain predominantly increases glycan density by expanding synthesis pathway exploration, thereby controlling clustered O-glycosylation patterns. | PMID:30759204 | Glycobiology |
| 2021 | Low | Computational flexible docking revealed that GalNAc-T2 peptide substrate specificity is governed by enzyme residues R362, K363, Q364, H365, and W331 (controlling pocket size and enzyme-peptide interactions at the −1 position) and K281 and K363 (forming gating interactions at the +1 position). Glycosylatable peptides preferentially adopt cognate sequon-like conformations at the −1 position (proline, serine, threonine, or alanine favored). | PMID:34322281 | ACS catalysis |
| 2022 | Medium | GalNAc-T2 (encoded by GALNT2) O-glycosylates the insulin receptor as a novel substrate in vivo. Galnt2-null mice exhibit decreased adiposity, altered insulin signaling, and a shift in energy substrate utilization, establishing a role for GalNAc-T2-dependent post-translational modification of the insulin receptor in energy homeostasis. | PMID:35304331 | Molecular metabolism |
| 2023 | High | Quantitative glycoproteomics in Galnt2-null mice revealed a network of glycoproteins that specifically lack GalNAc-T2-dependent O-glycans in vivo, identifying direct and indirect substrates of GalNAc-T2 across nine tissues. The loss of these GalNAc-T2-specific O-glycosites is consistent with the complex metabolic phenotypes of Galnt2-null animals. | PMID:37862385 | Proceedings of the National Academy of Sciences of the United States of America |
| 2023 | Medium | CSGALNACT2 (the chondroitin sulfate transferase) suppresses ovarian cancer cell migration and invasion in vitro and tumor progression in vivo. Mechanistically, CSGALNACT2 upregulates DUSP1, which in turn suppresses the MAPK/ERK signaling pathway, as established by RNA-seq, KEGG pathway analysis, and Western blotting. | PMID:38082211 | Cellular oncology (Dordrecht, Netherlands) |

## Citations

- PMID:12446672
- PMID:29601100
- PMID:30759204
- PMID:34322281
- PMID:35304331
- PMID:37862385
- PMID:38082211
