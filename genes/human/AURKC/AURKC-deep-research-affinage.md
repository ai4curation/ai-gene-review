---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/AURKC
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9UQB9
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 10
citation_count: 10
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for AURKC (human)

## Current model (mechanistic narrative)

AURKC is a testis-predominant serine/threonine protein kinase of the Aurora family that acts as the principal catalytic subunit of the chromosomal passenger complex (CPC) during meiosis, where it is required for accurate chromosome segregation and completion of meiosis I [PMID:9799611, PMID:30415701]. In oocyte meiosis AURKC is the dominant CPC kinase: in its absence AURKA aberrantly loads onto chromosomes in a CPC-dependent manner, and AURKB negatively regulates AURKC to safeguard against aneuploidy, an inter-kinase balance that sets spindle length and segregation fidelity [PMID:30415701]. AURKC also performs a SAC-relevant function at the interchromatid axis that is not substituted by AURKB, marking a functional divergence between the two kinases within the CPC [PMID:28659416]. Loss of AURKC function causes male infertility (macrozoospermia): truncating, splice, and missense mutations disrupt CPC localization and meiotic progression, producing large-headed, multiflagellar, polyploid spermatozoa, with allele-specific severity ranging from null to hypomorphic [PMID:17435757, PMID:27106102, PMID:21733974]. AURKC is normally silenced outside the testis by promoter CpG methylation and PLZF-mediated transcriptional repression, with methylation the dominant control [PMID:21710690, PMID:25990457]. When aberrantly expressed in somatic and cancer cells, AURKC localizes to centromeres, lowers AURKB levels, and drives kinase-activity-dependent proliferation, transformation, and migration [PMID:21710690]; in breast cancer it binds and phosphorylates IκBα at Ser32 to activate NF-κB signaling [PMID:29050234].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016740 transferase activity
- **localization:** GO:0005694 chromosome, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-1474165 Reproduction, R-HSA-1640170 Cell Cycle, R-HSA-162582 Signal Transduction
- **partners:** AURKB, AURKA, NFKBIA, PLZF, ERP57
- **complexes:** chromosomal passenger complex (CPC)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2007 | High | Homozygous single-nucleotide deletion (c.144delC) in AURKC results in premature translation termination, producing a truncated protein lacking the kinase domain, and causes male infertility by producing large-headed, multiflagellar, polyploid (tetraploid) spermatozoa due to failed meiosis. | PMID:17435757 | Nature genetics |
| 1998 | Medium | AURKC (STK13) encodes a serine/threonine protein kinase related to Drosophila Aurora and budding yeast Ipl1, mapping to human chromosome 19q13.3-ter; its cDNA was isolated from testis mRNA indicating testis-predominant expression. | PMID:9799611 | Genomics |
| 2018 | High | In mouse oocyte meiosis, AURKC is the predominant catalytic subunit of the chromosomal passenger complex (CPC); in the absence of AURKC, AURKA aberrantly localizes to chromosomes in a CPC-dependent manner, and AURKB negatively regulates AURKC activity to prevent aneuploidy. This inter-kinase regulation controls spindle length and chromosome segregation fidelity during meiosis I. | PMID:30415701 | Current biology : CB |
| 2016 | High | Three macrozoospermia-associated AURKC mutations have distinct functional consequences: p.L49Wfs22 (c.144delC) is a loss-of-function allele that disrupts CPC localization; p.C229Y is a hypomorphic allele that cannot fully support meiotic cell-cycle progression; p.Y248* fails to localize and function within the CPC but retains cytoplasmic catalytic activity. All three cause metaphase chromosome misalignment and polyploidy via failure of AURKC-CPC function. | PMID:27106102 | Human molecular genetics |
| 2017 | High | Haspin inhibition in late prometaphase I causes loss of interchromatid axis-localized AURKC, acceleration of meiosis I, and bypass of the spindle assembly checkpoint (SAC). In contrast, oocytes from Aurkc-/- mice (where AURKB is the sole CPC kinase) show no change in MI timing or MAD2 localization upon haspin inhibition, demonstrating that interchromatid axis-localized AURKB is not required for SAC activation and revealing a functional difference between AURKB and AURKC within the CPC. | PMID:28659416 | Molecular biology of the cell |
| 2011 | Medium | Aberrantly expressed AURKC localizes to centromeric regions of mitotic chromosomes, decreases AURKB protein levels, and its kinase activity is required for increased cell proliferation, transformation, and migration. AURKC expression is transcriptionally repressed by PLZF, which is recruited to the AURKC promoter. | PMID:21710690 | The Journal of pathology |
| 2011 | Medium | A splice-site mutation (c.436-2A>G) in AURKC causes skipping of exon 5, producing a truncated transcript, and combined with heterozygous c.144delC causes compound heterozygous AURKC loss of function leading to macrozoospermia. | PMID:21733974 | Molecular human reproduction |
| 2017 | Medium | AURKC physically interacts with IκBα and phosphorylates IκBα at Ser32, thereby activating NF-κB signaling in breast cancer cells; a small-molecule inhibitor (AKCI) that blocks the AURKC-IκBα protein-protein interaction induces G2/M arrest and inhibits migration, invasion, and tumor growth. | PMID:29050234 | Oncotarget |
| 2015 | Medium | Promoter CpG island hypomethylation is a key positive regulator of AURKC expression; demethylation with 5-aza-dC (but not the HDAC inhibitor TSA) elevates AURKC expression in cancer cell lines, and testis shows marked promoter hypomethylation consistent with high expression. PLZF-mediated repression only partially offsets AURKC expression even after demethylation, indicating that CpG methylation is the dominant regulatory mechanism. | PMID:25990457 | Tumour biology : the journal of the International Society for Oncodevelopmental Biology and Medicine |
| 2025 | Low | AURKC interacts with and upregulates ERp57 protein in clear cell renal cell carcinoma; AURKC knockdown reduces CyclinD1, PCNA, and ERp57 levels and inhibits proliferation in vitro and tumor growth in vivo, while AURKC overexpression increases ERp57 and proliferation. | PMID:39895780 | Journal of Cancer |

## Citations

- PMID:17435757
- PMID:21710690
- PMID:21733974
- PMID:25990457
- PMID:27106102
- PMID:28659416
- PMID:29050234
- PMID:30415701
- PMID:39895780
- PMID:9799611
