---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATG10
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9H0Y0
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 14
citation_count: 14
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATG10 (human)

## Current model (mechanistic narrative)

ATG10 is an E2-like conjugating enzyme that drives the Atg12–Atg5 conjugation step of the autophagy ubiquitin-like cascade, thereby promoting phagophore elongation and autophagosome formation [PMID:23142976, PMID:22682742, PMID:30939964]. It is recruited by the homodimeric E1 enzyme Atg7 through a noncanonical, multisite mechanism in which Atg7's unique N-terminal domain engages the Atg10 'backside' while Atg10's frontside active site is presented to the catalytic cysteine of the opposite Atg7 protomer, juxtaposing the E1 and E2 cysteines for UBL transfer [PMID:23142976, PMID:23388412]. Atg10 carries an E2-core fold whose two characteristic β-strands directly recognize the C-terminal ubiquitin-like domain of Atg5, with Tyr56 and Asn114 orienting the Atg5 Lys145 side chain so that Atg12–Atg5 conjugation proceeds without a dedicated E3 enzyme [PMID:22682742]. In human cells ATG10 functions at the elongation phase of autophagosome biogenesis, where its loss yields immature phagophores and impaired flux that rescue restores [PMID:30939964]. ATG10 expression is tightly controlled: it is transcriptionally upregulated by HSF1, which attenuates inflammatory cytokine release in macrophages [PMID:36598250], and is repressed post-transcriptionally by the RNA-binding protein PTBP1 and by multiple miRNAs (MIR4458, MIR4667-5p, MIR4668-5p, miR-27b-3p), linking ATG10 levels to EMT-associated metastasis, drug resistance, and antibacterial autophagy [PMID:26151773, PMID:27836735, PMID:32104496]. Two human isoforms exert opposing effects on autophagy flux, the canonical long ATG10 detaining peripheral autophagosomes while the short ATG10S, conjugated by IL28A, drives lysosomal docking and degradation [PMID:28900156, PMID:29670865].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016740 transferase activity
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-9612973 Autophagy
- **partners:** ATG7, ATG5, ATG12, IL28A
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2012 | High | Crystal structures of yeast (Atg7-Atg3)₂ and (Atg7-Atg10)₂ complexes revealed noncanonical, multisite E1-E2 recognition in autophagy: Atg7's unique N-terminal domain recruits distinctive elements from the Atg10 'backside', and Atg10's 'frontside' active site is presented to the catalytic cysteine in the C-terminal domain of the opposite Atg7 protomer in the homodimer, enabling UBL transfer. | PMID:23142976 | Nature structural & molecular biology |
| 2012 | High | Solution and crystal structures of Kluyveromyces marxianus Atg10 revealed an E2-core fold with two characteristic β-strands that directly recognize the C-terminal ubiquitin-like domain of Atg5; Tyr56 and Asn114 of Atg10 orient the Atg5 Lys145 side chain for conjugation with Atg12, enabling Atg12-Atg5 conjugate formation without a specific E3 enzyme. | PMID:22682742 | Structure |
| 2012 | Medium | Crystal structure of Saccharomyces cerevisiae Atg10 at 2.7 Å resolution showed a conserved E2 core fold compared to Atg3 and other E2 enzymes, with an insertion ('FR-region') absent in the structure that may be important for interaction with E1 enzyme Atg7. | PMID:22993095 | Acta crystallographica. Section D, Biological crystallography |
| 2013 | High | Structural and mechanistic analysis confirmed that Atg7 recruits Atg10 through surfaces remote from their active sites (noncanonical mode), juxtaposing E1 and E2 catalytic cysteines for UBL (Atg12) transfer; common principles underlie both canonical and noncanonical UBL cascades. | PMID:23388412 | Autophagy |
| 2012 | Medium | In Schizosaccharomyces pombe, the Atg10 homolog (SpAtg10) is not required for autophagy but is essential for normal cell cycle progression and stress responses, independently of Atg12 conjugation, indicating Atg10-family enzymes can have functions beyond UBL conjugation. | PMID:23255127 | Cell cycle |
| 2017 | Medium | Two isoforms of human ATG10 have opposing effects on autophagy flux: the canonical long isoform (ATG10) promotes autophagosome formation and detains autophagosomes at the cell periphery, impairing autophagy flux; the short isoform (ATG10S) drives autophagosomes to the perinuclear region for lysosomal degradation, promoting autophagy flux. ATG10S also activates innate immunity genes. IL28A protein directly conjugates ATG10S and assists autophagosome docking to lysosomes. | PMID:28900156 | Scientific reports |
| 2018 | Medium | In a zebrafish HCV subreplicon model, canonical ATG10 facilitated HCV amplification by promoting autophagosome formation, while ATG10S suppressed HCV replication by promoting autophagy flux leading to lysosomal degradation, confirming opposing isoform roles in vivo. | PMID:29670865 | Frontiers in cellular and infection microbiology |
| 2015 | Medium | Burkholderia pseudomallei infection upregulates three miRNAs (MIR4458, MIR4667-5p, MIR4668-5p) that directly target the 3'-UTR of ATG10, reducing ATG10 levels and inhibiting autophagy-mediated bacterial elimination; forced ATG10 expression enhanced autophagy and accelerated intracellular bacterial clearance. | PMID:26151773 | Autophagy |
| 2016 | Medium | PTBP1 directly interacts with ATG10 mRNA and reduces ATG10 expression at the post-transcriptional level; knockdown of ATG10 promoted colorectal cancer cell migration/invasion and modulated EMT markers (upregulating N-cadherin, ZEB1, CD44; downregulating E-cadherin), placing ATG10 as a negative regulator of EMT-associated metastasis. | PMID:27836735 | Cancer letters |
| 2019 | Medium | In TBK1-mutant hiPSC-derived motoneurons, ATG10 levels are reduced and phagophore elongation is impaired (accumulation of immature phagophores by TEM); rescue of ATG10 levels abolished 4HPR toxicity and SQSTM1 accumulation, placing ATG10 at the elongation phase of autophagosome formation. | PMID:30939964 | Autophagy |
| 2020 | Medium | c-Myc binds the miR-27b promoter (shown by ChIP) to suppress miR-27b-3p expression; miR-27b-3p inhibits ATG10 expression post-transcriptionally (luciferase reporter assay), thereby reducing autophagy; this c-Myc/miR-27b-3p/ATG10 axis promotes oxaliplatin resistance in colorectal cancer. | PMID:32104496 | Theranostics |
| 2023 | Medium | HSF1 directly binds the noncoding promoter region of the Atg10 gene (shown by ChIP and EMSA), transcriptionally upregulating ATG10; HSF1-driven ATG10 expression enhances autophagy (LC3-II/LC3-I ratio) and attenuates LPS-induced inflammatory cytokine release in macrophages; siRNA-ATG10 reversed the anti-inflammatory effect of HSF1 overexpression. | PMID:36598250 | Microbiology spectrum |
| 2019 | Low | CgATG10 (oyster ortholog) knockdown by dsRNA inhibited LC3-I to LC3-II conversion downstream of Beclin1 activation, demonstrating ATG10 is required for autophagosome formation (elongation step) in the innate antiviral response; CgATG10 knockdown also increased IRF-1 expression. | PMID:31128297 | Fish & shellfish immunology |
| 2022 | Low | SNHG1 lncRNA directly interacts with Bhlhe40 mRNA 3'-UTR to stabilize it and also scaffolds PIAS3-Bhlhe40 SUMOylation to promote nuclear translocation of Bhlhe40; nuclear Bhlhe40 suppresses ATG10 expression, which is involved in autophagosome formation; this cascade protects vascular smooth muscle cells from HG-induced calcification/senescence. | PMID:36194366 | Journal of physiology and biochemistry |

## Citations

- PMID:22682742
- PMID:22993095
- PMID:23142976
- PMID:23255127
- PMID:23388412
- PMID:26151773
- PMID:27836735
- PMID:28900156
- PMID:29670865
- PMID:30939964
- PMID:31128297
- PMID:32104496
- PMID:36194366
- PMID:36598250
