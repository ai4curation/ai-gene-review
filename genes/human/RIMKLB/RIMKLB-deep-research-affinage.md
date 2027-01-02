---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/RIMKLB
affinage_run_date: 2026-06-10T06:43:36
uniprot_accession: Q9ULI2
self_evaluation_pairwise: win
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

# Affinage mechanistic annotation for RIMKLB (human)

## Current model (mechanistic narrative)

RIMKLB is an ATP-dependent ligase of the bacterial RIMK-related family that catalyzes the condensation of small acidic metabolites with L-glutamate, producing both N-acetylaspartylglutamate (NAAG) — from N-acetylaspartate and glutamate — and β-citrylglutamate (BCG), as established by cell-based reconstitution and in vitro assays with purified recombinant protein and product identity confirmed by HPLC, mass spectrometry, and NMR [PMID:20643647, PMID:20657015]. Its substrate scope distinguishes it from the paralog RIMKLA: RIMKLB makes NAAG but lacks NAAG2 synthetase activity, whereas RIMKLA produces both [PMID:21454531]. RIMKLB is expressed in CNS and testis, and the BCG it generates is subsequently hydrolyzed extracellularly by glutamate carboxypeptidase 3, placing RIMKLB as the upstream synthetic enzyme in BCG metabolism [PMID:20657015, PMID:21908619]. In the testis, RIMKLB is essential for spermiogenesis: loss-of-function mouse models display male infertility, malformed sperm heads, and a histone-to-protamine exchange defect with retained transition protein 2, indicating that RIMKLB-derived BCG is required for chromatin condensation during late spermatid maturation [PMID:33633267, PMID:35419597]. In a disease context, tumor-expressed RIMKLB produces NAAG that activates an NR2B-NMDAR–dependent p38–NOTCH1 axis to promote PMN-MDSC expansion and tumor progression while suppressing anti-tumor immunity, and RIMKLB ablation enhances anti-PD-1 efficacy [PMID:39800628].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016874 ligase activity, GO:0140657 ATP-dependent activity
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-1430728 Metabolism, R-HSA-1474165 Reproduction
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2010 | High | RIMKLB (NAAGS/NAAGS-I) encodes an ATP-dependent ligase that catalyzes the condensation of N-acetylaspartate and L-glutamate to synthesize N-acetylaspartylglutamate (NAAG). Expression of RIMKLB in CHO-K1 or HEK-293T cells co-expressing the NAA transporter NaDC3 or NAA synthase Nat8l was sufficient to produce NAAG, confirmed by HPLC and ESI-MS/MS. | PMID:20643647 | The Journal of biological chemistry |
| 2010 | High | RIMKLB, a homolog of E. coli RIMK (which ligates glutamates to ribosomal protein S6), catalyzes ATP-dependent synthesis of both N-acetylaspartylglutamate (NAAG) and β-citrylglutamate. Purified recombinant RIMKLB expressed in bacteria or HEK293T cells performed both reactions; product identity was confirmed by mass spectrometry and NMR. RIMKLB is expressed in CNS and testis, distinguishing it from RIMKLA which is CNS-restricted. | PMID:20657015 | The Journal of biological chemistry |
| 2011 | Medium | RIMKLB (NAAGS-I) synthesizes NAAG but lacks detectable N-acetylaspartylglutamylglutamate (NAAG2) synthetase activity; this distinguishes it mechanistically from RIMKLA (NAAGS-II), which produces both NAAG and NAAG2. The absence of NAAG2 synthesis by NAAGS-I was demonstrated in cell-based assays. | PMID:21454531 | The Journal of biological chemistry |
| 2011 | Medium | RIMKLB is the intracellular enzyme responsible for β-citrylglutamate (BCG) synthesis in testis and CNS. The BCG synthesized by RIMKLB is subsequently hydrolyzed extracellularly by glutamate carboxypeptidase 3 (GCP3), establishing RIMKLB's position as the synthetic enzyme upstream of GCP3 in BCG metabolism. | PMID:21908619 | The Journal of biological chemistry |
| 2021 | Medium | Rimklb deficiency in mice (RimklbA29del,L30V mutant) causes complete male infertility with decreased testicular size and weight. The mTOR/ribosomal protein S6 transcriptional pathway is hyperphosphorylated in seminiferous tubules of mutant mice, implicating RIMKLB in spermatogenesis regulation. RIMKLB protein localizes to testicular Leydig cells by immunohistochemistry. | PMID:33633267 | Scientific reports |
| 2022 | High | Rimklb-deficient mice are subfertile, producing spermatozoa with abnormally shaped heads and nuclei. Sperm chromatin is less condensed with impaired histone-to-protamine exchange and retained transition protein 2 (TP2) in late spermatids. This establishes RIMKLB (citrylglutamate synthase) as essential for chromatin remodeling during spermiogenesis, likely via its product β-citrylglutamate. | PMID:35419597 | The Biochemical journal |
| 2024 | Medium | Tumor-expressed RIMKLB produces NAAG that suppresses anti-tumor immunity by activating an NR2B-containing NMDA receptor (NR2B-NMDAR)-dependent p38-NOTCH1 signaling axis. This promotes PMN-MDSC differentiation and expansion as well as tumor cell migration and invasion. RIMKLB ablation in mouse models enhanced anti-PD-1 therapy efficacy and suppressed tumor progression. | PMID:39800628 | Science bulletin |

## Citations

- PMID:20643647
- PMID:20657015
- PMID:21454531
- PMID:21908619
- PMID:33633267
- PMID:35419597
- PMID:39800628
