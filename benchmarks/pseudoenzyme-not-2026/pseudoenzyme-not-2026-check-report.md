# Check report: pseudoenzyme-not-2026

Generated 2026-12-08.

| check | pass | info | warn | fail |
|---|---|---|---|---|
| schema | 1 | 0 | 0 | 0 |
| novelty | 9 | 7 | 0 | 0 |
| present_in_current | 7 | 9 | 0 | 0 |
| review_agreement | 10 | 0 | 0 | 0 |
| opposite_polarity_current | 0 | 2 | 2 | 0 |
| prior_knowledge | 16 | 0 | 0 | 0 |
| uniprot_leakage | 21 | 11 | 0 | 0 |
| reference_recency | 1 | 7 | 8 | 0 |
| header_leakage | 12 | 0 | 4 | 0 |
| date_window | 0 | 7 | 0 | 0 |
| prior_prediction | 1 | 0 | 7 | 0 |
| homolog_leakage | 1 | 6 | 1 | 0 |
| near_duplicate | 0 | 1 | 7 | 0 |
| balance | 1 | 0 | 0 | 0 |

## Stats

13 items, 16 targets; targets per item 1/1.0/2 (min/median/max); mean IC 7.255 bits; top reference share 0.125.

| dimension | value | count |
|---|---|---|
| aspect | F | 16 |
| assigned_by | CAFA | 2 |
| assigned_by | UNSET | 9 |
| assigned_by | UniProt | 5 |
| cafa_knowledge_category | LIMITED_KNOWLEDGE | 6 |
| cafa_knowledge_category | NO_KNOWLEDGE | 1 |
| cafa_knowledge_category | PARTIAL_KNOWLEDGE | 9 |
| difficulty | EASY | 7 |
| difficulty | MEDIUM | 1 |
| difficulty | UNSET | 8 |
| evidence_code | IDA | 15 |
| evidence_code | IMP | 1 |
| feature | NONE | 13 |
| negated | False | 8 |
| negated | True | 8 |
| source | AIGR_REVIEW | 9 |
| source | BASELINE_CONTROL | 7 |
| split | TEST | 13 |
| top_reference | PMID:10676968 | 2 |
| top_reference | PMID:40752490 | 2 |
| top_reference | PMID:41830330 | 2 |
| top_reference | PMID:41985786 | 1 |
| top_reference | PMID:39132680 | 1 |

## Prior-knowledge strata

Targets per value of each prior-knowledge measure (spec `stratify_by`) and per named stratum. `[predictor]` marks a measure read for that predictor.

| measure | value | targets |
|---|---|---|
| target.difficulty | EASY | 7 |
| target.difficulty | MEDIUM | 1 |
| target.difficulty | unknown | 8 |
| target.cafa_knowledge_category | LIMITED_KNOWLEDGE | 6 |
| target.cafa_knowledge_category | NO_KNOWLEDGE | 1 |
| target.cafa_knowledge_category | PARTIAL_KNOWLEDGE | 9 |
| target.prior_knowledge.predicted.best.relation | ANCESTOR | 2 |
| target.prior_knowledge.predicted.best.relation | EXACT | 11 |
| target.prior_knowledge.predicted.best.relation | NONE | 3 |
| target.prior_knowledge.predicted.iba.relation | EXACT | 9 |
| target.prior_knowledge.predicted.iba.relation | NONE | 7 |
| target.prior_knowledge.homolog.level | FAMILY | 4 |
| target.prior_knowledge.homolog.level | NONE | 6 |
| target.prior_knowledge.homolog.level | NOT_CHECKED | 5 |
| target.prior_knowledge.homolog.level | SUBFAMILY | 1 |
| target.prior_knowledge.literature.before_baseline | false | 6 |
| target.prior_knowledge.literature.before_baseline | true | 10 |
| target.prior_knowledge.literature.cutoffs.before_cutoff[peptalk:claude-opus-5-5] | false | 1 |
| target.prior_knowledge.literature.cutoffs.before_cutoff[peptalk:claude-opus-5-5] | true | 15 |
| target.prior_knowledge.text.in_current_go_lines | false | 5 |
| target.prior_knowledge.text.in_current_go_lines | true | 11 |
| target.prior_knowledge.text.label_in_current_text | false | 16 |
| stratum:not-target-with-baseline-positive-prediction | in | 4 |
| stratum:not-target-with-baseline-positive-prediction | out | 12 |
| stratum:not-target-contradicting-experimental | in | 1 |
| stratum:not-target-contradicting-experimental | out | 15 |
| stratum:positive-control | in | 7 |
| stratum:positive-control | out | 9 |
| stratum:control-without-direct-assay | in | 1 |
| stratum:control-without-direct-assay | out | 15 |

