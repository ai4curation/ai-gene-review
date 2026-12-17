---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP5F1D
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P30049
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 9
citation_count: 9
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP5F1D (human)

## Current model (mechanistic narrative)

ATP5F1D encodes the δ subunit of the mitochondrial F1FO ATP synthase (complex V), where it is essential for assembly of the F1FO complex, maintenance of cristae architecture, and coupling of proton translocation to ATP synthesis [PMID:29478781]. Biallelic missense variants (p.Pro82Leu, p.Val106Gly) impair complex V assembly and activity in patient fibroblasts and cause a mitochondrial disorder, with cross-species rescue in Drosophila confirming the causal genetic link [PMID:29478781]. Its expression is controlled at multiple levels: m1A methylation at A71 in exon 1 represses translation elongation by recruiting a YTHDF1/eRF1 complex that promotes premature ribosome release, while ALKBH3-mediated demethylation raises protein levels and promotes glycolysis in cancer, and E2F1 drives its transcription [PMID:35867754]. Through its control of mitochondrial energetics and mtROS, ATP5F1D acts as a node in cell-injury and inflammatory programs—its loss lowers mtROS and suppresses NLRP3/caspase-1/GSDMD-dependent pyroptosis in endometrial cancer cells [PMID:39079199], and its downregulation mediates succinate-induced endothelial mitochondrial dysfunction and pyroptosis [PMID:40817715]. ATP5F1D is required for normal spermatogenesis, as knockout mice show testicular disorganization and sperm defects [PMID:36686378]. Beyond the F1FO complex, ATP5F1D physically interacts with the cytoplasmic domain of the TPO receptor c-Mpl and dissociates upon TPO stimulation [PMID:24615392].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0005215 transporter activity
- **localization:** GO:0005739 mitochondrion
- **pathway (Reactome):** R-HSA-1430728 Metabolism, R-HSA-5357801 Programmed Cell Death
- **partners:** MPL
- **complexes:** F1FO ATP synthase (complex V)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2018 | High | Biallelic missense variants in ATP5F1D (p.Pro82Leu and p.Val106Gly) impair assembly of F1FO ATP synthase and reduce complex V activity in patient-derived fibroblasts, establishing ATP5F1D as essential for coupling proton translocation and ATP production. Cells from the p.Pro82Leu patient also showed decreased mitochondrial cristae. | PMID:29478781 | American journal of human genetics |
| 2022 | High | m1A methylation at A71 in exon 1 of ATP5D mRNA negatively regulates ATP5D translation elongation by increasing binding of the YTHDF1/eRF1 complex, facilitating premature ribosome release. Demethylation of this site by ALKBH3 increases ATP5D protein expression and promotes glycolysis in cancer cells. Additionally, m1A regulates mRNA stability of E2F1, which directly binds the ATP5D promoter to drive transcription. | PMID:35867754 | Proceedings of the National Academy of Sciences of the United States of America |
| 2014 | Medium | ATP5D (delta subunit of mitochondrial ATP synthase) physically interacts with the cytoplasmic domain of the TPO receptor c-Mpl, specifically within the Aa98-113 region. The two proteins co-localize along the plasma membrane and cytoplasm, and Atp5d dissociates from Mpl upon TPO stimulation, suggesting Atp5d participates in TPO/Mpl signaling. | PMID:24615392 | Molecular and cellular biochemistry |
| 2014 | Medium | NR1 (notoginsenoside R1) prevents ischemia-reperfusion-induced energy metabolism disorder in cardiac cells by inhibiting ROCK activity/expression and restoring mitochondrial ATP synthase δ-subunit (ATP5D) expression, both in vivo and in vitro. ROCK activator U-46619 suppressed the NR1-mediated restoration of ATP5D, placing ATP5D downstream of the RhoA/ROCK signaling axis in cardiac I/R injury. | PMID:25305180 | American journal of physiology. Heart and circulatory physiology |
| 2024 | Medium | Knockdown of ATP5F1D in endometrial cancer cells decreases mitochondrial ROS (mtROS) production and suppresses pyroptosis via the mtROS/NLRP3/caspase-1/GSDMD pathway, inhibiting cancer cell proliferation, invasion, and migration in vitro and tumor growth in vivo. | PMID:39079199 | International immunopharmacology |
| 2025 | Medium | Succinate accumulation (via DEBM treatment) downregulates ATP5F1D expression in HUVECs, leading to mitochondrial dysfunction and pyroptosis. siRNA-mediated knockdown of ATP5F1D phenocopies these effects, while lentiviral overexpression of ATP5F1D rescues mitochondrial membrane potential, reduces ROS, and mitigates pyroptosis, establishing ATP5F1D as a key downstream mediator of succinate-induced endothelial cell injury. | PMID:40817715 | Acta biochimica et biophysica Sinica |
| 2025 | Low | In a porcine cell model, BIRC6-236aa overexpression downregulates ATP5D protein expression, and ATP5D promotes mitochondrial permeability transition pore (mPTP) opening induced by TGEV infection. TGEV membrane protein suppresses circBIRC6-2, reducing BIRC6-236aa levels, which in turn permits elevated ATP5D to drive mPTP opening. | PMID:40543453 | Veterinary microbiology |
| 2025 | Medium | miR-210-3p, delivered via uterine cavity-derived exosomes, targets and suppresses ATP5D expression in macrophages, driving M2 polarization and promoting endometriosis progression. | PMID:39798647 | Life sciences |
| 2023 | Medium | ATP5D knockout in male mice causes testicular histomorphological disorganization, reduced sperm numbers, and increased sperm malformation rate, establishing ATP5D as required for normal spermatogenesis. Knockout mice showed significantly prolonged fertility duration compared to wild-type. | PMID:36686378 | Oxidative medicine and cellular longevity |

## Citations

- PMID:24615392
- PMID:25305180
- PMID:29478781
- PMID:35867754
- PMID:36686378
- PMID:39079199
- PMID:39798647
- PMID:40543453
- PMID:40817715
