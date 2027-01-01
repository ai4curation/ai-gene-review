---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATF7IP2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q5U623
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

# Affinage mechanistic annotation for ATF7IP2 (human)

## Current model (mechanistic narrative)

ATF7IP2 (MCAF2) is a SETDB1-binding cofactor that targets H3K9me3 deposition to heterochromatin and repetitive loci, with a specialized role in male meiotic chromatin organization [PMID:37542719, PMID:38383062]. It assembles with the histone methyltransferase SETDB1 through coiled-coil interactions, forming a hetero-trimeric complex (one SETDB1 to two ATF7IP2) that engages the SETDB1 nuclear export signals and directly competes with the export receptor CRM1, with mixed SETDB1–ATF7IP–ATF7IP2 heterotrimers providing compositional control over SETDB1 localization and activity [PMID:40339988]. During male meiosis, the DNA damage response pathway recruits ATF7IP2 to X-pericentric heterochromatin, where it facilitates SETDB1-catalyzed H3K9me3; ATF7IP2 also spreads across the sex chromosomes and accumulates on thousands of autosomal promoters and retrotransposon loci [PMID:38383062]. Through this activity it enforces meiotic sex chromosome inactivation, suppresses retrotransposons, restrains autosomal gene expression, and constrains chromosome axis length and crossover formation, such that its loss causes meiotic prophase I arrest and male infertility [PMID:37542719, PMID:38383062]. In somatic cells it engages MBD1 and Sp1 and is functionally redundant with MCAF1 in MBD1-mediated transcriptional repression [PMID:15691849].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0140110 transcription regulator activity, GO:0060090 molecular adaptor activity
- **localization:** GO:0005634 nucleus, GO:0000228 nuclear chromosome
- **pathway (Reactome):** R-HSA-4839726 Chromatin organization, R-HSA-1474165 Reproduction, R-HSA-74160 Gene expression (Transcription)
- **partners:** SETDB1, MBD1, SP1, ATF7IP, CRM1
- **complexes:** SETDB1-ATF7IP2 heterotrimer

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2005 | Medium | MCAF2 (ATF7IP2) interacts with MBD1, SETDB1, and Sp1 via two evolutionarily conserved distinct domains, as demonstrated by immunoprecipitation and in vitro binding analyses. Exogenous expression of MCAF2 partly compensates for transcriptional repression activity in MCAF1 knockdown HeLa cells, indicating functional redundancy with MCAF1 in MBD1-mediated transcriptional repression and heterochromatin formation. | PMID:15691849 | The Journal of biological chemistry |
| 2023 | High | ATF7IP2 is a meiosis-specific partner of SETDB1. In ATF7IP2 knockout male mice, autosomes show increased axis length and more crossovers, while XY chromosomes frequently lose the obligatory crossover. Spermatogenesis is blocked and male mice are infertile, establishing ATF7IP2 as a regulator of chromosome axis length, crossover formation, and meiotic sex chromosome inactivation (MSCI) progression. | PMID:37542719 | Cell reports |
| 2024 | High | ATF7IP2 accumulates on autosomal and X-pericentric heterochromatin, spreads across sex chromosomes, and accumulates on thousands of autosomal promoters and retrotransposon loci during male meiosis. The DNA damage response (DDR) pathway recruits ATF7IP2 to X-pericentric heterochromatin, where it facilitates recruitment of SETDB1 to catalyze H3K9me3. Loss of ATF7IP2 causes meiotic prophase I arrest, failure of MSCI maintenance, de-repression of retrotransposons, and global upregulation of autosomal genes. | PMID:38383062 | Genes & development |
| 2023 | Medium | ATF7IP2 directs SETDB1-mediated H3K9me3 deposition as a downstream effector of the DDR pathway in meiosis, coordinating heterochromatin organization and gene regulation in spermatogenic cells (preprint version of the peer-reviewed Genes & Development study). | PMID:37873266 | bioRxiv |
| 2025 | High | SETDB1 forms a hetero-trimeric complex with ATF7IP2 (one SETDB1 : two ATF7IP2) via coiled-coil interactions that include the SETDB1 nuclear export signals (NES). ATF7IP2 directly competes with the nuclear export receptor CRM1 for binding to the SETDB1 NES motifs. Additionally, SETDB1 can form mixed heterotrimers comprising one copy each of SETDB1, ATF7IP, and ATF7IP2, suggesting that different heterotrimer compositions may fine-tune SETDB1 localization and H3K9 methylation activity. | PMID:40339988 | The Journal of biological chemistry |

## Citations

- PMID:15691849
- PMID:37542719
- PMID:37873266
- PMID:38383062
- PMID:40339988