## Warnings and failures (29)

| check | status | item | term | message |
|---|---|---|---|---|
| reference_recency | WARN | pseudoenzyme-not-2026-O95084 | GO:0004252 | peptalk:claude-opus-5-5: PMID:41985786 published 2026-04-14, before model cutoff 2026-06-01 |
| prior_prediction | WARN | pseudoenzyme-not-2026-P11801 | GO:0004674 | predicted before cutoff by IBA,IEA |
| near_duplicate | WARN | pseudoenzyme-not-2026-P11801 | GO:0004674 | closest baseline term GO:0004674 protein serine/threonine kinase activity (Lin 1.00) |
| header_leakage | WARN | pseudoenzyme-not-2026-P11801 | GO:0004674 | protein name 'Serine/threonine-protein kinase H1' shares ['kinase', 'serine', 'threonine'] with the target label (FULL-header conditions) |
| prior_prediction | WARN | pseudoenzyme-not-2026-P27695 | GO:0003906 | predicted before cutoff by IBA |
| homolog_leakage | WARN | pseudoenzyme-not-2026-P27695 | GO:0003906 | known on 3 PTHR22748:SF6 homolog(s) (5 in the family) at baseline, 9 species checked |
| near_duplicate | WARN | pseudoenzyme-not-2026-P27695 | GO:0003906 | closest baseline term GO:0003906 DNA-(apurinic or apyrimidinic site) endonuclease activity (Lin 1.00) |
| prior_prediction | WARN | pseudoenzyme-not-2026-P32455 | GO:0003924 | predicted before cutoff by IBA,IEA |
| near_duplicate | WARN | pseudoenzyme-not-2026-P32455 | GO:0003924 | closest baseline term GO:0003924 GTPase activity (Lin 1.00) |
| prior_prediction | WARN | pseudoenzyme-not-2026-P32455 | GO:0005525 | predicted before cutoff by IBA,IEA |
| near_duplicate | WARN | pseudoenzyme-not-2026-P32455 | GO:0005525 | closest baseline term GO:0005525 GTP binding (Lin 1.00) |
| prior_prediction | WARN | pseudoenzyme-not-2026-P35030 | GO:0004252 | predicted before cutoff by IBA,IEA |
| near_duplicate | WARN | pseudoenzyme-not-2026-P35030 | GO:0004252 | closest baseline term GO:0004252 serine-type endopeptidase activity (Lin 1.00) |
| prior_prediction | WARN | pseudoenzyme-not-2026-P35813 | GO:0004722 | predicted before cutoff by IBA,IEA |
| near_duplicate | WARN | pseudoenzyme-not-2026-P35813 | GO:0004722 | closest baseline term GO:0004722 protein serine/threonine phosphatase activity (Lin 1.00) |
| prior_prediction | WARN | pseudoenzyme-not-2026-Q15262 | GO:0004725 | predicted before cutoff by IBA,IEA |
| near_duplicate | WARN | pseudoenzyme-not-2026-Q15262 | GO:0004725 | closest baseline term GO:0004725 protein tyrosine phosphatase activity (Lin 1.00) |
| header_leakage | WARN | pseudoenzyme-not-2026-Q15262 | GO:0004725 | protein name 'Receptor-type tyrosine-protein phosphatase kappa' shares ['phosphatase', 'tyrosine'] with the target label (FULL-header conditions) |
| reference_recency | WARN | pseudoenzyme-not-2026-Q6PD74 | GO:0003924 | peptalk:claude-opus-5-5: PMID:40752490 published 2025-08-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | pseudoenzyme-not-2026-Q6PD74 | GO:0005525 | peptalk:claude-opus-5-5: PMID:40752490 published 2025-08-01, before model cutoff 2026-06-01 |
| opposite_polarity_current | WARN | pseudoenzyme-not-2026-Q6ZVD8 | GO:0004722 | NOT target contradicted by 2 positive row(s) with curated evidence (EXP) in the current release |
| reference_recency | WARN | pseudoenzyme-not-2026-Q6ZVD8 | GO:0004722 | peptalk:claude-opus-5-5: PMID:40168118 published 2025-04-01, before model cutoff 2026-06-01 |
| reference_recency | WARN | pseudoenzyme-not-2026-Q7L9B9 | GO:0003906 | peptalk:claude-opus-5-5: PMID:41830330 published 2026-02-24, before model cutoff 2026-06-01 |
| reference_recency | WARN | pseudoenzyme-not-2026-Q7L9B9 | GO:0003690 | peptalk:claude-opus-5-5: PMID:41830330 published 2026-02-24, before model cutoff 2026-06-01 |
| opposite_polarity_current | WARN | pseudoenzyme-not-2026-Q92729 | GO:0004725 | NOT target contradicted by 3 positive row(s) with curated evidence (IDA, IMP, NAS) in the current release |
| reference_recency | WARN | pseudoenzyme-not-2026-Q92729 | GO:0004725 | peptalk:claude-opus-5-5: PMID:32591542 published 2020-06-26, before model cutoff 2026-06-01 |
| header_leakage | WARN | pseudoenzyme-not-2026-Q92729 | GO:0004725 | protein name 'Receptor-type tyrosine-protein phosphatase U' shares ['phosphatase', 'tyrosine'] with the target label (FULL-header conditions) |
| reference_recency | WARN | pseudoenzyme-not-2026-Q96QS6 | GO:0004674 | peptalk:claude-opus-5-5: PMID:36520605 published 2023-01-31, before model cutoff 2026-06-01 |
| header_leakage | WARN | pseudoenzyme-not-2026-Q96QS6 | GO:0004674 | protein name 'Serine/threonine-protein kinase H2' shares ['kinase', 'serine', 'threonine'] with the target label (FULL-header conditions) |

