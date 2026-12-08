# ADAM22 curation notes

## 2026-12-08 evidence preparation

The native human Q9P0K1 record and QuickGO export seed 53 annotation contexts and five alternative products. Preserve their source identities and isoform records. None of the seeded contexts carries a NOT qualifier. In particular, the metalloprotease and proteolysis assertions are positive electronic annotations; their interpretation must be assessed against the actual human protein, not its family name.

ADAM22 is a noncatalytic membrane receptor. The human ectodomain structure explains loss of the catalytic zinc environment and obstruction of the substrate groove [PMID:19692335, Structural characterization of the ectodomain of a disintegrin and metalloproteinase-22 (ADAM22), a neural adhesion receptor instead of metalloproteinase: insights on ADAM function; https://doi.org/10.1074/jbc.M109.014258]. This is direct structural evidence, not a newly performed substrate-cleavage assay. The local native cache is abstract-only; indexed original Results and Figure 2 were also inspected. A broad ADAM family assignment does not restore the missing catalytic machinery.

Extracellular LGI1 binding and intracellular engagement of PSD-95-family scaffolds form the central molecular mechanism. Human LGI1–ADAM22 structures and interface-mutant binding assays establish ligand recognition [PMID:29670100, https://doi.org/10.1038/s41467-018-03947-w]. The ADAM22 C-terminal motif engages a PSD-95 PDZ domain; the human R896* truncation separates preserved LGI1 binding from impaired PSD-95 association in heterologous cells [PMID:33397806, https://doi.org/10.1073/pnas.2022580118]. Patient variants additionally separate trafficking, ligand-binding and scaffold-association defects, with functional experiments in COS7 cells rather than human neurons [PMID:35373813, https://doi.org/10.1093/brain/awac116].

Mouse conditional deletion and rescue show a requirement for the PDZ-binding tail in functional excitatory synapses. Reduced AMPA/NMDA synaptic responses occur without a generalized decrease in measured surface AMPA currents or spine density [PMID:26178195, https://doi.org/10.1073/pnas.1511910112; original Figures 3–4 and supplemental Figure S3]. The local cache contains only the abstract, while the original online Results and figure legends were accessible. These distinctions limit claims about physical synapse number or global receptor delivery. The later mouse tail-deletion study found no significant hippocampal LTP difference in its tested conditions [PMID:33397806, Figure 5C].

LGI4-dependent peripheral myelination is a separate, mouse-supported receptor context: Schwann cells provide LGI4 and Adam22 is required on axons [PMID:20220021, https://doi.org/10.1523/JNEUROSCI.6287-09.2010]. ADAM22 does not synthesize myelin, and no new human myelination annotation follows merely from receptor necessity. The axonal localization donor evidence is assessed separately [PMID:20089912].

Historical adhesion experiments require attention to the tested construct. Overexpression of the cytoplasmic tail in SGH44 cells and full-length ADAM22 in HEK293 cells produced different adhesion/spreading outcomes [PMID:12589811; PMID:15882968]. The glioma proliferation study reports an integrin-related explanation, but its accessible abstract alone does not establish purified binary integrin binding [PMID:16385342]. These contexts must not displace the neural receptor mechanism or imply universal tumor-suppressor activity.

## Sources, access and provenance

Native publication and Reactome caches are retained unchanged after fetching; full-text flags describe those caches, not every online source inspected. Supporting excerpts in the review must match the native cache. Where a relevant original result cannot be verified, the annotation remains UNDECIDED rather than becoming a claim that the curator used the wrong gene.

The native PANTHER lookup retrieved 357 reviewed members of PTHR11905. Its previous metadata version is retained exactly from Git, and a compact retention receipt records the newly fetched metadata differences and member-table hash. This broad family lookup is not a reconstruction of PAINT ancestral node placement. Target-specific loss of catalytic machinery, rather than donor count or a family label, is the relevant evidence for evaluating enzymatic transfers.

The configured Falcon provider failed authentication and its Perplexity fallback returned HTTP 401 for insufficient quota. Neither produced a research report. These notes record manual primary-source research; no provider-named report was authored manually.

The task's direct user-supplied instructions govern any supported refinement of an overly general term. Original machine assertions remain intact; independently cited evidence is identified separately in each review decision. Supported generic associations follow the standing ClinGen KEEP_AS_NON_CORE instruction, with unresolved pairs left UNDECIDED. No NEW annotation is implied by a candidate mechanism or by a need to complete a pathway.

## Existing GO-CAM model

Production model [67b1629100002554](../../../gocams/67b1629100002554/67b1629100002554-src.yaml), frozen at repository commit 0d4ea8ffdb0a35e37a9854e51849da880ceeae64, already places human ADAM22 in the LGI1 receptor role (GO:0038023) in positive regulation of synaptic transmission (GO:0050806). It places LGI1 upstream and the DLG4 adaptor downstream. The ADAM22 molecular-function/process transfer cites rat A0A8I6AMW2; its plasma-membrane location cites PMID:27066583. This preserves the curator's intended role even though the donor's current flat GO display no longer shows the transferred receptor/process rows. The model supports role consistency and is not independent experimental evidence. No NEW process annotation is needed to recreate that modeled relationship.
### Primary-evidence core synthesis (2026-12-08)

The single core unit links LGI1 receptor activity to PSD-95-family scaffolds, synaptic AMPAR organization and excitatory transmission. Native annotations 44–46 and 48–51 were independently recommended ACCEPT; no NEW process annotation is proposed.

PMID:26178195 was examined as online primary full text although its native cache contains only the abstract. Mouse conditional deletion/rescue experiments (Figs 3–4, S3–S4) distinguish functional synapse maintenance from bulk AMPAR surface delivery and spine formation. The absence of a significant LTP change in the specific PMID:33397806 ΔC5 experiment (Fig 5C) prevents a blanket plasticity claim.

The trans-synaptic complex assignment follows curated membership, structural work and mouse nanoscale organization evidence. It does not assert that every proposed assembly has been directly visualized across an endogenous human synaptic cleft, nor that channel/receptor co-complex membership establishes direct ADAM22 binding.

PMID:20220021 separately establishes an axonal LGI4-receptor role: Fig 2B extracellular binding, Fig 4 mouse neurons with rat Schwann cells, and Fig 5 cell-type-specific mouse deletion. This is included as qualified biological context, without adding a NEW myelination BP or overlapping core unit. The downstream signal returning to Schwann cells remains unresolved.

ADAM22 lacks the active-site architecture for metalloprotease catalysis (PMID:19692335, Fig 2); calcium-site regulation in that paper is a proposed interpretation. Historical glioma/heterologous-cell adhesion and proliferation findings remain context-specific.

### Generic binding evidence audit (2026-12-08)

The native rows 3–28 were reviewed against the papers and their interaction evidence. Row 3 can be refined to 14-3-3 protein binding (GO:0071889). Rows 6, 8–10, 12, 15–19, 21–23, 26–27 can be refined to PDZ domain binding (GO:0030165); these are binding capacities, not assignments of the partner's scaffolding or signaling function. Rows 4, 5 and the compound LGI1+DLG4 row 7 retain supported generic binding as non-core. The original 2014 SCRIB pair's supplement was inaccessible, but independent exact-pair/domain evidence from 2018 and 2022 supports row 6; no claim is made to have inspected that original pair.

For PMID:36115835 the paper's DAPF detection threshold is BI 0.05. Author data encode subthreshold results as pKd 0. IntAct's corresponding kd:1.0x10(molar), negative=false records are not interpreted as measured positive affinities. Rows 11, 13, 14, 20, 24, 25 and 28 remain UNDECIDED for their source-specific partner contexts; this is not evidence that full-length proteins cannot bind. Above-threshold results concern the ADAM22 C-terminal peptide QSARLWETSI and isolated PDZ constructs. The selected DAPF measurements have n=1 and do not establish full-length physiological complexes.

Author source: [ProfAff database.sql at b73936d5d91e11a0a06151078879a429f7c1603a](https://raw.githubusercontent.com/GoglG/ProfAff/b73936d5d91e11a0a06151078879a429f7c1603a/database.sql), SHA-256 ae93de569282512f7f5922602aac9ef789c3428c9520c9cd734a78b5cfea477e; linked from the paper's database/code availability section (GitHub GoglG/ProfAff, DOI:10.5281/zenodo.6820648). Source payload was read in memory and not retained. Reproduction: read the CREATE TABLE PDZPBM column order, parse INSERT tuples without executing SQL, select PBM='ADAM22' and PBM_uniprot='Q9P0K1', and inspect PDZ, DAPF_BI_norm_aver, DAPF_n and COMP_neglogKd. PDZK1 is labeled NHERF3, PATJ Inadl, and WHRN DFNB31 in this dataset. pKd=-log10(Kd in molar); for quantified rows Kd in µM=10^(6-pKd). Do not transform encoded zero to a measured dissociation constant.

The table reports a selected above-threshold domain for each supported partner, or every inspected domain for the unresolved partners. GRIP2_6 is an additional positive measurement in the authors' data even though the retrieved IntAct records for GRIP2 cover four different, subthreshold domains. Full compact extracted rows, native domain spans and source hashes are retained in binding-reviews-v1.json.

| Row | Native partner | Author PDZ identifier | Author result | IntAct locator |
| --- | --- | --- | --- | --- |
| 10 | GRID2IP / A4D2P6 | GRID2IP_2 | 4.29650440; Kd 50.52 µM | intact:EBI-67009070; imex:IM-30294-12724 |
| 11 | MPDZ / O75970 | MPDZ_5, MPDZ_10, MPDZ_12 | pKd encoded 0; all BI <0.05 | intact:EBI-67724903, intact:EBI-67733798, intact:EBI-67826481 |
| 12 | DLG4 / P78352 | DLG4_3 | 4.22817602; Kd 59.13 µM | intact:EBI-67020431; imex:IM-30294-13982 |
| 13 | APBA1 / Q02410 | APBA1_1, APBA1_2 | pKd encoded 0; all BI <0.05 | intact:EBI-67825149, intact:EBI-70782885 |
| 14 | TJP1 / Q07157 | TJP1_3, TJP1_2 | pKd encoded 0; all BI <0.05 | intact:EBI-67846484, intact:EBI-67486470 |
| 15 | DLG1 / Q12959 | DLG1_3 | 4.66390028; Kd 21.68 µM | intact:EBI-66961580; imex:IM-30294-7476 |
| 16 | SCRIB / Q14160 | SCRIB_3 | 5.32023259; Kd 4.78 µM | intact:EBI-66918715; imex:IM-30294-2796 |
| 17 | PDZK1 / Q5T2W1 | NHERF3_1 | 4.87703576; Kd 13.27 µM | intact:EBI-66942107; imex:IM-30294-5334 |
| 18 | FRMPD2 / Q68DX3 | FRMPD2_2 | 3.96513776; Kd 108.36 µM | intact:EBI-67075143; imex:IM-30294-20044 |
| 19 | MAGI2 / Q86UL8 | MAGI2_6 | 4.21832132; Kd 60.49 µM | intact:EBI-67022575; imex:IM-30294-14220 |
| 20 | LNX2 / Q8N448 | LNX2_3, LNX2_2 | pKd encoded 0; all BI <0.05 | intact:EBI-67556461, intact:EBI-67778075 |
| 21 | PATJ / Q8NI35 | Inadl_3 | 4.92274206; Kd 11.95 µM | intact:EBI-66938530; imex:IM-30294-4942 |
| 22 | LNX1 / Q8TBB1 | LNX1_1 | 4.43101481; Kd 37.07 µM | intact:EBI-66988631; imex:IM-30294-10466 |
| 23 | DLG3 / Q92796 | DLG3_2 | 4.32274531; Kd 47.56 µM | intact:EBI-67004466; imex:IM-30294-12214 |
| 24 | MAGI1 / Q96QZ7 | MAGI1_1, MAGI1_2 | pKd encoded 0; all BI <0.05 | intact:EBI-67641062, intact:EBI-67550953 |
| 25 | APBA2 / Q99767 | APBA2_2, APBA2_1 | pKd encoded 0; all BI <0.05 | intact:EBI-67501528, intact:EBI-67590969 |
| 26 | GRIP2 / Q9C0E4 | GRIP2_6 | 3.83729000; Kd 145.45 µM | Author data; no corresponding positive record retrieved |
| 27 | WHRN / Q9P202 | DFNB31_1 | 5.41377358; Kd 3.86 µM | intact:EBI-66915805; imex:IM-30294-2490 |
| 28 | GRIP1 / Q9Y3R0 | GRIP1_7, GRIP1_5, GRIP1_3, GRIP1_4, GRIP1_2 | pKd encoded 0; all BI <0.05 | intact:EBI-67720835, intact:EBI-67708014, intact:EBI-67627287, intact:EBI-67696726, intact:EBI-67660667 |

PMID:30126976 exact-pair records are DLG1 EBI-20731463 (ADAM22 898–906 versus DLG1 224–307) and SCRIB EBI-20730346 / EBI-20730770 (ADAM22 898–906 versus SCRIB 719–829 / 1004–1089). The latter records also map a decrease upon mutation at ADAM22 residue 898. The experiments are p8 filamentous phage display against PDZ constructs. Native UniProt CC INTERACTION pair quotes corroborate pair identity, while the paper quotes establish method context; neither is presented as a substitute for the inspected primary interaction records or author measurements.

## Action provenance and completed assessment

The user directly supplied an AGENTS instruction block in the 2026-12-08 curation conversation, headed `# AGENTS.md instructions for /Users/cjm/orca/workspaces/ai-gene-review/aigr-mendelian`. This was a user message, not a read of the checked-in AGENTS symlink. Its text says "if the term is too general, then MODIFY should be used, with a proposed replacement term for the correct specific function" and directs use of "a holistic synthesized picture of the gene function". The supplied block does not contain the repository's later own-row-evidence restriction. Applying that instruction here supports the independently corroborated SCRIB refinement (row 6) and membrane refinements (rows 40–41), with original source identities preserved. This records the curator's scoped application of the session instructions, not a new repository-wide ruling or a claim that the user individually specified those row numbers.

The five positive catalytic/proteolysis inferences are removed on target-specific structural evidence. Their source CHECK requests preserve the valid domain/family assignments and do not assert that an uninspected PAINT ancestral node lacks the function. All source defects remain NOT_REPORTED. The original integrin and negative-adhesion claims remain unresolved with their precise access and construct limitations. CNS development is retained as a broader non-core context; the single core captures the ligand receptor/scaffold mechanism. No NEW row is proposed.

Final annotation actions: 5 REMOVE, 9 UNDECIDED, 18 MODIFY, 4 KEEP_AS_NON_CORE, 17 ACCEPT. All 53 native contexts and five alternative products are preserved. Status remains DRAFT while documented validation advisories are retained; this does not add a project completion count before verified delivery.
