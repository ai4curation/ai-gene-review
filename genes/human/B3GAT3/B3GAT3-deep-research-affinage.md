---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/B3GAT3
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O94766
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 6
citation_count: 6
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for B3GAT3 (human)

## Current model (mechanistic narrative)

B3GAT3 (GlcAT-I) is a beta-1,3-glucuronosyltransferase that completes the tetrasaccharide linker region of proteoglycans by transferring glucuronic acid from UDP-GlcA onto the Galbeta1,3Gal acceptor, a committed step in glycosaminoglycan chain biosynthesis [PMID:15522873, PMID:25893793]. Donor (UDP-GlcA) recognition depends on a defined set of catalytic-domain residues—Y84 and D113 anchor the uridine moiety and R156/R161 are essential for catalysis—while acceptor recognition is governed by a separate network in which Glu227, Arg247, Asp252, and Glu281 coordinate Gal2 binding and Trp243 provides stacking interactions for Gal1, accounting for GlcAT-I's narrow substrate selectivity [PMID:16815917, PMID:17567734]. Enzyme specificity is further tuned by the sulfation state of the linkage-region galactose residues: C-6 sulfation of Gal1 enhances catalytic efficiency whereas C-4 sulfation of Gal1 or sulfation of Gal2 abolishes activity [PMID:15522873]. Loss-of-function missense and null variants reduce glucuronyltransferase activity and protein levels in patient cells, causing partial deficiency of both chondroitin sulfate and heparan sulfate chains and an inherited connective tissue disorder (linkeropathy) [PMID:25893793, PMID:27871226]. B3GAT3 enzymatic activity is pharmacologically targetable, as a small-molecule inhibitor binds the enzyme and suppresses hepatocellular carcinoma cell proliferation and tumor growth [PMID:38919032].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-1474244 Extracellular matrix organization, R-HSA-1643685 Disease
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2004 | High | Sulfation on C-6 position of Gal1 of the Galbeta1-3Gal acceptor substrate markedly enhances GlcAT-I (B3GAT3) catalytic efficiency, while sulfation on C-4 of Gal1 or C-4/C-6 of Gal2 abolishes activity, demonstrating that oligosaccharide modifications of the linkage region control GlcAT-I specificity. Trp243 and Lys317 residues were identified as important for the Gal1 binding site. | PMID:15522873 | The Journal of biological chemistry |
| 2006 | High | Phylogenetic and mutational analysis identified key residues for UDP-glucuronic acid (UDP-GlcA) binding and catalytic activity of GlcAT-I (B3GAT3): Y84 and D113 govern uridine binding via stacking and hydrogen bond interactions; R156 is critical for enzyme activity but not UDP binding; R161 is essential for activity; R310 is less important for both activity and UDP interactions. | PMID:16815917 | Protein science : a publication of the Protein Society |
| 2007 | High | Structure-function analysis of acceptor substrate specificity of GlcAT-I (B3GAT3) revealed that Glu227, Arg247, Asp252, and Glu281 form a hydrogen bond network critical for Gal2 binding, and Trp243 provides stacking interactions essential for Gal1 (Galbeta1,3Gal) recognition, distinguishing GlcAT-I selectivity from the broader substrate profile of GlcAT-P. | PMID:17567734 | Glycobiology |
| 2015 | Medium | The B3GAT3 missense mutation p.(Pro140Leu), located within the donor substrate-binding subdomain of the catalytic domain, markedly reduces GlcAT-I enzymatic activity in patient lymphoblastoid cells and prevents efficient transfer of GlcA to the linker region trisaccharide, resulting in partial deficiency of both chondroitin sulfate and heparan sulfate chains. | PMID:25893793 | Human genetics |
| 2016 | Medium | Compound heterozygous B3GAT3 variants (c.1A>G p.Met1? and c.671T>A p.L224Q) cause reduced B3GAT3 protein levels and decreased glucuronyltransferase activity in patient samples; in vitro functional assessment confirmed the c.1A>G variant is functionally null and the p.L224Q missense variant retains only ~3% of control glucuronyltransferase activity. | PMID:27871226 | BMC medical genetics |
| 2024 | Medium | Small-molecule inhibitor TMLB-C16 binds B3GAT3 (KD = 3.962 μM), suppresses HCC cell proliferation and migration, and inhibits tumor growth in xenograft models, establishing B3GAT3 enzymatic activity as a druggable target in hepatocellular carcinoma. | PMID:38919032 | Journal of medicinal chemistry |

## Citations

- PMID:15522873
- PMID:16815917
- PMID:17567734
- PMID:25893793
- PMID:27871226
- PMID:38919032
