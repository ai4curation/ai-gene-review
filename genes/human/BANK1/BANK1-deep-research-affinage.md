---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/BANK1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q8NDB2
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 11
citation_count: 11
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for BANK1 (human)

## Current model (mechanistic narrative)

BANK1 is a B cell-restricted scaffold/adaptor protein that acts as a negative regulatory hub across multiple immune receptor pathways, restraining B cell activation and autoantibody production [PMID:16546095, PMID:27228057]. Downstream of CD40, BANK1 limits Akt activation: BANK-deficient mice display enhanced germinal center formation and IgM production, phenotypes dependent on CD40 and reversible by dominant-negative Akt, placing BANK1 upstream of Akt [PMID:16546095]; consistent with this, SLE-risk BANK1 variants blunt BCR- and CD40-dependent AKT activation and elevate FOXO1 signaling [PMID:27816669]. In BCR signaling, BANK1 physically associates with the Src-family kinase BLK in a stimulation-enhanced manner [PMID:21978998] and recruits PLCγ2 through specific tyrosine and proline residues, an interaction promoted by BLK kinase activity [PMID:23555801]. In innate signaling, BANK1 engages TRAF6 and MyD88 via its TIR domain through defined TRAF6-binding motifs, regulating K63-linked polyubiquitination and IL-8 production [PMID:31243359], and it controls TLR7-driven type I interferon output and IgG class switching by supporting STAT1 Tyr701 phosphorylation and IRF7 nuclear translocation [PMID:27228057]; it additionally governs TLR9/CpG-induced IL-6 secretion through a p38–MNK1/2–eIF4E translation-initiation pathway independent of mTOR [PMID:24227780]. BANK1 exists as a full-length and an exon-2-deleted (Δ2) isoform, and SLE-associated coding variants impair its suppression of IRF5 and type-I IFN, linking BANK1 dysfunction to lupus [PMID:18204447, PMID:31101814].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060090 molecular adaptor activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-168256 Immune System, R-HSA-162582 Signal Transduction
- **partners:** BLK, PLCG2, TRAF6, MYD88
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2006 | High | BANK1 (BANK) negatively regulates Akt activation downstream of CD40 signaling in B cells. BANK-deficient mice showed enhanced germinal center formation and IgM production in response to T-dependent antigens, and this phenotype was blocked in CD40-BANK double knockout mice. CD40-mediated proliferation and survival were increased in BANK-deficient B cells with enhanced Akt activation; introduction of dominant-negative Akt suppressed the augmented CD40-mediated responses, placing BANK upstream of Akt in CD40 signaling. | PMID:16546095 | Immunity |
| 2008 | Medium | BANK1 encodes a B-cell scaffold protein with two functional isoforms: a full-length form and an alternatively spliced isoform lacking exon 2 (Δ2), which lacks a putative IP3R-binding domain. The ratio of these isoforms is regulated by a branch point-site SNP (rs17266594). A nonsynonymous substitution R61H (rs10516487) in the putative IP3R-binding domain and an ankyrin domain variant A383T (rs3733197) were identified as SLE-associated functional variants. | PMID:18204447 | Nature genetics |
| 2011 | Medium | BANK1 physically interacts with the Src tyrosine kinase BLK. Co-immunoprecipitation demonstrated endogenous binding of BANK1 and BLK in a Daudi B cell line and primary naive B cells, and this binding was enhanced upon BCR stimulation with anti-IgM antibodies. Confocal microscopy confirmed co-localization of the two proteins. | PMID:21978998 | Annals of the rheumatic diseases |
| 2013 | Medium | BANK1 interacts with PLCγ2 (phospholipase C gamma 2), and this interaction is promoted by BCR stimulation. The kinase activity of BLK enhanced BANK1-PLCγ2 binding, and BLK depletion suppressed the interaction. Mutational analysis showed the interaction was dependent on specific tyrosine and proline residues on BANK1. | PMID:23555801 | PloS one |
| 2013 | High | BANK1 controls CpG (TLR9 agonist)-induced IL-6 secretion in splenic B cells via a p38-MNK1/2-eIF4E translation initiation pathway. Bank1-deficient B cells showed reduced p38 phosphorylation (without affecting ERK or JNK), reduced MNK1/2 and eIF4E phosphorylation, and reduced IL-6 secretion without affecting IL-6 mRNA stability. BANK1 did not affect mTOR/4E-BP1 phosphorylation, indicating the effect is specifically through MNK1/2-eIF4E and not via mTOR-mediated eIF4E release. | PMID:24227780 | Journal of immunology |
| 2016 | High | BANK1 controls TLR7-mediated type I interferon production and IgG class switching in B cells. Bank1-deficient B6.Sle1.yaa mice showed reduced IgG (but not IgM) antibodies and reduced autoantibodies. In purified Bank1-deficient B cells, TLR7 agonist stimulation resulted in strongly reduced Ifnb, Ifna4, Irf7, Aicda, and Stat1 gene expression. Phosphorylation of STAT1 at Tyr701 (but not Ser727) was impaired, and nuclear translocation of IRF7 in response to TLR7 agonist was reduced. | PMID:27228057 | PloS one |
| 2019 | High | BANK1 interacts with TRAF6 and MyD88, mediated through the BANK1 TIR domain. Five TRAF6-binding motifs were identified in BANK1; point mutations and decoy peptide experiments confirmed the C-terminal domain of BANK1-FL and N-terminal domain of BANK1-Δ2 are necessary for TRAF6 binding. The natural BANK1-40C variant showed increased binding to MyD88. Absence of the TIR domain in BANK1-Δ2 is important for its K63-linked polyubiquitination and IL-8 production. In mouse splenic B cells, BANK1 co-localized with TLR7 and TLR9, and double-positive BANK1-TLR7/-TLR9/-TRAF6/-MyD88 cell numbers increased after TLR7/TLR9 agonist stimulation. | PMID:31243359 | Cellular & molecular immunology |
| 2019 | Medium | Rare and low-frequency missense variants in BANK1, when present in SLE patients (but not variants found exclusively in healthy controls), impair suppression of IRF5 and type-I IFN in human B cell lines and increase pathogenic lymphocytes in lupus-prone mice. This demonstrates a functional consequence of rare coding variants in BANK1 on interferon signaling. | PMID:31101814 | Nature communications |
| 2009 | Low | Knockdown of Bank1 expression by siRNA in insulinoma NIT-1 cells protected them from cytokine-triggered apoptosis, indicating BANK1 has a pro-apoptotic role in islet beta cells downstream of DcR3-regulated pathways. | PMID:20007581 | Journal of immunology |
| 2016 | Medium | The BANK1 SLE-risk variants reduce phosphorylation of proximal BCR signaling molecules in B cells, blunt BCR- and CD40-dependent AKT activation, increase basal FOXO1 protein levels and FOXO1 target gene expression upon stimulation, and are associated with expansion of memory B cells in healthy subjects. | PMID:27816669 | Clinical immunology |
| 2018 | Medium | Decreased BANK1 expression in CIA (collagen-induced arthritis) B cells promotes enhanced antigen-presenting function and autoantibody production. Co-culture with iTregs increased BANK1 expression in CIA-B cells, limiting B cell responses through a cell contact-dependent, CTLA-4 cytokine-independent mechanism involving CTLA-4-overexpressing iTregs. | PMID:29370826 | Arthritis research & therapy |

## Citations

- PMID:16546095
- PMID:18204447
- PMID:20007581
- PMID:21978998
- PMID:23555801
- PMID:24227780
- PMID:27228057
- PMID:27816669
- PMID:29370826
- PMID:31101814
- PMID:31243359
