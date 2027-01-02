---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ZBTB7B
affinage_run_date: 2026-06-11T09:02:06
uniprot_accession: O15156
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 17
citation_count: 17
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ZBTB7B (human)

## Current model (mechanistic narrative)

ZBTB7B (ThPOK/c-Krox) is a BTB-POZ and zinc finger transcription factor that binds GC-rich promoter elements to either activate or repress target genes, governing extracellular matrix production, T cell lineage commitment, and adipocyte and tumor metabolic programs [PMID:8702912, PMID:17878336]. Its zinc finger and C-terminal domains carry transactivation activity while the POZ domain mediates homo- and heterodimerization with related family members [PMID:8702912, PMID:11691585], and DNA recognition depends on base contacts made by the first zinc finger, since the R367Q mutation abolishes major-groove binding and collapses CD4 T cell development [PMID:31792077]. In matrix-producing cells it directly occupies the COL1A1 and other collagen, fibronectin, and elastin promoters, cooperating with Sp1/Sp3 and acting as a docking platform that recruits NF-κB p65 to repress collagen transcription [PMID:11691585, PMID:15982635, PMID:22139845]. In the immune system it promotes CD4 expression by antagonizing Runx1/Runx3-mediated repression and controls the effector balance of NKT cells, with BTB-POZ domain mutation skewing them toward an IL-17-producing RORγt+ phenotype [PMID:17878336, PMID:23105140]. ZBTB7B also acts beyond classical transcription: it recruits the Blnc1/hnRNPU ribonucleoprotein complex to drive the brown/beige adipocyte thermogenic program [PMID:28784777] and recruits the m6A demethylase ALKBH5 to IL6 mRNA to limit its nuclear export [PMID:32828308]. In cancer contexts it directly represses c-Jun to maintain adult hepatocyte identity and restrain HCC initiation [PMID:38225233], activates the glycolytic genes LDHA and ADPGK [PMID:39107297, PMID:41807371], suppresses the lncRNA H19 to limit hepatic lipogenesis [PMID:39714087], and restricts breast cancer EMT by repressing WNT and TGFβ programs [PMID:41231242]. Its protein level and activity are tuned post-translationally by SUMOylation, which stabilizes its transcriptional activity [PMID:39107297], and by NEDD4-mediated ubiquitination at K450, which targets it for proteasomal degradation [PMID:41807371].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0003677 DNA binding, GO:0140110 transcription regulator activity
- **localization:** GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-74160 Gene expression (Transcription), R-HSA-168256 Immune System, R-HSA-1430728 Metabolism, R-HSA-8953854 Metabolism of RNA, R-HSA-1643685 Disease
- **partners:** SP1, SP3, RELA, HNRNPU, ALKBH5, AR, NEDD4
- **complexes:** Blnc1/hnRNPU ribonucleoprotein complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1996 | High | c-Krox (ZBTB7B) binds to multiple GC-rich sites in the promoters of both mouse alpha1(I) and alpha2(I) collagen genes. Structure/function analysis localized the transactivation domain to the zinc finger and C-terminal domains, and the dimerization domain to the C-terminal end of the protein. | PMID:8702912 | The Journal of biological chemistry |
| 1997 | Medium | c-Krox (ZBTB7B) binds to a site at approximately -248 to -230 in the human biglycan promoter, as confirmed using recombinant human c-Krox expressed in COS cells, implicating it in transcriptional regulation of biglycan in bone cells. | PMID:9421237 | Journal of bone and mineral research |
| 2001 | Medium | hcKrox (ZBTB7B) represses the promoters of fibronectin, alpha1(I) collagen, alpha2(I) collagen, and elastin genes. The POZ domain and zinc-finger region mediate homo- and heterodimerization with related family members hcKrox-beta and hcKrox-gamma, as shown by co-immunoprecipitation and EMSA. | PMID:11691585 | Matrix biology |
| 2005 | Medium | c-Krox (ZBTB7B) overexpression inhibits radiosulfate incorporation into glycosaminoglycans and represses UDP-glucose dehydrogenase (UDPGD) gene transcription in articular chondrocytes through a cis-element between +18 and +39 bp of the UDPGD gene, likely acting in concert with Sp1/Sp3. | PMID:15982635 | Biochemical and biophysical research communications |
| 2007 | High | Zbtb7b (ThPOK) promotes CD4 expression by antagonizing Runx3- and Runx1-mediated transcriptional repression of CD4. This antagonism is transcriptional, requires domains of Zbtb7b essential for CD4 lineage commitment in vivo, and is abolished by histone deacetylase inhibitor treatment, suggesting Zbtb7b acts by reducing expression of factors cooperating with Runx to repress CD4. | PMID:17878336 | Journal of immunology |
| 2011 | High | c-Krox (ZBTB7B) binds the proximal COL1A1 promoter and physically interacts with Sp1, Sp3, and the p65 subunit of NF-κB. NF-κB p65 is recruited to the promoter via protein-protein interaction with these trans-activators (including c-Krox) to inhibit COL1A1 transcription; siRNA knockdown of c-Krox prevented the p65 inhibitory effect on COL1A1 in scleroderma fibroblasts. | PMID:22139845 | The Journal of biological chemistry |
| 2012 | High | A missense mutation in the BTB-POZ domain of ZBTB7B (helpless mouse) intrinsically disrupts NKT cell subset development: mutant mice have NKT cells that lack CD4, gain CD8, are hyperproliferative, express RORγt, and predominantly produce IL-17 instead of IFN-γ, demonstrating ZBTB7B genetically controls the balance of NKT effector subsets. | PMID:23105140 | Journal of immunology |
| 2017 | High | Zbtb7b is required for activation of the thermogenic gene program in brown and beige adipocytes. Mechanistically, Zbtb7b recruits the Blnc1/hnRNPU ribonucleoprotein complex (identified by proteomic analysis) to activate thermogenic gene expression. Genetic ablation of Zbtb7b impairs cold-induced transcriptional remodeling in brown fat and reduces beige fat browning. | PMID:28784777 | Proceedings of the National Academy of Sciences |
| 2020 | Medium | Zbtb7b suppresses irradiation-induced IL-6 production by recruiting the RNA demethylase ALKBH5 to IL6 mRNA, leading to demethylation of N6-methyladenosine (m6A) on IL6 mRNA and inhibition of its nuclear export. | PMID:32828308 | Biochemical and biophysical research communications |
| 2020 | High | The R367Q mutation in the first DNA-binding zinc finger domain of ThPOK (ZBTB7B) impairs DNA binding by loss of base contact in the major groove, causing severe reduction of CD4 single-positive T cells and dampened proinflammatory immune responses in vivo. ChIP-seq identified transcriptional networks regulated by ThPOK-containing chromatin complexes relevant to T cell lineage specification. | PMID:31792077 | Infection and immunity |
| 2024 | High | ZBTB7B acts as a permissive regulator of HCC initiation by directly repressing c-Jun expression and competing with c-Jun for chromatin binding. ZBTB7B deficiency down-regulates adult liver-specific gene expression, primes livers to a fetal-like state, and accelerates HCC initiation; knockdown or dominant-negative c-Jun delayed HCC in ZBTB7B-deficient livers. | PMID:38225233 | Cell death & disease |
| 2024 | Medium | ZBTB7B transcriptionally activates the LDHA promoter to regulate glycolysis; its transcriptional activity is stabilized by SUMOylation. ALDH1A1 acts upstream of ZBTB7B in this pathway; binding sites of ZBTB7B on the LDHA promoter were mapped by luciferase reporter and ChIP-qPCR. | PMID:39107297 | Cell death & disease |
| 2024 | Medium | Zbtb7b suppresses expression of the lncRNA H19 to attenuate hepatic de novo lipogenesis and increase fatty acid oxidation in MASLD-related HCC, protecting against lipid accumulation in hepatocytes. | PMID:39714087 | Physiological reports |
| 2025 | Medium | ZBTB7B co-localizes and directly binds to the androgen receptor (AR) via the N-terminal domain (NTD) of AR. ZBTB7B depletion reduces AR expression, suppresses AR nuclear translocation and stability, and promotes AR ubiquitination and proteasomal degradation in LNCaP prostate cancer cells, acting upstream of AR. | PMID:41378003 | Translational cancer research |
| 2025 | Medium | ZBTB7B represses breast cancer EMT by suppressing expression of EMT genes, WNT/β-catenin target genes, and pro-metastatic TGFβ pathway components, restricting breast cancer cells to a luminal epithelial phenotype. This repressive function is associated with super-enhancer regulation of ZBTB7B itself. | PMID:41231242 | Cellular and molecular life sciences |
| 2026 | Medium | ZBTB7B transcriptionally activates GPR17 expression in glioma cells, suppressing PKA phosphorylation, amplifying mitochondrial ROS, and triggering Caspase3-dependent apoptosis; ZBTB7B also upregulates CXCL10 secretion to enhance CD4+ and CD8+ T cell tumor infiltration. | PMID:41294275 | Journal of molecular cell biology |
| 2026 | Medium | ZBTB7B transcriptionally activates ADPGK (a non-canonical glycolytic enzyme) expression. The E3 ubiquitin ligase NEDD4 directly interacts with ZBTB7B, mediates its ubiquitination at K450, and targets it for proteasomal degradation, thereby suppressing ADPGK expression and glycolysis in lung adenocarcinoma. | PMID:41807371 | Oncogenesis |

## Citations

- PMID:11691585
- PMID:15982635
- PMID:17878336
- PMID:22139845
- PMID:23105140
- PMID:28784777
- PMID:31792077
- PMID:32828308
- PMID:38225233
- PMID:39107297
- PMID:39714087
- PMID:41231242
- PMID:41294275
- PMID:41378003
- PMID:41807371
- PMID:8702912
- PMID:9421237
