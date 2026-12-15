---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/TEX101
affinage_run_date: 2026-06-10T10:51:54
uniprot_accession: Q9BY14
self_evaluation_pairwise: win
faith_pct: 83.33333333333333
n_discoveries: 15
citation_count: 15
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for TEX101 (human)

## Current model (mechanistic narrative)

TEX101 is a GPI-anchored, heavily N-glycosylated glycoprotein expressed on the surface of testicular germ cells that acts as a cell-surface chaperone for a network of testis-specific membrane proteins essential for sperm fertilizing competence [PMID:23633567, PMID:30429210]. Structurally it comprises two tandem Ly6/uPAR domains presenting surfaces implicated in protein-protein and membrane interactions [PMID:32608065]. On germ cells it assembles into complexes with LY6K [PMID:24501175, PMID:18503752] and with DPEP3 [PMID:21724266, PMID:30097533], and it is required post-translationally to stabilize partner proteins: in Tex101-null mice LY6K mRNA is translated but the mature protein fails to accumulate [PMID:27005865], and in men a degradation-prone TEX101 variant (G99V, rs35033974) is nearly eliminated and coincides with loss of LY6K and ADAM29, confirming the chaperone role in humans [PMID:30429210]. TEX101 is trafficked to the cell surface in a cellubrevin-dependent manner [PMID:16678124], then shed from sperm in the caput epididymis during post-testicular maturation [PMID:16388701]; this removal, mediated by the GPI-releasing activity of angiotensin-converting enzyme, is required for correct ADAM3 localization on mature sperm, and Tex101 knockout males produce fertilization-incompetent sperm lacking ADAM3 [PMID:23633567]. In seminal plasma TEX101 persists predominantly as a free soluble form [PMID:28330469]. The downstream biochemical activity of the stabilized partners and the structural basis of complex assembly beyond the LU-domain surface features [PMID:32608065] are not resolved in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098772 molecular function regulator activity, GO:0044183 protein folding chaperone
- **localization:** GO:0005886 plasma membrane, GO:0031410 cytoplasmic vesicle, GO:0005576 extracellular region
- **pathway (Reactome):** R-HSA-1474165 Reproduction
- **partners:** LY6K, DPEP3, ADAM3, ADAM29, ACE, CELLUBREVIN
- **complexes:** TEX101-LY6K complex, TEX101-DPEP3 complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2013 | High | TEX101 is a GPI-anchored protein expressed on the surface of testicular germ cells, and its removal by angiotensin-converting enzyme (ACE) via GPI-anchored protein-releasing activity (not peptidase activity) is required for correct localization of ADAM3 on mature sperm surface and for male fertility; Tex101 knockout males produce normal-looking but fertilization-incompetent spermatozoa lacking ADAM3. | PMID:23633567 | Proceedings of the National Academy of Sciences of the United States of America |
| 2014 | High | TEX101 forms a GPI-anchored protein complex with LY6K on testicular germ cells; LY6K interacts with TEX101 and ADAM3 in testicular germ cells but disappears from mature spermatozoa. Loss of LY6K causes male infertility with impaired sperm migration into the oviduct similar to Tex101-/- mice, but without loss of ADAM3, indicating LY6K acts in a parallel pathway to TEX101 for sperm fertilizing ability. | PMID:24501175 | Biology of reproduction |
| 2006 | Medium | TEX101 is associated with cellubrevin in testicular germ cells; immunoprecipitation-MS and co-IP/Western blot identified the interaction, and immunohistochemistry showed that intracellular cellubrevin is juxtaposed with intracellular TEX101 and membrane-associated cellubrevin docks near TEX101-positive plasma membranes, indicating cellubrevin-dependent vesicle trafficking mediates TEX101 transport to the germ cell surface. | PMID:16678124 | Biochemical and biophysical research communications |
| 2008 | Medium | TEX101 physically associates with LY6K within the mouse testis; both proteins co-migrate into detergent-resistant membrane (lipid raft) fractions, suggesting they collaborate on the cell membrane during spermatogenesis. | PMID:18503752 | Biochemical and biophysical research communications |
| 2005 | Medium | TEX101 is shed from the sperm surface specifically in the caput epididymis during post-testicular sperm maturation; Tex101 mRNA is expressed stage-specifically in spermatocytes and step 1-9 spermatids, with protein persisting on step 10-16 spermatids and testicular sperm, then disappearing from caput epididymal sperm. | PMID:16388701 | Zygote (Cambridge, England) |
| 2006 | Medium | TEX101 is a highly N-glycosylated (~47%) GPI-anchored glycoprotein; deglycosylation studies showed all potential N-glycosylation sites are occupied, predominantly by biantennary complex-type oligosaccharides; phosphatidylinositol-specific phospholipase C (PI-PLC) treatment caused major reduction of TEX101 cell-surface expression, confirming GPI anchorage. | PMID:16822331 | Zygote (Cambridge, England) |
| 2011 | Medium | TEX101 forms a protein complex with DPEP3 (dipeptidase 3) on the surfaces of spermatocytes, spermatids, and testicular spermatozoa in the mouse testis; the complex was identified by immunoprecipitation-LC-MS/MS and confirmed by co-immunoprecipitation. | PMID:21724266 | Journal of reproductive immunology |
| 2016 | High | TEX101 is required for stable post-translational expression of LY6K protein on testicular germ cells; in Tex101-/- mice, Ly6k mRNA is present and translated into polypeptide, but the mature LY6K protein is present at very low levels, indicating TEX101 acts as a post-translational stabilizer (co-factor) for LY6K at the cell membrane. | PMID:27005865 | Scientific reports |
| 2018 | High | Human TEX101 forms a complex with DPEP3 in testicular tissue and spermatozoa; co-immunoprecipitation-MS identified DPEP3 as the top interactor of TEX101, validated by hybrid immunoassay. An anti-TEX101 antibody (T4) was shown to disrupt the native TEX101-DPEP3 complex. | PMID:30097533 | Molecular & cellular proteomics : MCP |
| 2018 | High | The common missense variant rs35033974 (G99V) in human TEX101 results in near-complete degradation (>97%) of the variant protein in spermatozoa; homozygous men have substantially reduced levels of multiple TEX101-associated cell-surface proteins including LY6K and ADAM29, confirming TEX101 functions as a surface chaperone stabilizing a network of testis-specific proteins in humans. | PMID:30429210 | Molecular & cellular proteomics : MCP |
| 2020 | High | Crystal structures of human and mouse TEX101 were determined, revealing that TEX101 contains two tandem Ly6/uPAR (LU) domains; structural analysis identified characteristic surface features potentially involved in protein-protein interactions with LY6K and ADAM3 and membrane interactions. | PMID:32608065 | FEBS letters |
| 2007 | Medium | The TEX101 gene generates three major transcript variants through alternative promoter usage (from three 5'-untranslated exons: 1a, 1b, 1c) and alternative splicing; the exon 1c promoter has higher transcriptional activity than exon 1a in testicular cells, and transcripts 2 and 3 appear only after spermatogenesis initiates, while transcript 1 is constitutively expressed in both male and female gonads. | PMID:16941676 | Molecular reproduction and development |
| 2008 | Medium | The molecular structure of N-linked carbohydrate moieties of TEX101 varies according to subcellular localization within the seminiferous tubules; epitope mapping showed that protein epitopes (TEX101 residues 25-94) are accessible on spermatocytes but masked by glycosylation state in spermatids/testicular spermatozoa in native frozen sections, recoverable after autoclaving or SDS treatment. | PMID:18620756 | Journal of reproductive immunology |
| 2017 | Medium | In seminal plasma, TEX101 is present predominantly as a free soluble form with a small fraction associated with seminal microvesicles, as determined by size-exclusion chromatography, ultracentrifugation, and mass spectrometry. | PMID:28330469 | BMC medicine |
| 2014 | Medium | Bovine TEX101 is a GPI-anchored glycoprotein containing approximately 17 kDa of N-linked oligosaccharides, localized to the head region of cauda epididymal spermatozoa and present in plasma membrane fractions of both testicular and epididymal sperm. | PMID:24818024 | Biochemistry research international |

## Citations

- PMID:16388701
- PMID:16678124
- PMID:16822331
- PMID:16941676
- PMID:18503752
- PMID:18620756
- PMID:21724266
- PMID:23633567
- PMID:24501175
- PMID:24818024
- PMID:27005865
- PMID:28330469
- PMID:30097533
- PMID:30429210
- PMID:32608065
