---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CMYA5
affinage_run_date: 2026-06-09T22:57:18
uniprot_accession: Q8N3K9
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

# Affinage mechanistic annotation for CMYA5 (human)

## Current model (mechanistic narrative)

CMYA5 (myospryn) is a large striated-muscle scaffold protein that organizes the cardiac dyad, the junctional contact between sarcoplasmic reticulum and the Z-line where Ca2+ release is coupled to contraction [PMID:35449169]. Proximity proteomics and genetic ablation in intact hearts established that CMYA5 anchors junctional sarcoplasmic reticulum to Z-lines: during development its Z-line positioning precedes jSR positioning and T-tubule formation, and its loss disrupts dyad architecture, jSR Ca2+ release, cardiac function, and tolerance to pressure overload [PMID:35449169]. CMYA5 acts as a master organizer of dyad architecture required for correct RYR2 positioning, since a miniaturized CMYA5 delivered by AAV restores dyad structure, Ca2+ handling, contractile force, and Z-line/RYR2 alignment in heart-failure and hiPSC-CM models [PMID:39237710]; a discrete CMYA5 domain (RID) directly modulates RYR2 channel activity and suppresses arrhythmia in CPVT models [PMID:41115167]. As a sarcomeric scaffold, CMYA5 binds M-band titin and is a proteolytic substrate of calpain 3 (CAPN3), which it may protect from autolysis [PMID:20634290], and it interacts with FHL2, whose expression controls CMYA5 subcellular compartmentation in cardiac myocytes [PMID:35176204]. CMYA5 also binds the intermediate filament protein desmin in an allele-dependent manner, with a schizophrenia-associated Pro4063Leu variant increasing desmin binding [PMID:30658136].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0008092 cytoskeletal protein binding, GO:0060090 molecular adaptor activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005856 cytoskeleton, GO:0005783 endoplasmic reticulum, GO:0005634 nucleus, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-397014 Muscle contraction, R-HSA-1266738 Developmental Biology
- **partners:** TTN, CAPN3, DES, FHL2, RYR2
- **complexes:** cardiac dyad

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2010 | High | Myospryn (CMYA5) was identified as a binding partner for both M-band titin and calpain 3 (CAPN3) via yeast two-hybrid screens, confirmed by coimmunoprecipitation. Myospryn localizes to the M-band level of the sarcomere. Coexpression studies showed that myospryn is a proteolytic substrate for CAPN3, and myospryn may protect CAPN3 from autolysis. | PMID:20634290 | The Journal of biological chemistry |
| 2010 | Low | The porcine CMYA5 gene (encoding a protein with B-box coiled-coil, two fibronectin type III (FN3) repeats, and SPRY domains) is described as a direct transcriptional target of MEF2A and plays an important role in myofibrillogenesis. High expression was detected in heart and skeletal muscle across developmental stages. | PMID:20859690 | Molecular biology reports |
| 2019 | Medium | Myospryn (CMYA5) interacts with desmin (an intermediate filament protein) but not with peripherin or vimentin. The schizophrenia-associated SNP rs10043986 (Pro→Leu at position 4063) results in stronger binding of the Leu allele to desmin compared to the Pro allele, as measured by quantitative yeast two-hybrid assay and surface plasmon resonance. Myospryn localizes to the cytoplasm and nucleus in myoblast, neuroblastoma, and glioblastoma cell lines. | PMID:30658136 | Journal of psychiatric research |
| 2022 | High | CMYA5 is enriched near cardiac dyads (identified by proximity proteomics in intact hearts) and co-localizes with Z-lines, junctional sarcoplasmic reticulum (jSR) proteins, and transverse tubules (T-tubules). During cardiac development, CMYA5 positioning at Z-lines precedes jSR positioning and T-tubule formation. Ablation of CMYA5 disrupts dyad architecture, dyad positioning at Z-lines, and jSR Ca2+ release, leading to cardiac dysfunction and intolerance to pressure overload. These data establish CMYA5 as an anchor for jSR to Z-lines and a regulator of dyad architecture and Ca2+ release. | PMID:35449169 | Nature communications |
| 2022 | High | CMYA5 directly interacts with FHL2 (four-and-a-half LIM domains protein 2) in cardiac myocytes. In vitro pull-down assays mapped the interaction to both the N- and C-terminal regions of CMYA5. The interaction was confirmed in adult cardiac myocytes by proximity ligation assay and co-localization by confocal microscopy. The binding interface was mapped by peptide arrays. Loss or reduction of FHL2 expression (knockout mice or humanized HCM model) causes redistribution of CMYA5 to the perinuclear and intercalated disc region, indicating FHL2 regulates CMYA5 subcellular compartmentation. | PMID:35176204 | The FEBS journal |
| 2024 | High | Reduced CMYA5 expression contributes to dyad disorganization in heart failure and to impaired dyad assembly in hiPSC-CMs. A miniaturized CMYA5 delivered via AAV substantially improved dyad architecture, normalized cardiac function under pressure overload, increased contractile forces in hiPSC-CMs, improved Ca2+ handling, and enhanced alignment of sarcomere Z-lines with ryanodine receptor 2 (RYR2). These data confirm CMYA5 as a master organizer of cardiac dyad architecture required for proper RYR2 positioning. | PMID:39237710 | Nature biomedical engineering |
| 2025 | Medium | A specific domain of CMYA5 (termed RID) directly regulates RYR2 (ryanodine receptor 2) activity. Overexpression of RID reduced arrhythmias in catecholaminergic polymorphic ventricular tachycardia (CPVT) disease models, establishing CMYA5 as a direct modulator of RYR2 channel function. | PMID:41115167 | Circulation |

## Citations

- PMID:20634290
- PMID:20859690
- PMID:30658136
- PMID:35176204
- PMID:35449169
- PMID:39237710
- PMID:41115167