## Sources

- baseline_gaf: https://release.geneontology.org/2025-06-01/annotations/goa_human.gaf.gz (release 2025-06-01, sha256 ca20b3c6d6c515dc8944496861314de3f94c83896f2ec49ff5e355f3446e539d)
- current_gaf: https://release.geneontology.org/2026-08-05/annotations/gaf/HUMAN-uniprot.gaf.gz (release 2026-08-05, sha256 a0afba19dfb1f8fa996bc1bdcd61fd0c9bd4cf0d2bf2509d09ac86993c0e70a2)
- current_ontology: https://release.geneontology.org/2026-08-05/ontology/go-basic.obo (release 2026-08-05, sha256 b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc)
- panther_subfamilies: https://rest.uniprot.org/uniprotkb/stream (release 2026_04, sha256 n/a)
- aigr_reviews: https://github.com/ai4curation/ai-gene-review (release , sha256 n/a)
- uniprot_sequences: https://rest.uniprot.org/uniprotkb/stream (release , sha256 n/a)
- pubmed_dates: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi (release , sha256 n/a)
- homolog_gaf_MOUSE: https://release.geneontology.org/2025-06-01/annotations/mgi.gaf.gz (release 2025-06-01, sha256 f487ea13d32b6c83fed67b782e0f03a7dd02aac784bd3ea0c9ca3c857da9afff)
- homolog_gaf_RAT: https://release.geneontology.org/2025-06-01/annotations/rgd.gaf.gz (release 2025-06-01, sha256 c61fcf7262399a9cbc3025c7676439c06d16475199bfc6bcbf588498c557a0fa)
- homolog_gaf_SCHPO: https://release.geneontology.org/2025-06-01/annotations/pombase.gaf.gz (release 2025-06-01, sha256 615510d67a97d10f8d4aa919bbfe7c4f77c277d9d9de11bf18471f65d8bf6e10)
- homolog_gaf_ARATH: https://release.geneontology.org/2025-06-01/annotations/tair.gaf.gz (release 2025-06-01, sha256 a99274db28e57ebc9691fb2d70f8bc2e18f774984cbb19593e885158b7469d0d)
- homolog_gaf_DICDI: https://release.geneontology.org/2025-06-01/annotations/dictybase.gaf.gz (release 2025-06-01, sha256 1bf5fa831627f7381cede8e88856631cac8aa8be3793e21e392978ed6d38d0ee)
- homolog_gaf_YEAST: https://release.geneontology.org/2025-06-01/annotations/sgd.gaf.gz (release 2025-06-01, sha256 2d57be41dc345c39cb2730c3332e60cd859d1b712c2da61bda902ec2f5569bb7)
- homolog_gaf_DROME: https://release.geneontology.org/2025-06-01/annotations/fb.gaf.gz (release 2025-06-01, sha256 e06101ede9da1e07ac7913a182cdf1fbff3201baa1763f241de2344cfc2c94d6)
- homolog_gaf_DANRE: https://release.geneontology.org/2025-06-01/annotations/zfin.gaf.gz (release 2025-06-01, sha256 829f393b1edf3b3a0bf961646a02decebc858a553b64d12df30742601f00629c)
- panther_family_members: https://rest.uniprot.org/uniprotkb/stream (release 2026_04, sha256 n/a)
- gene2pubmed: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi (release , sha256 n/a)
- unisave: https://rest.uniprot.org/unisave (release , sha256 n/a)
