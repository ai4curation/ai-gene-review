---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/FLII
affinage_run_date: 2026-06-09T23:54:43
uniprot_accession: Q13045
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

# Affinage mechanistic annotation for FLII (human)

## Current model (mechanistic narrative)

FLII (Flightless I) is a multidomain actin-remodeling protein and transcriptional coregulator that couples cytoskeletal dynamics to signaling at the actin cytoskeleton, the nucleus, and the plasma membrane [PMID:9177775, PMID:10092519]. Its bipartite architecture combines an N-terminal leucine-rich repeat (LRR) domain with a C-terminal gelsolin-like actin-binding domain [PMID:9177775]; the gelsolin-like domain binds G-actin and F-actin and severs filaments in a Ca2+-independent manner, while the LRR domain directly binds activated Ras with high affinity and suppresses activated-RAS phenotypes [PMID:10092519]. In the nucleus, FLII acts as a transcriptional coregulator that inhibits beta-catenin/LEF1-dependent transcription, disrupting the synergy between its activating partner FLAP1, p300, and beta-catenin, thereby negatively regulating Wnt/beta-catenin signaling [PMID:16990252]. At the cell periphery, FLII interacts with activated Rac1 and drives pro-migratory cytoskeletal remodeling downstream of the GEF P-Rex1 in a RhoA/ROCK-independent fashion [PMID:26887924]. FLII also modulates skin and dermal integrity through interplay with TGF-beta1–Smad signaling, where its expression level controls blistering severity, integrin and collagen VII production, and fibroblast collagen gel contraction [PMID:21984127].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0008092 cytoskeletal protein binding, GO:0140110 transcription regulator activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005634 nucleus, GO:0005856 cytoskeleton
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-74160 Gene expression (Transcription)
- **partners:** RAC1, P-REX1, FLAP1, CTNNB1, RAS
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1997 | Medium | Human FLII encodes a 1269-residue protein containing an N-terminal leucine-rich repeat (LRR) domain and a C-terminal gelsolin-like actin-binding domain, with 58% amino acid identity to Drosophila Flightless I; FLII mRNA is most highly expressed in muscle, consistent with the flight-muscle function of the Drosophila ortholog. | PMID:9177775 | Genomics |
| 1999 | High | The LRR domain of C. elegans FLI-1 (FLII ortholog) directly binds activated Ras with high affinity (Kd = 11 nM) and suppresses the heat-shock-sensitive phenotype of yeast bearing activated RAS2, while the gelsolin-like domain exhibits Ca2+-independent G-actin binding, F-actin binding, and F-actin severing activities. | PMID:10092519 | Biochemical and biophysical research communications |
| 2006 | Medium | Human Flightless I (Fli-I/FLII) functions as a transcriptional coactivator; it inhibits beta-catenin/LEF1-dependent transcription, while its binding partner FLAP1 activates it. FLAP1 interacts directly with beta-catenin, GRIP1, and p300, and Fli-I disrupts the synergy between FLAP1, p300, and beta-catenin, placing FLII as a negative regulator of Wnt/beta-catenin signaling. | PMID:16990252 | Nucleic acids research |
| 2016 | High | FLII (flightless-1 homologue) interacts with activated Rac1 and mediates pro-migratory signaling downstream of the GEF P-Rex1 (but not Tiam1), modulating cell contraction in a RhoA-ROCK-independent manner; P-Rex1 stimulates Rac1–FLII interaction to enhance cell migration. | PMID:26887924 | Nature communications |
| 2011 | Medium | Overexpression of Flii (FLII) in a murine autoimmune collagen VII (ColVII) epidermolysis bullosa model worsened skin blistering, while reduced Flii expression decreased blister severity, elevated integrin expression, improved ColVII production, and reduced α-SMA, TGF-β1, and Smad2/3 levels; Flii-deficient fibroblasts showed impaired collagen gel contraction that was restored by TGF-β1, demonstrating an interplay between FLII and TGF-β1 signaling in skin integrity. | PMID:21984127 | The Journal of pathology |

## Citations

- PMID:10092519
- PMID:16990252
- PMID:21984127
- PMID:26887924
- PMID:9177775
