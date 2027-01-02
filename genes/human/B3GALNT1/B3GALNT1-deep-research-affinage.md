---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/B3GALNT1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O75752
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 8
citation_count: 8
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for B3GALNT1 (human)

## Current model (mechanistic narrative)

B3GALNT1 encodes P synthase, a β1,3-N-acetylgalactosaminyltransferase that builds the P (globoside, Gb4) blood group antigen by transferring GalNAc onto the Pk (Gb3) glycosphingolipid acceptor, and the same enzyme elongates paragloboside to generate the PX2 antigen by adding a terminal β3GalNAc [PMID:15142124, PMID:30624951]. Loss-of-function mutations at this locus — including nonsense alleles such as p.Tyr140Ter — abolish enzymatic activity and produce the globoside-deficient p/P1k/P2k phenotypes that lack both P and PX2 antigens and carry naturally occurring anti-P and anti-PX2 antibodies [PMID:15142124, PMID:29873420]. These antibodies cause hemolytic transfusion reactions and adverse pregnancy outcomes, with recurrent miscarriage attributed to cytotoxic attack on globoside-rich fetal placenta [PMID:24046919, PMID:23927681, PMID:29873420]. Enzymatic studies of the avian ortholog GalT-3 establish the underlying mechanism as a HY-CARS glycosyltransferase that recognizes both the carbohydrate and the long-chain hydrophobic domain of its glycosphingolipid acceptor, with optimal activity requiring the intact ceramide fatty-acyl moiety [PMID:8748162, PMID:2129344]. Beyond this glycosphingolipid biosynthetic role, no further mechanistic detail has been characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0008289 lipid binding
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-1430728 Metabolism
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2004 | High | Loss-of-function mutations in B3GALNT1 (encoding 3-β-N-acetylgalactosaminyltransferase, P synthase) abolish synthesis of the P (globoside, Gb4) blood group antigen; DNA sequencing of p and Pk phenotype individuals revealed four novel and two previously described mutations including nonsense mutations, establishing B3GALNT1 as the gene responsible for globoside synthesis. | PMID:15142124 | British journal of haematology |
| 2013 | High | The molecular genetic basis of globoside deficiency (rare p, P1k, and P2k phenotypes) is absence of functional P synthase resulting from mutations at the B3GALNT1 locus; naturally occurring anti-P in globoside-deficient individuals can cause hemolytic transfusion reactions and adverse pregnancy outcomes. | PMID:24046919, PMID:23927681 | Immunohematology |
| 2018 | Medium | B3GALNT1-encoded P synthase elongates paragloboside to the PX2 antigen by adding a terminal β3GalNAc moiety, establishing PX2 as a direct enzymatic product of P synthase activity; naturally occurring anti-PX2 is present in P1k and P2k individuals with nonfunctional P synthase. | PMID:30624951 | Immunohematology |
| 2018 | Medium | A novel nonsense mutation c.420T>G in B3GALNT1 introduces a premature stop codon (p.Tyr140Ter) predicted to abolish P synthase enzymatic activity, causing the Pk phenotype (absence of P and PX2 antigens) and naturally occurring anti-P and anti-PX2 antibodies; this was associated with recurrent miscarriages due to cytotoxic attack on globoside-rich fetal placenta. | PMID:29873420 | Transfusion medicine (Oxford, England) |
| 2013 | Medium | P1/P2 genotyping confirmed that null mutations in B3GALNT1 cause the GLOB-null (Pk) phenotype; four new B3GALNT1 changes were identified, increasing the number of known GLOB-null alleles by 50%; concordant genotype-phenotype results were observed in >90% of globoside-deficient samples. | PMID:23927681 | Transfusion |
| 1995 | Medium | GalT-3 (UDP-Gal:GM2 β1-3 galactosyltransferase), an avian ortholog of B3GALNT1-related enzyme, was purified ~5100-fold from embryonic chicken brain and shown to be highly specific for glycosphingolipid acceptors GM2 and GgOse3Cer (asialo-GM2); the enzyme displayed apparent Km of 33 µM for GM2 and resolved into two bands (62 kDa and 65 kDa) on reducing gels; polyclonal antibodies raised against it inhibited enzymatic activity in vitro. | PMID:8748162 | Glycoconjugate journal |
| 1990 | Medium | Purified avian GalT-3 (UDP-Gal:GM2 β1-3 galactosyltransferase) activity was stimulated by dipalmitoyl phosphatidylethanolamine (hexagonal structure) but inhibited by bilayer-forming phospholipids; the long-chain fatty acid moiety of the glycosphingolipid substrate GM2 was required for optimal activity, as lyso-GM2 and acetyl-GM2 showed ~10-fold increased Km and 4–8-fold decreased Vmax; the enzyme was classified as a HY-CARS glycosyltransferase recognizing both carbohydrate and hydrophobic substrate domains. | PMID:2129344 | Indian journal of biochemistry & biophysics |
| 2025 | Low | In vivo macrophage-specific silencing of B3galnt1 in mice with myocardial infarction significantly improved cardiac function and suppressed fibrosis, establishing a functional role for B3galnt1 in macrophage-driven fibroblast activation and cardiac remodeling post-infarction. | PMID:bio_10.1101_2025.08.18.25333841 | bioRxiv |

## Citations

- PMID:15142124
- PMID:2129344
- PMID:23927681
- PMID:24046919
- PMID:29873420
- PMID:30624951
- PMID:8748162
- PMID:bio_10.1101_2025.08.18.25333841
