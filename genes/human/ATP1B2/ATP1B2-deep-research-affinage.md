---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP1B2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P14415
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

# Affinage mechanistic annotation for ATP1B2 (human)

## Current model (mechanistic narrative)

ATP1B2 (AMOG) is the β2 isoform of the Na,K-ATPase β-subunit, functioning both as an obligate auxiliary subunit of the ion pump and as a cell-surface adhesion molecule in the nervous system [PMID:1688561, PMID:1383200]. It assembles stably with the α catalytic subunit — preferentially α2/α3 but not α1 in astrocytes — to form a functional sodium pump; reconstitution with α1 in Xenopus oocytes yields an active ouabain-sensitive isozyme with slightly lower maximal transport rate and external K+ affinity than the α1/β1 pump [PMID:1688561, PMID:1383200]. Independent of pump activity, the glycosylated extracellular domain of β2 mediates Ca2+-independent adhesion: it binds specific neuronal subpopulations through a distinct mechanism unrelated to L1, N-CAM or HNK-1 [PMID:2457661], forms N-glycan-dependent homophilic trans-dimers [PMID:35887102], and promotes neurite outgrowth via an unidentified neuronal receptor in an isoform-specific manner not replicated by β1 [PMID:7504672]. In glioma cells, re-expression of β2 increases adhesion and suppresses invasion, while its loss in astrocytes enhances invasion, linking it to control of cell motility [PMID:12887597, PMID:23887941]; β2 also negatively regulates Merlin/NF2 to modulate Hippo/YAP and EGFR signaling in cerebellar granule precursors [PMID:31062247]. In vivo loss or non-replaceable substitution of β2 causes apoptotic photoreceptor degeneration—cones more severely than rods—associated with reduced retinoschisin, a secreted retinal protein that interacts with β2 [PMID:8793730, PMID:40558505], and the canine SINE-insertion loss-of-function allele causes spongy degeneration with cerebellar ataxia (SDCA2) [PMID:28620085]. ATP1B2 is the ACSA-2 epitope and serves as a stable astrocyte cell-surface marker in adult mouse brain [PMID:28373281].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098631 cell adhesion mediator activity, GO:0005215 transporter activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-1500931 Cell-Cell communication, R-HSA-162582 Signal Transduction
- **partners:** ATP1A2, ATP1A3, ATP1A1, RS1
- **complexes:** Na,K-ATPase

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1990 | High | AMOG (ATP1B2) is a homologue of the β-subunit of Na,K-ATPase with 40% amino acid identity to the rat brain Na,K-ATPase β subunit. Immunoaffinity-purified AMOG was associated with a 100 kDa protein comprising the α2 (and possibly α3) isoforms of the Na,K-ATPase catalytic subunit, but not α1. A monoclonal anti-AMOG antibody that blocks adhesion increased ouabain-inhibitable 86Rb+ uptake in intact cultured astrocytes, demonstrating functional association with the Na,K-ATPase pump. AMOG-mediated adhesion occurred at 4°C and in the presence of ouabain, indicating adhesion is independent of Na,K-ATPase pump activity. | PMID:1688561 | The Journal of cell biology |
| 1992 | High | AMOG/β2 expressed by cRNA injection in Xenopus oocytes assembles with endogenous Xenopus α1 or coexpressed Torpedo α1 subunits to form a functional α1/AMOG sodium pump isozyme, as demonstrated by ouabain binding site quantification and ouabain-sensitive 86Rb+ uptake. The α1/AMOG isozyme has slightly lower maximum transport rate and apparent affinity for external K+ than the α1/β1 isozyme. Immunoprecipitation from digitonin extracts confirmed stable association between AMOG and α1 subunits. | PMID:1383200 | The Journal of biological chemistry |
| 1993 | High | AMOG/β2, but not the β1 subunit of Na,K-ATPase, promotes neurite outgrowth when expressed on L-cells used as substrates for cerebellar and hippocampal neurons. This effect was specifically inhibited by anti-AMOG/β2 antibodies and a neuronal membrane fraction, and partially inhibited by the soluble recombinant extracellular domain of AMOG/β2, demonstrating that the extracellular domain mediates this function via an unknown neuronal receptor. | PMID:7504672 | The Journal of biological chemistry |
| 1988 | Medium | Immunoaffinity-purified AMOG incorporated into liposomes binds specifically to neurons (including PC12 cells) but not to oligodendrocytes, astrocytes, or fibroblasts in cerebellar cultures. Binding was inhibited by Fab fragments of monoclonal AMOG antibodies (but not by L3 anti-carbohydrate antibodies), and was not blocked by antibodies to L1, N-CAM, or L2/HNK-1, demonstrating AMOG acts as an adhesion ligand for specific neuronal subpopulations via a distinct, independent mechanism. | PMID:2457661 | The Journal of neuroscience |
| 2003 | Medium | Re-expression of AMOG/β2 in AMOG/β2-negative C6 rat glioma cells by transfection increased cell adhesion and decreased migration on Matrigel compared to AMOG/β2-negative counterparts, demonstrating a direct role of AMOG/β2 in controlling glioma cell adhesion and invasion. | PMID:12887597 | Neuropathology and applied neurobiology |
| 2013 | Medium | Overexpression of AMOG in GBM cells decreased invasion without affecting migration or proliferation, while knockdown of AMOG in normal human astrocytes increased invasion, establishing a direct role for AMOG/β2 in suppressing glioma invasion. | PMID:23887941 | Neuro-oncology |
| 2019 | Medium | In cerebellar granule precursor cells, β2-subunit (AMOG) knockdown resulted in increased Merlin/NF2 expression, increased YAP phosphorylation, and decreased N-Ras expression, demonstrating that β2-subunit negatively regulates Merlin/NF2 and thereby modulates Hippo/YAP signaling. β2 knockdown also altered EGFR signaling kinetics in a Merlin-dependent manner and impaired EGF-induced actin cytoskeleton reorganization. Isoform specificity was confirmed: β1 knockdown did not replicate these effects. | PMID:31062247 | Molecular neurobiology |
| 2019 | Medium | Reduction of AMOG expression in human glioblastoma cells (U-87 MG, U251, SHG44) elevated L1CAM expression, accompanied by decreased cell apoptosis and senescence, establishing an inverse regulatory relationship between AMOG and L1CAM expression in glioma cells. | PMID:31510944 | BMC cancer |
| 1996 | Medium | Disruption of the AMOG/β2 gene in mice leads to apoptotic (TUNEL-positive, ultrastructurally confirmed) death of photoreceptor cells in the retina beginning around postnatal day 9 and massively by day 16, correlated with elevated GFAP in retinal astrocytes and ectopic GFAP in Müller cells, while other retinal cell types are unaffected. | PMID:8793730 | Journal of neurocytology |
| 2022 | Medium | The glycosylated extracellular domain of human β2/AMOG can form energetically stable trans-interacting homodimers. CHO fibroblasts transfected with β2 formed larger cell aggregates than controls; tunicamycin treatment reduced aggregation, implicating N-glycans. Protein-protein interaction assays in MDCK and CHO cells showed β2 subunits on the cell surface interact with each other in trans, establishing β2/AMOG as a homophilic adhesion molecule. | PMID:35887102 | International journal of molecular sciences |
| 1992 | Medium | The cis-acting positive regulatory element AMRE (sequence GAGGCGGGG at positions -87 to -79) in the rat AMOG/Na,K-ATPase β2 subunit gene promoter enhances promoter activity and acts in a mutually compensating manner with an Sp1 element at -147 to -142, as demonstrated by transient transfection assays in multiple cell lines. | PMID:1377671 | Journal of biochemistry |
| 2017 | Medium | A SINE insertion (227 bp) into the ATP1B2 gene in Belgian Shepherd (Malinois) dogs causes aberrant RNA splicing, reduced ATP1B2 protein expression in the CNS, and results in spongy degeneration with cerebellar ataxia (SDCA2), a phenotype similar to Atp1b2 knockout mice. | PMID:28620085 | G3 (Bethesda, Md.) |
| 2025 | Medium | In Atp1b2 knock-in mice (expressing β1 instead of β2 under Atp1b2 regulatory elements), cones degenerate rapidly (absent by 4 months) while rods degenerate slowly, demonstrating that β2 is specifically required for cone photoreceptor survival and cannot be fully replaced by β1. Levels of retinoschisin, a secreted retina-specific protein that directly interacts with the β2-subunit, were greatly reduced in mutant retinas, linking β2 to retinoschisin-dependent signaling. | PMID:40558505 | Cells |
| 2017 | Medium | The ACSA-2 antibody epitope was identified as ATP1B2 by overexpression and knockdown assays, immunoblotting, and immunohistochemistry, establishing ATP1B2 as a cell surface marker of astrocytes in adult mouse brain that is stably expressed across multiple CNS injury and disease models. | PMID:28373281 | The Journal of biological chemistry |

## Citations

- PMID:12887597
- PMID:1377671
- PMID:1383200
- PMID:1688561
- PMID:23887941
- PMID:2457661
- PMID:28373281
- PMID:28620085
- PMID:31062247
- PMID:31510944
- PMID:35887102
- PMID:40558505
- PMID:7504672
- PMID:8793730
