---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/B3GAT2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9NPZ5
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 13
citation_count: 14
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for B3GAT2 (human)

## Current model (mechanistic narrative)

B3GAT2 (GlcAT-S) is a Golgi-localized glucuronyltransferase that transfers glucuronic acid from UDP-GlcA onto terminal galactose-containing structures to synthesize the non-sulfated HNK-1 trisaccharide on glycoprotein and glycolipid acceptors [PMID:15470230, PMID:15039073]. It recognizes both terminal Galbeta1-4GlcNAc (type II) and Galbeta1-3GlcNAc (type I) acceptors and is most active toward triantennary N-linked oligosaccharides, with phosphatidylinositol specifically required for glycolipid (paragloboside) activity [PMID:15470230, PMID:15039073]. Crystallography combined with mutagenesis established that, while its UDP-binding residues are conserved with the paralog GlcAT-P, distinct acceptor specificity is dictated by a tryptophan (in place of GlcAT-P's Phe245) and an alanine (in place of Val320) [PMID:16897771]; this divergence also renders GlcAT-S insensitive to bisecting GlcNAc, which inhibits GlcAT-P, providing a basis for tissue-specific HNK-1 regulation [PMID:34500611]. In the Golgi, GlcAT-S physically associates with HNK-1 sulfotransferase through their luminal catalytic domains, enhancing sulfotransferase activity ~2-fold and coupling sequential HNK-1 biosynthesis [PMID:16543228]. In kidney, GlcAT-S is the enzyme responsible for the non-sulfated HNK-1 epitope on laminin-1, where the added glucuronic acid inhibits laminin-1/alpha-dystroglycan interaction [PMID:18263654], and on MEP1A, where this glycosylation supports MEP1A enzymatic activity [PMID:41626712]; donor UDP-GlcA availability governs sex-specific renal nsHNK-1 levels [PMID:41231890]. Functionally, GlcAT-S contributes alongside GlcAT-P to neuronal HNK-1 expression required for tenascin-C-dependent neurite outgrowth [PMID:30629639], but cannot substitute for GlcAT-P in maintaining HNK-1 in perineuronal nets or widespread brain HNK-1 [PMID:26659409, PMID:17935701].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005794 Golgi apparatus
- **pathway (Reactome):** R-HSA-392499 Metabolism of proteins
- **partners:** HNK-1ST
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2004 | High | GlcAT-S (B3GAT2) transfers glucuronic acid (GlcA) to both glycoprotein acceptors (asialoorosomucoid/ASOR) and glycolipid acceptors (paragloboside). Unlike GlcAT-P, GlcAT-S recognizes both terminal Galbeta1-4GlcNAc (type II) and Galbeta1-3GlcNAc (type I) structures and shows highest activity toward triantennary N-linked oligosaccharides. Phosphatidylinositol is specifically required for activity toward paragloboside. | PMID:15470230, PMID:15039073 | Glycobiology |
| 2006 | High | Crystal structure of GlcAT-S (B3GAT2) revealed that residues interacting with the UDP (donor substrate) are highly conserved with GlcAT-P, but acceptor substrate recognition differs: Phe245 in GlcAT-P is a tryptophan in GlcAT-S, and Val320 (on the C-terminal long loop critical for GlcAT-P dimer acceptor recognition) is an alanine in GlcAT-S. Site-directed mutagenesis confirmed these residues establish distinct acceptor substrate specificity. | PMID:16897771 | Proteins |
| 2006 | High | GlcAT-S (B3GAT2) physically associates with HNK-1 sulfotransferase (HNK-1ST) via their mutual catalytic (luminal) domains, forming an enzyme complex in the Golgi apparatus. This complex increases HNK-1ST activity approximately 2-fold in vitro, facilitating efficient sequential biosynthesis of HNK-1 carbohydrate. | PMID:16543228 | The Journal of biological chemistry |
| 2002 | Medium | The human GlcAT-S gene (B3GAT2) maps to chromosome 6q13, spans approximately 85 kb, consists of four exons, and encodes a 324-amino-acid protein with 89% homology to rat GlcAT-S involved in HNK-1 carbohydrate epitope biosynthesis. | PMID:12522689 | Journal of human genetics |
| 2002 | Medium | Mouse GlcAT-S (B3gat2) encodes a 324-amino-acid type II membrane topology protein, is expressed specifically in the nervous system (Northern blot), consists of four exons spanning >25 kb, and maps as a single-copy gene to the A4-B region of mouse chromosome 1. | PMID:12383500 | Gene |
| 2015 | High | In GlcAT-P and GlcAT-S (B3gat2) double-knockout mice, HNK-1 expression in perineuronal nets (PNNs) was not further reduced compared to single GlcAT-P knockout mice, indicating that GlcAT-S does not account for GlcAT-P-independent HNK-1 expression in PNNs. A novel HNK-1 structure on aggrecan in PNNs was identified as a sulfated GAG linkage region (HSO3-GlcA-Gal-Gal-Xyl-R), biosynthesized independently of both GlcAT-P and GlcAT-S. | PMID:26659409 | PloS one |
| 2021 | High | Bisecting GlcNAc inhibits GlcAT-P activity but NOT GlcAT-S (B3GAT2) activity. In vitro activity assays and molecular dynamics simulation showed that GlcAT-P binds poorly to bisected N-glycan substrates, whereas GlcAT-S binds similarly to bisected and non-bisected N-glycans. Accordingly, mice lacking bisecting GlcNAc showed no change in kidney (GlcAT-S-dependent) non-sulfated HNK-1 expression. | PMID:34500611 | Molecules |
| 2008 | Medium | GlcAT-S (B3gat2), but not GlcAT-P, is responsible for the non-sulfated HNK-1 epitope on laminin-1 in mouse kidney. Laminin-1 carrying the nonsulfated HNK-1 epitope is enriched in the nuclear fraction and masked in the basement membrane; the glucuronic acid in this epitope inhibits laminin-1/alpha-dystroglycan interaction in an overlay assay. | PMID:18263654 | Glycobiology |
| 2025 | Medium | Intracellular UDP-GlcA availability (the donor substrate for GlcAT-S/B3GAT2) is a key determinant of nonsulfated HNK-1 (nsHNK-1) glycan biosynthesis in kidney. Female mice show lower renal UDP-GlcA levels but higher nsHNK-1 expression than males due to enhanced GlcAT-S-mediated UDP-GlcA consumption. In GlcAT-S knockout mice, the sex difference in UDP-GlcA was abolished. High-glucose conditions in HK-2 cells elevated UDP-GlcA and increased nsHNK-1 expression; pharmacological depletion of UDP-GlcA suppressed this effect. | PMID:41231890 | PloS one |
| 2026 | Medium | GlcAT-S (B3GAT2) synthesizes nsHNK-1 glycan on MEP1A (meprin A subunit alpha) at four N-glycosylation sites (highest occupancy at Asn221). In GlcAT-S knockout mice, urinary MEP1A lacks nsHNK-1 glycan and exhibits reduced enzymatic activity, indicating nsHNK-1 glycosylation functionally contributes to MEP1A activity. | PMID:41626712 | Journal of biochemistry |
| 2007 | Medium | GlcAT-S (B3gat2) transcript is expressed in the adult mouse brain with region-specific patterns (moderate expression in limbic-related regions, sensory system, and cerebellum). In GlcAT-P-deficient mice, HNK-1 carbohydrate expression is restricted; GlcAT-S expression persists but is insufficient to maintain widespread HNK-1 expression in the absence of GlcAT-P. | PMID:17935701 | Brain research |
| 2019 | Medium | Neurite outgrowth-promoting activity of HNK-1 epitope on tenascin-C (TNC) requires neuronal HNK-1 expression by GlcAT-P and GlcAT-S (B3GAT2); neurons lacking both glucuronyltransferases show defective HNK-1 expression on contactin-1 (CNTN) and impaired response to TNC's HNK-1-dependent neurite-promoting signal. | PMID:30629639 | PloS one |
| 2025 | Medium | In Drosophila, enterocyte-specific knockdown of GlcAT-S (the Drosophila ortholog relevant to B3GAT2 function) significantly reduced gut length, increased intestinal stem cell proliferation, reduced expression of mucus-production genes (Muc68D, Mur29B), and increased inflammatory cytokine expression (egr, upd3), demonstrating a role in intestinal epithelial protection and anti-inflammatory function. | PMID:40427702 | Biology |

## Citations

- PMID:12383500
- PMID:12522689
- PMID:15039073
- PMID:15470230
- PMID:16543228
- PMID:16897771
- PMID:17935701
- PMID:18263654
- PMID:26659409
- PMID:30629639
- PMID:34500611
- PMID:40427702
- PMID:41231890
- PMID:41626712
