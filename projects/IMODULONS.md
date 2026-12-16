---
title: "Using iModulonDB in bacterial gene reviews"
maturity: SCOPING
last_reviewed: 2026-12-16
tags: [PIPELINE, EVALUATION]
species: [PSEPK, ECOLI]
genes: [BenR, yrhB]
index_group: CROSS_CUTTING
---

# Using iModulonDB in bacterial gene reviews

iModulonDB applies independent component analysis (ICA) to gene expression across many samples. An iModulon can tell a reviewer **which genes vary together and under which conditions**. That can narrow a literature search for an uncharacterized protein or expose a mismatch between a transcription factor's known targets and a proposed regulon. The protein's role in that process still needs evidence of its own.

## What aigr already has

[PR #6208](https://github.com/ai4curation/ai-gene-review/pull/6208) repaired the *Pseudomonas putida* KT2440 PRECISE321 importer. Both comparison scripts call the same implementation. It checks 84 published member lists against named matrix columns and component-specific thresholds. The committed export has 1,377 gene–component pairs. For a gene-level report, use `just compare-imodulondb PSEPK BenR --output-dir /tmp/aigr-imodulondb`. The report resolves accession and locus, reads the matched review, and lists the gene's memberships separately from the modules assigned to it as regulator. [Importer and commands](../docs/imodulondb_integration.md) · [Export and provenance](P_PUTIDA/tf_census/imodulon/README.md)

All 20 cases received a scoped calibration assessment. Ten now have validated full GO reviews across three batches, beginning with BenR, HexR, PtxS and CbrB. The reports give reviewers expression context. The regulatory-evidence files cite the underlying experiments. The importer does not yet read condition-specific activities or compare target sets against those files. Its sole enabled dataset is KT2440. The old *E. coli* `precise456` and *B. subtilis* `precise91` mappings are disabled because their source and dataset identities were unverified. [Calibration](P_PUTIDA/tf_census/calibration-review.md) · [Dataset configuration](../src/ai_gene_review/data/imodulondb_organisms.yaml)

## Finding and reading a dataset

On 2026-12-16 the live JSON catalogue returned **28 datasets for 20 organisms**. The entries include five *E. coli* compendia (including PRECISE-278, PRECISE-1K and Public K-12/Modulome), *B. subtilis* `nicolas` and `modulome`, *S. aureus* `staph_precise108` and `staph_precise165`, *P. putida* `precise321` and *M. tuberculosis* `modulome`. Select the strain and compendium before joining genes. For example, PRECISE-1K has 1,035 samples, and Public K-12 includes those samples, so agreement between them reuses observations. [Live catalogue](https://imodulondb.org/api/datasets) · [PRECISE-1K paper](https://doi.org/10.1093/nar/gkad750)

| Published data | What to read |
|---|---|
| `M.csv`, `M_thresholds.csv`, per-component gene tables | **M** contains signed gene weights (genes × components). Use the published member list and check absolute weights against each component's threshold. The binary presence matrix and long presence list are separate exports. |
| `A.csv`, `sample_table.csv` | **A** gives component activity (components × samples). Join sample IDs to strain, condition, control and replicate. Activity is in the fitted model's units. |
| `iM_table.csv`, gene annotations and transcriptional regulatory network (TRN) | Join by component ID and strain-specific locus. Read the proposed regulator, functional label, reference-regulon precision/recall and, where supplied, `exp_var` (fraction of expression variance explained). That fraction measures the component's contribution to the compendium. It gives no gene-specific confidence score. |

The live dataset dashboard offers a ZIP and individual tables. Its catalogue and table routes return JSON, for example `curl -fsSL https://imodulondb.org/api/datasets/e_coli/precise1k/imodulons`. For reproducible review, use a versioned source. The pinned dashboard export below includes the CSVs above. The study repository also supplies `precise1k.json.gz` for `pymodulon.io.load_json_model`. [Live table](https://imodulondb.org/api/datasets/e_coli/precise1k/imodulons) · [Pinned dashboard CSVs](https://github.com/SBRG/modulytics/tree/01af982cb604eef842df4209abe39b033d9067d5/organisms/e_coli/precise1k/data_files) · [Study files](https://github.com/SBRG/precise1k/tree/4829b83ace51ee7980de6950077f1cf8f3746f88/data/precise1k)

The database paper describes free academic and nonprofit use. Redistribution depends on the selected artifact. For KT2440, aigr retains the MIT notices for the dashboard export and the authors’ `modulome_ppu` supplement. The separate PRECISE-1K study repository also carries an MIT notice. Record the revision, DOI and applicable notice before redistributing a new export. [Database availability statement](https://doi.org/10.1093/nar/gkae1009) · [Retained dashboard notice](P_PUTIDA/tf_census/imodulon/modulytics.LICENSE) · [Retained supplement notice](P_PUTIDA/tf_census/sources/modulome_ppu.LICENSE) · [PRECISE-1K license](https://github.com/SBRG/precise1k/blob/4829b83ace51ee7980de6950077f1cf8f3746f88/LICENSE)

## Two review decisions

**BenR, KT2440 (Q88I42 / PP_3159).** BenR is the assigned regulator of component 27, but its own transcript belongs to the TCA cycle component. The BenR component contains ten genes, including all four members of the source reference regulon (precision 4/10, recall 4/4). A previous fixed cutoff of 0.05 admitted three extra genes. The published threshold is 0.12822. Even among the ten, `catB` tracking `benA` does not establish that BenR binds both promoters. The review retains one BenR-dependent `benA` promoter relationship with strain qualifications and physical directness unresolved. It distinguishes regulation of benzoate catabolism from catalysis. [Checked membership](P_PUTIDA/tf_census/imodulon/reports/Q88I42.md) · [Promoter evidence and assays](../genes/PSEPK/BenR/BenR-regulatory-evidence.yaml)

**<gene species="ECOLI" symbol="yrhB">YrhB</gene>, *E. coli* K-12 (P46857 / b3446).** A manual PRECISE-1K lookup by b-number places YrhB in *Nitrogen* (ID 88, weight 0.17109, threshold 0.06127) and *NtrC-3* (ID 152, 0.06256, threshold 0.05256). The NtrC-3 loading clears its cutoff by only 19%, compared with 2.79 times the cutoff in *Nitrogen*. The NtrC-3 table flags b3446 as outside both its reference NtrC and RpoN target sets. In component 88 the two highest activities are the wild-type glutamine samples `p1k_00031` and `p1k_00032` (21.10 and 20.59). Glutamine was the sole listed nitrogen source for these samples. That points a curator to nitrogen-source comparisons in the `nac_ntrc` study. The existing review cites a BL21(DE3) protein-refolding assay. Whether YrhB contributes to nitrogen adaptation in K-12 remains a question for gene-specific evidence. [Component 88 members](https://github.com/SBRG/modulytics/blob/01af982cb604eef842df4209abe39b033d9067d5/organisms/e_coli/precise1k/iModulon_files/88/88_gene_table.csv) · [Component 152 members](https://github.com/SBRG/modulytics/blob/01af982cb604eef842df4209abe39b033d9067d5/organisms/e_coli/precise1k/iModulon_files/152/152_gene_table.csv) · [YrhB review](../genes/ECOLI/yrhB/yrhB-ai-review.yaml) · [Chaperone assay](https://pubmed.ncbi.nlm.nih.gov/22569261/)

## What merits a GO assertion?

Membership alone warrants a note or a research question. GO permits IEP and its high-throughput counterpart HEP for **biological process** when the cited study's expression pattern supports that particular inference. Inspect the gene's measurements, comparison and controls before proposing a BP. A shared operon, growth-rate shift or study-specific perturbation can produce the same pattern. Genes can belong to several components, and missing membership can reflect the conditions sampled. Before proposing a new annotation, check whether the protein participates in the process and how GO curators annotated comparable proteins. [aigr participation and comparator checks](../CLAUDE.md#do-not-add-what-curators-deliberately-declined-to-add) · [GO evidence codes](https://geneontology.org/docs/guide-go-evidence-codes/) · [GO rule for IEP and HEP](https://github.com/geneontology/go-site/blob/master/metadata/rules/gorule-0000006.md)

For DNA-binding transcription factor activity (GO:0003700), seek evidence of sequence-specific DNA binding and transcriptional regulation. For the regulated process or a signed target relationship, trace the promoter and perturbation evidence. A loading sign cannot establish activation or repression, and regulon enrichment may reuse the very literature under review. Promote a set of co-modulated genes to an aigr mechanism module only once independent evidence connects their activities. [Bacterial regulon evidence guidance](TRANSCRIPTION_FACTORS/bacterial-regulon-evidence.md)

Choe et al. provide a calibration case for module curation. They corrected the MdcR component's label from malonate biosynthesis to malonate catabolism after checking its enzymes. They also measured vanillate conversion to protocatechuate in a recipient carrying a *P. putida* gene set. That result supports a collective metabolic capability in the tested host. Assigning a reaction or establishing necessity for an individual member requires an assay that distinguishes its contribution. [Choe et al., PMID:38490991, full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC10943186/)

## Three proposals for review

1. **Make the existing KT2440 export easy to query offline.** Add a read-only option to `just compare-imodulondb` that reads the committed export, prints membership and regulator assignments, and links the source. Verify against BenR and an unassigned regulator such as CbrB.
2. **Pilot one explicitly named *E. coli* adapter.** Use a pinned PRECISE-1K release. Map MG1655 b-numbers to accessions under `genes/ECOLI/`, checking the strain relationship where the review uses the broader K-12 taxon. Cross-check YrhB against the two published tables and join activities to sample IDs on demand. Use small offline fixtures in CI and keep matrices in a shared local cache.
3. **Pilot a review-time prompt with a published metabolic module as a control.** Start with Choe et al. and record the biological unit assayed (gene, promoter or gene set), host and measured outcome. Then test whether lookup finds new primary evidence for a y-gene or clarifies a TF's targets. Count gene-level findings and supported mechanism modules separately before extending coverage.
