---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/BAD
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q92934
self_evaluation_pairwise: win
faith_pct: 83.33333333333333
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

# Affinage mechanistic annotation for BAD (human)

## Current model (mechanistic narrative)

BAD is a BH3-only pro-apoptotic BCL-2 family member that couples survival-kinase signaling to the mitochondrial apoptotic machinery, with its activity gated by multisite serine phosphorylation [PMID:9381178, PMID:19641507, PMID:12431365]. In its unphosphorylated state, BAD localizes to mitochondria and heterodimerizes with the anti-apoptotic proteins BCL-2 and BCL-XL to promote cell death, whereas phosphorylation sequesters it away from mitochondria via 14-3-3 binding and neutralizes its death-promoting function [PMID:19641507]. Survival signaling enforces this inhibition through several kinases: Akt phosphorylates BAD downstream of IL-3/PI 3-kinase to block its pro-apoptotic activity [PMID:9381178], while PKA and RSK1 phosphorylate Ser-155 within the BH3 domain to directly disrupt BAD–BCL-XL binding, a mechanism distinct from the Ser-112/Ser-136 phosphorylation that drives 14-3-3 sequestration [PMID:10837486]. Conversely, the TSC2 tumor suppressor activates BAD by reducing Ser-136 phosphorylation through downregulation of p70S6K, increasing BAD/BCL-2 and BAD/BCL-XL heterodimerization to promote apoptosis [PMID:16702951]. The balance of BAD phosphorylation (human S75, S99, S118) sets the pro-apoptotic versus pro-survival output, and dephosphorylation by PP2C-class phosphatases opposes the survival state; elevated phospho-BAD confers a growth advantage in cancer cells [PMID:25653146]. Beyond apoptosis, BAD participates in non-apoptotic functions including the regulation of mitochondrial glucose metabolism [PMID:19641507].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098772 molecular function regulator activity
- **localization:** GO:0005739 mitochondrion, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-5357801 Programmed Cell Death, R-HSA-162582 Signal Transduction
- **partners:** BCL2, BCL2L1, AKT1, RSK1, PRKACA, TSC2, YWHAZ
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1997 | High | BAD is phosphorylated by the serine-threonine kinase Akt (PKB) downstream of IL-3/PI 3-kinase signaling, and this phosphorylation prevents BAD's pro-apoptotic function. Active Akt phosphorylated BAD in vivo and in vitro at the same residues phosphorylated in response to IL-3. | PMID:9381178 | Science |
| 2000 | High | Phosphorylation of BAD at Ser-155 within its BH3 domain (by PKA, RSK1, and survival factor signaling) blocks BAD binding to Bcl-XL, providing a second phosphorylation-dependent mechanism to inhibit BAD's death-promoting activity, distinct from Ser-112/Ser-136 phosphorylation that promotes 14-3-3 binding. RSK1 phosphorylates BAD at both Ser-112 and Ser-155 and rescues BAD-mediated cell death in a manner dependent on phosphorylation at both sites. | PMID:10837486 | The Journal of Biological Chemistry |
| 2006 | Medium | Tuberin (TSC2) activates the pro-apoptotic function of BAD by reducing phosphorylation of BAD at Ser136 (via downregulation of p70S6K activity) and upregulating BAD/BCL-2 and BAD/BCL-XL heterodimerization, thereby promoting apoptosis. BAD-knockout cells confirmed BAD is required as a mediator of tuberin's apoptotic effects. | PMID:16702951 | Oncogene |
| 2008 | Medium | BAD functions as a BH3-only pro-apoptotic protein that is regulated by post-translational phosphorylation at multiple serine residues by survival kinases; phosphorylation sequesters BAD to 14-3-3 proteins away from mitochondria, while unphosphorylated BAD heterodimerizes with BCL-2/BCL-XL at the mitochondrial membrane to promote apoptosis. BAD also participates in non-apoptotic roles in glucose metabolism, coordinating mitochondrial fuel metabolism with the apoptotic machinery. | PMID:19641507 | Oncogene |
| 2002 | Medium | BAD provides a genetic link between the cell death machinery and survival signaling pathways in vivo, as demonstrated in Drosophila and mammalian genetic studies showing BAD's role in connecting survival kinase signaling to the apoptotic machinery. | PMID:12431365 | Developmental Cell |
| 2015 | Medium | BAD phosphorylation at serine residues (human S75, S99, and S118) determines whether BAD acts pro-apoptotically or pro-survival, and pBAD protein levels are higher in cancer cells compared to immortalized normal cells; depletion of the phosphatase PP2C increases pBAD levels and confers a growth advantage, implicating the BAD phosphorylation state in cancer cell survival. | PMID:25653146 | International Journal of Molecular Medicine |
| 2017 | Low | BAD phosphorylation at three specific serine residues (human S75, S99, S118) regulates its dual role as pro-apoptotic or pro-survival protein; phosphorylated BAD also has non-apoptotic functions including regulation of glycolysis, autophagy, and cell cycle progression. | PMID:29175460 | Cancer Letters |

## Citations

- PMID:10837486
- PMID:12431365
- PMID:16702951
- PMID:19641507
- PMID:25653146
- PMID:29175460
- PMID:9381178
