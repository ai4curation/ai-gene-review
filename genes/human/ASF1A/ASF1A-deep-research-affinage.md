---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ASF1A
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9Y294
self_evaluation_pairwise: tie
faith_pct: 100.0
n_discoveries: 27
citation_count: 24
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ASF1A (human)

## Current model (mechanistic narrative)

ASF1A is a histone H3-H4 chaperone that operates across replication-independent chromatin assembly, DNA damage signaling, and transcriptional regulation [PMID:21807893, PMID:28943310]. In its core assembly role, ASF1A is a member of the HIRA/UBN1/CABIN1/ASF1a (HUCA) quaternary complex in which HIRA serves as scaffold to assemble UBN1, CABIN1, and ASF1a for replication-independent deposition of histone variant H3.3 [PMID:19029251, PMID:21807893]; this complex is rate-limiting for senescence-associated heterochromatin foci (SAHF) and senescence-associated cell-cycle exit, and HIRA's transit through PML nuclear bodies is required for SAHF formation [PMID:15621527, PMID:17242198]. Structurally, HIRA binds the ASF1a beta-sandwich through an antiparallel B-domain beta-hairpin, and CAF-1 p60 uses B-domain-like motifs to compete for the same surface, making downstream-chaperone engagement mutually exclusive [PMID:16980972]; in nucleosome assembly ASF1a acts with sNASP, which positions H3 upstream and forms a quaternary complex that folds the H3-H4 dimer [PMID:28123037]. The chaperone surface is competitively occupied and inhibited by CODANIN-1 (CDAN1), which engages ASF1A via B-domains and histone H3 mimic helices, blocking ASF1/H3-H4 complex formation and sequestering ASF1A in the cytoplasm. Beyond assembly, ASF1A has a chaperone-independent role in DNA double-strand break repair: it is recruited to breaks, interacts with MDC1, and facilitates ATM-mediated MDC1 phosphorylation to drive RNF8/RNF168-dependent histone ubiquitination, 53BP1 recruitment, and NHEJ, a function specific to ASF1a over ASF1b and promoted by Chk1-mediated phosphorylation at Ser-166 [PMID:28943310, PMID:33503415]. ASF1A protein levels are set by ubiquitin-dependent turnover, opposed by USP52-mediated deubiquitination and stabilization, and by ATR/CRL1(βTRCP)-dependent degradation at stalled replication forks [PMID:29599486, PMID:24700029]. As a transcriptional coactivator, ASF1A promotes H3K56 acetylation at Notch target promoters to enhance RBPJ binding and cooperates with P300 to regulate H3K18 lactylation, while in development its histone-interaction activity resolves bivalent chromatin domains during ES-cell differentiation and assembles H3.3 in the paternal pronucleus [PMID:36184659, PMID:39027248, PMID:29915027, PMID:34906203].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0042393 histone binding, GO:0140110 transcription regulator activity, GO:0060090 molecular adaptor activity
- **localization:** GO:0005634 nucleus, GO:0005829 cytosol, GO:0000228 nuclear chromosome
- **pathway (Reactome):** R-HSA-4839726 Chromatin organization, R-HSA-73894 DNA Repair, R-HSA-74160 Gene expression (Transcription), R-HSA-8953897 Cellular responses to stimuli
- **partners:** HIRA, UBN1, CABIN1, CDAN1, MDC1, USP52, RAD6, EP300
- **complexes:** HUCA (HIRA/UBN1/CABIN1/ASF1a), CDAN1-ASF1A complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2005 | High | ASF1a forms a physical complex with HIRA that is rate-limiting for formation of macroH2A-containing senescence-associated heterochromatin foci (SAHF) and onset of senescence-associated cell cycle exit. As cells approach senescence, HIRA enters PML nuclear bodies where it transiently colocalizes with HP1 proteins prior to HP1 incorporation into SAHF; ASF1a is required for efficient SAHF formation and senescence-associated cell cycle exit. | PMID:15621527 | Developmental cell |
| 2006 | High | Crystal structure of ASF1a-HIRA heterodimer shows the HIRA B domain forms an antiparallel beta-hairpin binding perpendicular to the beta-sandwich of ASF1a via beta-sheet, salt bridge, and van der Waals contacts. The N- and C-terminal regions of ASF1a and ASF1b determine differential affinity for HIRA. CAF-1 p60 uses B domain-like motifs to competitively bind ASF1a, mutually exclusive with HIRA binding. | PMID:16980972 | Nature structural & molecular biology |
| 2007 | High | HIRA/ASF1a pathway cooperates with pRB and p53 in parallel to form SAHF; the HIRA/ASF1a and pRB pathways converge through the DNAJ-domain protein DNAJA2. HIRA's localization to PML bodies is required for SAHF formation, but this translocation occurs independently of functional pRB and p53. | PMID:17242198 | Molecular and cellular biology |
| 2008 | High | UBN1 (human ortholog of yeast Hpc2p) is a component of the HIRA/ASF1a chromatin-remodeling complex. The Hpc2-related domain (HRD) of UBN1 directly interacts with the N-terminal WD repeats of HIRA. UBN1 is indispensable for SAHF formation and associates with histone H3K9 methyltransferase activity at proliferation-promoting genes repressed in senescence. | PMID:19029251 | Molecular and cellular biology |
| 2011 | Medium | ASF1a is required for post-UV-repair restoration of H3K56 acetylation (H3K56Ac), which in turn is needed for dephosphorylation of γ-H2AX and cellular recovery from checkpoint arrest. ATM checkpoint kinase regulates H3K56Ac restoration. Completion of DNA damage repair itself is not dependent on ASF1a or H3K56Ac. | PMID:21727091 | Nucleic acids research |
| 2011 | High | CABIN1 is a functional fourth member of the human HIRA/UBN1/ASF1a (HUCA) quaternary complex. HIRA acts as a scaffold to assemble UBN1, ASF1a, and CABIN1. The HUCA complex preferentially deposits histone variant H3.3 into chromatin in a DNA replication-independent manner, and CABIN1 is involved in heterochromatinization of senescent cells. | PMID:21807893 | Molecular and cellular biology |
| 2011 | Medium | HIRA, but not ASF1a, is required for HP1-mediated formation of ALT-associated PML bodies (APBs) and large HP1 foci following p53/p21 pathway activation in ALT cells. HIRA and ASF1a co-localize inside PML bodies in normal fibroblasts approaching senescence, confirming a senescence-associated ASF1a/HIRA complex inside PML bodies. | PMID:21347226 | PloS one |
| 2012 | Medium | ASF1a is required for chromatin assembly onto incoming herpes simplex virus 1 (HSV-1) DNA early during lytic infection. ASF1a knockdown reduced viral DNA protection from MNase digestion, increased transcription of immediate early genes ICP0 and ICP4 at 3 hpi, and decreased viral replication and growth. | PMID:22951827 | Journal of virology |
| 2013 | Medium | ASF1a and ASF1b underwent subfunctionalization after vertebrate duplication. Regions outside the primary H3-H4 interaction surface (N- and C-terminal regions) determine preferential interactions of ASF1a versus ASF1b with distinct downstream H3-H4 chaperone complexes. ASF1a was relocated into an intron of MCM9 in tetrapod ancestors, providing a different genomic environment and replication timing context. | PMID:23645555 | Molecular biology and evolution |
| 2014 | Medium | Doxorubicin activates the ATR checkpoint pathway, which causes CRL1(βTRCP)-dependent ubiquitination and proteasomal degradation of ASF1a, leading to localized dechromatinization and repression of genes overlapping with clusters of stalled replication forks. | PMID:24700029 | Genes & development |
| 2014 | Medium | ASF1A is specifically enriched in the metaphase II human oocyte and is necessary for reprogramming of human adult dermal fibroblasts into iPSCs. Overexpression of ASF1A together with OCT4 in fibroblasts exposed to the oocyte-specific paracrine factor GDF9 is sufficient to reprogram them into pluripotent cells. | PMID:25035411 | Science (New York, N.Y.) |
| 2015 | Medium | The E2 ubiquitin-conjugating enzyme RAD6 is an evolutionarily conserved interacting protein of ASF1 that cooperates with the E3 ligase MDM2 to promote ubiquitin-proteasome-dependent turnover of ASF1A in human cells. | PMID:26336826 | Oncotarget |
| 2016 | High | In reconstituted human systems, MutSα inhibits CAF-1- and ASF1A-H3-H4-dependent packaging of a DNA mismatch into a tetrasome, supporting that MMR occurs before mismatch packaging into the tetrasome. Additionally, CAF-1- and ASF1A-H3-H4-dependent deposition of histone (H3-H4)2 tetramers suppresses unnecessary degradation of the discontinuous strand during MMR reactions. | PMID:26945061 | The Journal of biological chemistry |
| 2016 | High | sNASP contains at least two histone interaction sites, beyond the TPR-H3 peptide site that overlaps the ASF1A-H3-H4 interface, that are compatible with simultaneous ASF1A binding, allowing sNASP and ASF1A to form a quaternary complex with H3-H4. sNASP makes a specific complex with H3 alone in vitro (but not H4), suggesting it acts upstream of ASF1A in the nucleosome assembly pathway. Together, sNASP and ASF1A can fold an H3-H4 dimer in vitro. | PMID:28123037 | Nucleic acids research |
| 2016 | Medium | ASF1a associates with the acetyltransferase CBP and promotes H3K56 acetylation at the Ifnb promoter following VSV infection in macrophages, thereby enhancing IFN-β production. ASF1a is induced in VSV-infected macrophages in an IRF3-dependent manner. | PMID:27596240 | Molecular immunology |
| 2017 | High | ASF1a interacts with MDC1 and is recruited to sites of DSBs, where it facilitates the interaction of phospho-ATM with MDC1 and phosphorylation of MDC1. This enables recruitment of RNF8/RNF168 ubiquitin ligases, histone ubiquitination, 53BP1 recruitment, and NHEJ. ASF1a deficiency reduces NHEJ and sensitizes cells to DSBs. This role is specific to ASF1a (not ASF1b) and does not require its histone chaperone activity. | PMID:28943310 | Molecular cell |
| 2018 | High | USP52 is a bona fide deubiquitinase that physically associates with ASF1A and promotes ASF1A deubiquitination and stabilization, thereby facilitating chromatin assembly and cell cycle progression. USP52-promoted ASF1A stabilization sensitizes cells to DNA damage when impaired. | PMID:29599486 | Nature communications |
| 2018 | High | Asf1a is recruited to bivalent chromatin promoters (partially through association with transcription factors) and mediates nucleosome disassembly during ES cell differentiation. The Asf1a-histone interaction (not nucleosome assembly activity) is required for resolution of bivalent domains and activation of lineage-specific genes. Deletion of Asf1a compromises lineage-specific gene expression but does not affect silencing of pluripotent genes. | PMID:29915027 | Proceedings of the National Academy of Sciences of the United States of America |
| 2019 | Medium | ASF1a inhibition in tumor cells induces immunogenic macrophage differentiation in the tumor microenvironment by upregulating GM-CSF expression, and potentiates T-cell activation in combination with anti-PD-1 therapy in KRAS-mutant lung adenocarcinoma. | PMID:31744829 | Cancer discovery |
| 2019 | Medium | ASF1a inhibition in cancer cells with wild-type p53 induces widespread DNA damage, leading to robust upregulation of p53 and p21cip1 expression and cellular senescence. p53 inhibition attenuates the p21cip1 induction caused by ASF1a depletion, placing ASF1a upstream of the p53-p21 axis. | PMID:30692519 | Cell death & disease |
| 2021 | High | Chk1, activated by ATM kinase at DNA breaks in G1, directly phosphorylates ASF1A at Ser-166. ASF1A phosphorylated at Ser-166 interacts with MDC1, enhancing MDC1's interaction with ATM and stable ATM localization at DSBs. This promotes downstream histone ubiquitination, 53BP1 recruitment, and NHEJ in G1. This role of ASF1A in NHEJ is independent of its histone chaperone activity. | PMID:33503415 | Cell reports |
| 2021 | Medium | Asf1a, but not Asf1b, is required for assembly of histone H3.3 in paternal pronuclei after fertilization in mice. Asf1a knockdown severely reduces H3K56 acetylation levels and Oct4 expression in blastocyst-stage embryos. Both Asf1a and Asf1b are required for pre-implantation embryonic development, but through distinct mechanisms. | PMID:34906203 | Epigenetics & chromatin |
| 2022 | Medium | ASF1A acts as a coactivator of the Notch transcriptional complex, inducing H3K56ac modification at promoters of Notch target genes and enhancing RBPJ binding to these promoters, thereby activating Notch signaling and mediating differentiation arrest in CML blast crisis cells. | PMID:36184659 | Cell death & disease |
| 2024 | High | ASF1A was identified as a cofactor of the acetyltransferase P300 that precisely regulates the enrichment of H3K18 lactylation (H3K18la) at the SNAI1 promoter, thereby activating SNAI1 transcription and promoting endothelial-to-mesenchymal transition (EndMT) in atherosclerosis. Endothelium-specific ASF1A deletion inhibited EndMT and alleviated atherosclerosis in Apoe KO mice. | PMID:39027248 | Acta pharmaceutica Sinica. B |
| 2024 | High | Cryo-EM structure of the CODANIN-1 (CDAN1)–ASF1A complex at 3.75 Å resolution reveals that CDAN1 forms a dimer where each monomer holds two ASF1 molecules using two B-domains and two histone H3 mimic helices (HMHs). Interaction via the HMH and B-domains blocks formation of the ASF1/H3-H4 complex and sequesters ASF1A in the cytoplasm, inhibiting nucleosome assembly. | — | bioRxiv |
| 2024 | High | CDAN1 dimerizes and forms cytosolic complexes with CDIN1 and multiple copies of ASF1A/B. Cryo-EM structures show CDAN1 engages ASF1 via two B-domains and two helices that mimic histone H3 binding, allowing one CDAN1 to recruit two ASF1 molecules. ASF1A and ASF1B have different requirements for CDAN1 engagement. This sequesters and inhibits ASF1A chaperone function. | — | bioRxiv |
| 2025 | Medium | ASF1a (as part of the HIRA complex) fails to localize to PML nuclear bodies in Sp100 knockout keratinocytes even after interferon stimulation. The Sp100A isoform (via its SUMO-interacting motif) is the primary driver of HIRA/UBN1/ASF1a complex localization to PML-NBs. | — | bioRxiv |

## Citations

- PMID:15621527
- PMID:16980972
- PMID:17242198
- PMID:19029251
- PMID:21347226
- PMID:21727091
- PMID:21807893
- PMID:22951827
- PMID:23645555
- PMID:24700029
- PMID:25035411
- PMID:26336826
- PMID:26945061
- PMID:27596240
- PMID:28123037
- PMID:28943310
- PMID:29599486
- PMID:29915027
- PMID:30692519
- PMID:31744829
- PMID:33503415
- PMID:34906203
- PMID:36184659
- PMID:39027248
