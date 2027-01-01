---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/COX16
affinage_run_date: 2026-06-09T22:57:19
uniprot_accession: Q9P0S2
self_evaluation_pairwise: win
faith_pct: 100.0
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

# Affinage mechanistic annotation for COX16 (human)

## Current model (mechanistic narrative)

COX16 is a small mitochondrial inner-membrane protein that functions as an assembly factor for cytochrome c oxidase (Complex IV), where it is essential for COX biogenesis in both yeast and human cells [PMID:12446688, PMID:29355485, PMID:33169484]. Its C-terminus faces the intermembrane space, and it is physically present in COX1-containing assembly intermediates, mature COX, and COX–bc1 supercomplexes [PMID:12446688, PMID:28821616]. Mechanistically, COX16 associates specifically with newly synthesized COX2 and with the copper metallochaperones SCO1, SCO2, and COA6, and is required for recruitment of SCO1 to the COX2 assembly module; patient-mimicking SCO1 mutations disrupt this interaction, and COX16 further participates in merging the COX1 and COX2 assembly lines [PMID:29381136]. Consistent with a role in copper delivery to COX2, copper supplementation partially rescues COX activity and restores COX subunit levels in COX16-null cells despite COX16 lacking a canonical copper-binding motif [PMID:29355485]. A homozygous nonsense variant abolishing COX16 causes complete loss of holo-Complex IV, with rescue by wild-type cDNA confirming its requirement for human COX biogenesis [PMID:33169484].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0140104 molecular carrier activity
- **localization:** GO:0005739 mitochondrion
- **pathway (Reactome):** R-HSA-1852241 Organelle biogenesis and maintenance
- **partners:** COX2, SCO1, SCO2, COA6, COX1
- **complexes:** cytochrome c oxidase (Complex IV), COX–bc1 supercomplex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2002 | Medium | Yeast Cox16p is an integral component of the mitochondrial inner membrane with its C terminus exposed to the intermembrane space, and is essential for cytochrome c oxidase (COX) assembly. Cox16p is not involved in maturation of subunit 2, copper recruitment, or heme A biosynthesis. | PMID:12446688 | The Journal of biological chemistry |
| 2017 | Medium | Yeast Cox16p is physically present in Cox1p assembly intermediates, in mature cytochrome c oxidase, and in COX–bc1 supercomplexes, and appears substoichiometric with Cox1p and Cox4p. | PMID:28821616 | The Journal of biological chemistry |
| 2018 | High | Human COX16 encodes a small mitochondrial transmembrane protein that faces the intermembrane space; its ablation in HEK293 cells impairs COX assembly and it co-immunoprecipitates with COX2, indicating a role in the COX2 subassembly module. Copper supplementation rescues COX activity and restores steady-state COX subunit levels in COX16 knockout cells, implicating COX16 in copper delivery to COX2 despite lacking a canonical copper-binding motif. | PMID:29355485 | Biochimica et biophysica acta. Bioenergetics |
| 2018 | High | Human COX16 interacts specifically with newly synthesized COX2 and with its copper-center-forming metallochaperones SCO1, SCO2, and COA6. COX16 is required for recruitment of SCO1 to the COX2 assembly module. Patient-mimicking mutations in SCO1 disrupt interaction with COX16. COX16 is also found in COX1-containing assembly intermediates and participates in merging the COX1 and COX2 assembly lines. | PMID:29381136 | eLife |
| 2020 | Medium | Complete loss of COX16 protein (homozygous nonsense variant p.Arg82*) leads to total absence of holo-complex IV, and lentiviral transduction with wild-type COX16 cDNA rescues complex IV biosynthesis in patient fibroblasts, confirming COX16 is required for cytochrome c oxidase biogenesis in human cells. | PMID:33169484 | Human mutation |
| 2022 | Medium | The SYNJ2BP-COX16 fusion protein (resulting from abnormal gene splicing) promotes mitochondrial fission in breast cancer; SUMOylation at K107 is required for its mitochondrial subcellular localization. SUMOylated SYNJ2BP-COX16 recruits DRP1 to mitochondria, promotes UBC9 binding to DRP1, enhances DRP1 SUMOylation and phosphorylation at S616, and induces mitochondrial fission. The non-SUMOylatable K107R mutant fails to promote these effects. | PMID:35998797 | Cancer letters |
| 2024 | Medium | The RNA-binding protein DAZAP1 undergoes liquid-liquid phase separation in the nucleus and enhances COX16 expression by regulating pre-mRNA alternative splicing of COX16, thereby promoting mitochondrial respiration and OSCC invasion. Loss of DAZAP1 in mouse OSCC models suppressed COX16 expression and reduced tumor growth and metastasis. | PMID:39120588 | Cancer research |

## Citations

- PMID:12446688
- PMID:28821616
- PMID:29355485
- PMID:29381136
- PMID:33169484
- PMID:35998797
- PMID:39120588
