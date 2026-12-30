---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATG101
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9BSB4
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

# Affinage mechanistic annotation for ATG101 (human)

## Current model (mechanistic narrative)

ATG101 is a HORMA-domain protein essential for autophagy initiation in metazoans, functioning as an integral subunit of the ULK1-Atg13-FIP200 complex that nucleates phagophore formation [PMID:19597335, PMID:19287211]. It associates with the complex through a constitutive heterodimer with the Atg13 HORMA domain, an interaction conserved from C. elegans (EPG-9/EPG-1) and Drosophila to humans, and assembles into an architecture analogous to the Mad2 conformational heterodimer [PMID:22885670, PMID:26299944]. A central function of ATG101 is to stabilize Atg13: it protects Atg13 from proteasomal degradation and caps the otherwise exposed Atg13 HORMA domain, and its own levels are controlled by HUWE1-mediated ubiquitination of its C-terminal region [PMID:19287211, PMID:26754330, PMID:34502089]. ATG101 acts as an interaction hub that couples the ULK1 complex to downstream autophagy machinery: its WF (Trp-Phe) finger, normally sequestered in a hydrophobic pocket, becomes exposed to recruit downstream factors and, together with PI3P-binding WIPI2/WIPI3 proteins, inserts into the membrane to position the ULK1 kinase for ATG16L1 phosphorylation [PMID:26299944, PMID:26754330, PMID:bio_10.1101_2025.11.07.687251]. Its C-terminal region bridges the ULK1 complex to the PtdIns3K complex (VPS34, VPS15, BECN1, UVRAG) [PMID:30081750]. Independently of ULK1, the ATG13-ATG101 dimer binds ATG9A to govern ATG9A distribution, and loss of ATG101 causes aberrant ATG9A accumulation at stalled cargo clusters [PMID:34369648]. Loss of ATG101 across model organisms impairs basal and starvation-induced autophagy, causing accumulation of ubiquitin/p62-positive aggregates and tissue-specific developmental defects [PMID:24895579, PMID:30760524]. ATG101 additionally links autophagy to other pathways through physical interaction with the Hedgehog receptor PTCH1, which blocks autophagic flux independently of SMO [PMID:29453315].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060090 molecular adaptor activity, GO:0008289 lipid binding, GO:0140313 molecular sequestering activity
- **localization:** GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-9612973 Autophagy
- **partners:** ATG13, ULK1, ATG9A, WIPI2, WIPI3, HUWE1, PTCH1, PIK3C3
- **complexes:** ULK1-ATG13-FIP200 complex, ATG13-ATG101 HORMA heterodimer, ATG9A-ATG13-ATG101 complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2009 | High | ATG101 (FLJ11773) is a novel mammalian Atg13-binding protein that associates with the ULK1-Atg13-FIP200 complex, most likely through direct interaction with Atg13. In Atg13 siRNA-treated cells, ATG101 is present solely as a monomer, indicating that complex incorporation depends on Atg13. ATG101 is important for the stability and basal phosphorylation of Atg13 and ULK1. GFP-ATG101 localizes to the isolation membrane/phagophore, and ATG101 knockdown suppresses GFP-LC3 dot formation and causes accumulation of LC3-I, establishing ATG101 as essential for autophagy initiation. | PMID:19597335 | Autophagy |
| 2009 | High | ATG101 (FLJ11773) interacts with ULK1 in an Atg13-dependent manner, stabilizes Atg13 expression by protecting it from proteasomal degradation, and is essential for macroautophagy. Intracellular localization of the ULK1 complex is regulated by nutrient conditions. | PMID:19287211 | Autophagy |
| 2012 | Medium | The C. elegans ATG101 homolog EPG-9 directly interacts with EPG-1/Atg13 and is essential for autophagic degradation of protein aggregates and starvation survival, placing ATG101 function in the Atg1/Atg13 pathway across metazoans. | PMID:22885670 | Autophagy |
| 2014 | Medium | Drosophila Atg101 dimerizes and is predicted to fold into a HORMA domain. Loss of Atg101 impairs both starvation-induced and basal autophagy, leading to accumulation of ref(2)P/p62-positive aggregates. Mapping experiments show Atg101 binds the N-terminal HORMA domain of Atg13 and may also interact with two unstructured regions of Atg1. Atg101 also interacts with ref(2)P. | PMID:24895579 | BioMed research international |
| 2015 | High | Crystal structure of the human Atg13 HORMA domain in complex with full-length ATG101 HORMA domain was determined. The two HORMA domains assemble with an architecture conserved in the Mad2 conformational heterodimer. The WF finger motif essential for ATG101 function is sequestered in a hydrophobic pocket, suggesting its exposure is regulated. Two benzamidine-marked hydrophobic pockets unique to animals suggest additional protein interaction sites, identifying the Atg13-ATG101 subcomplex as an interaction hub. | PMID:26299944 | Structure |
| 2016 | Medium | Structural and cell biological analysis established that ATG101 is required for stabilization of 'uncapped' Atg13 in most eukaryotes (because Atg13 HORMA domain is exposed/uncapped without ATG101), and ATG101 recruits downstream Atg proteins through its WF motif. By contrast, S. cerevisiae Atg13 is stably 'capped' and does not require Atg101. | PMID:26754330 | Cell structure and function |
| 2018 | High | The C-terminal region of ATG101, which adopts a β-strand conformation in free ATG101 but a different conformation in the ATG101-ATG13HORMA complex, is responsible for binding PtdIns3K complex components (PIK3C3/VPS34, PIK3R4/VPS15, BECN1, UVRAG). C-terminal deletion of ATG101 shows significant defects in PtdIns3K interaction and impairs autophagosome formation, establishing ATG101 as a bridge between the ULK1 and PtdIns3K complexes. | PMID:30081750 | Autophagy |
| 2018 | Medium | ATG101 physically interacts with the C-terminal domain (CTD) of the Hedgehog receptor PATCHED1 (PTCH1), connecting PTCH1 to the ULK complex. This interaction results in a blockade of basal autophagic flux and accumulation of autophagosomes with undegraded cargo, independent of PTCH1's repressive activity on SMO. | PMID:29453315 | Molecular cancer research |
| 2019 | Medium | Drosophila Atg101 loss-of-function mutants are semi-lethal, with defective developmental and starvation-induced autophagy, accumulation of ubiquitin-positive aggregates in brains (neuronal defect), shortened/thickened midguts with enlarged enterocytes, and impaired differentiation of intestinal stem cells to enterocytes. Cell type-specific rescue showed ATG101 functions in enterocytes to limit their growth. | PMID:30760524 | Journal of biological chemistry |
| 2021 | Medium | HUWE1 is the major E3 ubiquitin ligase targeting ATG101 for ubiquitination and proteasomal degradation, with the C-terminal region of ATG101 identified as the key ubiquitination domain. HUWE1 depletion stabilizes ATG101 and increases autophagy activity; this enhanced autophagy is reversed by siRNA-mediated ATG101 knockdown, placing ATG101 downstream of HUWE1 in autophagy regulation. | PMID:34502089 | International journal of molecular sciences |
| 2021 | High | ATG9A interacts specifically with the ATG13-ATG101 dimer independently of ULK1, as demonstrated by knockout/reconstitution and split-mVenus approaches. Deletion of ATG13 or ATG101 causes aberrant accumulation of ATG9A at stalled p62/SQSTM1-ubiquitin clusters, rescuable by a ULK1 binding-deficient ATG13 mutant, establishing a ULK1-independent ATG13-ATG101 complex function in regulating ATG9A distribution. | PMID:34369648 | EMBO reports |
| 2025 | High | ATG101 HORMA domain forms a tight complex with PI3P-binding proteins WIPI3 and WIPI2. Bound to WIPI2/3, the ATG13:ATG101 dimer aligns with membranes to insert its WF (Trp-Phe) finger into the membrane. Molecular dynamics simulations show cooperative stabilization of the complex on membranes by WIPIs and the ATG101 WF finger. Biochemical reconstitution and cell-based assays show that WIPI3:ATG13 engagement is required for ATG16L1 phosphorylation by ULK1, ATG13 puncta formation, and bulk autophagic flux. A PVP motif in the ULK1 IDR docks onto the ATG13:ATG101 HORMA dimer surface, bringing the ULK1 kinase domain close to the membrane. | PMID:bio_10.1101_2025.11.07.687251 | bioRxiv |
| 2025 | Medium | ATG101 HORMA domain undergoes a conformational change (fold change/metamorphosis) that enables interaction with ATG9A and ATG13 to form the essential ATG9A-ATG13-ATG101 complex. ATG101 homo-dimerization, initiated by ULK1 phosphorylation, dramatically accelerates complex formation. This creates an auto-catalytic positive feedback where ATG101 dimers propagate activation to further ATG101 molecules. Memory of ATG101 activation persists for many hours after dephosphorylation and continues to accelerate ATG9A-ATG13-ATG101 assembly. | PMID:bio_10.1101_2025.06.27.661946 | bioRxiv |
| 2025 | Medium | ATG101 is required for the ATG13-ATG9 interaction in mammals but is dispensable for this interaction in Aspergillus oryzae, due to a shift in the AoAtg9-binding site in AoAtg13. Yeast two-hybrid assays established this species-specific dependency, and evolutionary analysis showed that ATG101 was lost in some Holomycota lineages after acquisition of Atg29/Atg31 and a cap structure in Atg13. | PMID:40931865 | Autophagy |

## Citations

- PMID:19287211
- PMID:19597335
- PMID:22885670
- PMID:24895579
- PMID:26299944
- PMID:26754330
- PMID:29453315
- PMID:30081750
- PMID:30760524
- PMID:34369648
- PMID:34502089
- PMID:40931865
- PMID:bio_10.1101_2025.06.27.661946
- PMID:bio_10.1101_2025.11.07.687251
