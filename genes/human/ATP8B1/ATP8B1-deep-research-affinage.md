---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP8B1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O43520
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 25
citation_count: 25
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP8B1 (human)

## Current model (mechanistic narrative)

ATP8B1 (FIC1) is a P4-ATPase phospholipid flippase that maintains plasma membrane lipid asymmetry at apical/canalicular surfaces and thereby protects epithelial membranes and organizes apical polarity [PMID:17948906, PMID:16799980]. It functions as an obligate heterodimer, requiring the accessory protein CDC50A (or CDC50B) for exit from the endoplasmic reticulum and trafficking to the apical membrane of hepatocytes, cholangiocytes, enterocytes, and other epithelia [PMID:17948906, PMID:15496606]; once at the canalicular membrane it actively flips phosphatidylserine from the outer to the inner leaflet [PMID:17948906, PMID:11682026]. Cryo-EM structures define a catalytic cycle of autophosphorylation gated by autoinhibitory N- and C-terminal tails, with full activation requiring tail release and binding of phosphoinositides—most markedly PI(3,4,5)P3—and lipid substrate, while Ser403 recognizes the sn-2 ester bond of glycerophospholipid substrates of broad specificity including phosphatidylinositol [PMID:35416773, PMID:37980352, PMID:35349344]. In the liver this flippase activity preserves canalicular membrane integrity against hydrophobic bile salts, acting complementarily with the ABCB4 floppase: loss of ATP8B1 permits bile salt extraction of phosphatidylserine, cholesterol, and ectoenzymes, a defect rescued genetically by removing ABCB4 [PMID:16799980, PMID:21820390, PMID:18466903]. In epithelial cells ATP8B1 builds the apical domain by providing negatively charged lipids that cluster Cdc42 to enforce apical singularity [PMID:26416959], enables apical localization and function of the bile salt transporter SLC10A2/ASBT and of CFTR [PMID:25239307, PMID:27301931], mediates intestinal lysophosphatidylcholine absorption controlling hepatic choline supply [PMID:37990006], and supports tight junction barrier integrity via Claudin-4 [PMID:38366839]. In lung epithelium ATP8B1 additionally acts as a cardiolipin importer, clearing cardiolipin from extracellular fluid through a basic residue-enriched motif to protect surfactant during pneumonia [PMID:20852622]. Disease-causing mutations stratify by their effect on CDC50A binding and trafficking: severe PFIC1 mutations abolish the interaction and canalicular localization, whereas milder BRIC1 mutations retain partial function [PMID:19731236, PMID:25421123].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0008289 lipid binding, GO:0005215 transporter activity, GO:0016787 hydrolase activity
- **localization:** GO:0005886 plasma membrane, GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-1430728 Metabolism, R-HSA-382551 Transport of small molecules, R-HSA-9609507 Protein localization, R-HSA-1643685 Disease
- **partners:** CDC50A, CDC50B, ABCB4, SLC10A2, CFTR, CDC42, CLDN4
- **complexes:** ATP8B1-CDC50A flippase heterodimer

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2008 | High | ATP8B1 requires CDC50A (and CDC50B) as accessory proteins for exit from the endoplasmic reticulum and trafficking to the plasma membrane; when co-expressed with CDC50 proteins, ATP8B1 functions as a phosphatidylserine flippase at the plasma membrane, reducing phosphatidylserine exposure on the outer leaflet by 17–25%. | PMID:17948906 | Hepatology |
| 2006 | High | Atp8b1 deficiency in mice causes loss of phospholipid asymmetry at the canalicular membrane (increased biliary excretion of phosphatidylserine, cholesterol, and ectoenzymes), rendering the canalicular membrane less resistant to hydrophobic bile salts and subsequently impairing bile salt transport into bile. | PMID:16799980 | Hepatology |
| 2001 | High | FIC1/ATP8B1 protein localizes to the canalicular membrane of hepatocytes and to the apical membrane of cholangiocytes, as demonstrated by immunoblot of isolated membrane fractions and immunohistochemistry; it is absent from canalicular membranes in PFIC1 patients. | PMID:11682026 | Journal of Hepatology |
| 2011 | High | ATP8B1-CDC50A complex (phosphatidylserine flippase) acts complementarily with ABCB4 (phosphatidylcholine floppase) to maintain canalicular membrane integrity; overexpression of ABCB4 is toxic to cells, and this toxicity is counteracted by co-expression of the ATP8B1-CDC50A complex; in Atp8b1-deficient mice, bile salt feeding induces extraction of phosphatidylserine and ectoenzymes from the canalicular membrane, which is prevented in Atp8b1/Abcb4 double-knockout mice. | PMID:21820390 | Gastroenterology |
| 2022 | High | Cryo-EM structure of human ATP8B1-CDC50A at 3.1 Å reveals that ATP8B1 is autoinhibited by its N- and C-terminal tails, which interact with the catalytic sites and flexible domain interfaces; ATP hydrolysis is activated by truncation of the C-terminus and requires phosphoinositides (most markedly PI(3,4,5)P3); removal of both N- and C-termini results in full activation; a synthetic peptide mimicking the C-terminal segment can restore inhibition. | PMID:35416773 | eLife |
| 2023 | High | Nine cryo-EM structures of ATP8B1-CDC50A at 2.4–3.1 Å resolution reveal the catalytic cycle including autophosphorylation from ATP (with water occupying the transport site upon phosphorylation), two distinct autoinhibited states (closed and outward-open), a PI(3,4,5)P3 binding site in an electropositive pocket between TM segments 5, 7, 8, and 10, broad lipid specificity including phosphatidylinositol as a transport substrate, and a critical role of Ser403 in recognizing the sn-2 ester bond of glycerophospholipid substrates. | PMID:37980352 | Nature Communications |
| 2022 | High | Cryo-EM structures of ATP8B1 complexed with CDC50A and CDC50B reveal an autoinhibited state that is released upon substrate binding; bile acids facilitate release of autoinhibition, suggesting a feedback loop where bile acids modulate lipid asymmetry maintenance by ATP8B1. | PMID:35349344 | Proceedings of the National Academy of Sciences of the United States of America |
| 2009 | High | PFIC1 missense mutations (G308V, D554N, G1040R) abolish or severely reduce ATP8B1 interaction with CDC50A and prevent canalicular membrane localization entirely, while BRIC1/ICP missense mutations (D70N, I661T, R867C) show reduced but not absent CDC50A interaction and retain residual canalicular localization; this provides a molecular explanation for the difference in disease severity between PFIC1 and BRIC1. | PMID:19731236 | Hepatology |
| 2010 | High | Atp8b1 functions as a cardiolipin importer in lung epithelial cells; it binds and internalizes cardiolipin from extracellular fluid via a basic residue-enriched motif; Atp8b1 mutant mice and humans with ATP8B1 mutations show elevated cardiolipin in lung fluid during pneumonia, impairing surfactant function. Peptide encompassing the cardiolipin-binding motif or Atp8b1 gene transfer reduces lung injury in mice. | PMID:20852622 | Nature Medicine |
| 2004 | Medium | FIC1/ATP8B1 does not transport taurocholate and its overexpression has no effect on the function of BSEP or ASBT (apical bile acid transporters) in polarized MDCK cells. | PMID:15209631 | Journal of Gastroenterology and Hepatology |
| 2004 | Low | Mutations in ATP8B1 result in reduced hepatic expression of FXR (farnesoid X receptor) and its target genes (BSEP, small heterodimer partner), based on gene expression analysis of liver from a PFIC1 patient; this implicates FIC1 in FXR-dependent bile acid homeostasis. | PMID:15317749 | Human Molecular Genetics |
| 2008 | High | ATP8B1 knockdown in human and rat hepatocytes does not alter FXR expression or activity (FXR-dependent transporter induction is intact), but Bsep function is significantly reduced and exposure of the canalicular membrane to the hydrophobic bile acid CDCA causes focal membrane disruption and luminal accumulation of NBD-phosphatidylserine, consistent with Atp8b1 acting as an aminophospholipid flippase that protects canalicular membrane integrity. | PMID:19027009 | Gastroenterology |
| 2009 | Medium | ATP8B1 knockdown in HepG2 cells specifically downregulates FXR mRNA and protein, as well as FXR target genes (ABCB11/BSEP, SHP, UGT); treatment with FXR agonist GW4064 can partially rescue FXR downregulation; other nuclear receptors (PXR, CAR) and transcription factors (HNF-1α, HNF-4α) are unaffected. | PMID:19228886 | American Journal of Physiology - Gastrointestinal and Liver Physiology |
| 2009 | Medium | Wild-type FIC1 expression increases FXR-dependent transcription in luciferase assays; three PFIC1 mutants (G308V, T456M, D554N) show reduced stimulatory effect on FXR activity and fail to interact with CDC50A in co-precipitation assays; CDC50A co-expression enhances FIC1-mediated FXR stimulation only with wild-type FIC1. | PMID:19381753 | Journal of Gastroenterology |
| 2004 | Medium | Fic1 protein is localized to apical membranes of enterocytes, pancreatic acinar cells, gastric pit epithelial cells, and hepatocytes/cholangiocytes; in the small intestine, Fic1 expression is developmentally regulated and increases postnatally in mice. | PMID:15496606 | Pediatric Research |
| 2014 | High | The ATP8B1-CDC50A heterodimer is essential for the apical membrane localization and activity of SLC10A2/ASBT (apical sodium-dependent bile salt transporter) in intestinal Caco-2 cells; depletion of ATP8B1 causes impaired apical membrane insertion of SLC10A2, reducing bile salt uptake. | PMID:25239307 | Biochimica et Biophysica Acta |
| 2015 | High | ATP8B1 enables Cdc42 clustering at the apical membrane during enterocyte polarization by providing negatively charged membrane lipids that interact with the polybasic region of Cdc42; loss of ATP8B1 increases Cdc42 mobility and results in formation of multiple apical domains (loss of singularity); re-establishing Cdc42 clustering by membrane tethering or reducing its diffusion restores normal apical membrane size. | PMID:26416959 | Journal of Cell Biology |
| 2016 | High | ATP8B1 is essential for correct apical localization of CFTR (cystic fibrosis transmembrane conductance regulator) in human intestinal and pulmonary epithelial cells; ATP8B1 depletion reduces CFTR protein at the apical membrane and impairs CFTR-mediated chloride transport; apical membrane insertion of ectopically expressed CFTR is strongly impaired in ATP8B1-depleted cells. | PMID:27301931 | Biochimica et Biophysica Acta |
| 2016 | Medium | Several CFTR corrector compounds (4-PBA, SAHA, NB-DNJ, C4, C5, C13, C17) improve plasma membrane targeting of the misfolded p.I661T-ATP8B1 mutant in vitro; combination of SAHA and C4 additively improves cell surface abundance of p.I661T-ATP8B1. | PMID:26879107 | Journal of Hepatology |
| 2008 | High | Atp8b1 deficiency leads to increased biliary cholesterol excretion that is independent of Abcg5/Abcg8 transporter activity; instead, it results from reduced detergent resistance and nonspecific extraction of cholesterol from the canalicular membrane by bile salts. | PMID:18466903 | Gastroenterology |
| 2023 | High | Intestinal ATP8B1 regulates hepatic choline levels through apical membrane absorption of lysophosphatidylcholine (LPC) in enterocytes; IEC-specific Atp8b1 knockout mice develop steatohepatitis by 4 weeks due to LPC malabsorption and consequent hepatic choline deficiency; choline supplementation fully rescues the steatohepatitis phenotype. | PMID:37990006 | Nature Communications |
| 2022 | High | In chronic pancreatitis, Atp8b1 expression in pancreatic acinar cells is transcriptionally suppressed by H3K27me3-mediated promoter methylation; Atp8b1 promotes LPC production and macrophage efferocytosis; Bhlha15 is identified as a transcription factor that binds the Atp8b1 promoter and promotes its transcription; Atp8b1 complementation increases LPC and improves chronic pancreatitis outcomes. | PMID:36273194 | Cell Death & Disease |
| 2024 | High | ATP8B1 is important for establishment of the intestinal epithelial barrier; ATP8B1 knockdown in Caco-2 cells delays barrier formation and alters levels and localization of the tight junction protein Claudin-4 (CLDN4); ATP8B1-deficient mice are highly susceptible to DSS-induced colitis with increased intestinal permeability; co-immunoprecipitation in Caco2-BBE cells overexpressing ATP8B1-eGFP identifies binding partners. | PMID:38366839 | Journal of Crohn's & Colitis |
| 2004 | High | Atp8b1(G308V/G308V) mutant mice show perturbed bile salt homeostasis (elevated serum bile salts, expansion of systemic bile salt pool upon feeding) but no impairment of canalicular bile secretion; failure of homeostasis occurs without defect in hepatic bile secretion; hydrophobic bile salt infusion causes cholestasis in wild-type but not mutant mice, which maintain high biliary output and more extensively rehydroxylate the bile salt. | PMID:14976163 | Human Molecular Genetics |
| 2015 | Medium | Eleven out of 14 ATP8B1 mutations at exon-intron boundaries result in complete exon skipping (aberrant splicing with absence of correctly spliced product), mostly associated with PFIC phenotype; three mutations lead to partially correct splicing and are associated with BRIC phenotype; amount of correctly spliced product inversely correlates with disease severity; modified U1 snRNAs complementary to mutated splice donor sites can rescue splicing defects. | PMID:25421123 | Hepatology |

## Citations

- PMID:11682026
- PMID:14976163
- PMID:15209631
- PMID:15317749
- PMID:15496606
- PMID:16799980
- PMID:17948906
- PMID:18466903
- PMID:19027009
- PMID:19228886
- PMID:19381753
- PMID:19731236
- PMID:20852622
- PMID:21820390
- PMID:25239307
- PMID:25421123
- PMID:26416959
- PMID:26879107
- PMID:27301931
- PMID:35349344
- PMID:35416773
- PMID:36273194
- PMID:37980352
- PMID:37990006
- PMID:38366839
