---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATXN2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q99700
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 20
citation_count: 20
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATXN2 (human)

## Current model (mechanistic narrative)

ATXN2 is a cytoplasmic RNA-binding protein that functions in post-transcriptional control by assembling with polyribosomes and poly(A)-binding protein (PABP) to regulate the translation and stability of selected mRNAs [PMID:16835262]. It engages polyribosomes through two independent conserved elements — an N-terminal Lsm/LsmAD domain that contacts mRNA directly and a PAM2 motif that binds PABP and promotes polyribosome assembly [PMID:16835262]. Through this machinery ATXN2 acts as a selective translational regulator: it binds and controls specific transcripts including RGS8 [PMID:25902068], the N-acetylaspartate-synthesis enzyme transcript Nat8l [PMID:31376479], and m6A-modified TNFRSF1A (TNFR1), the last driving NF-κB and MAPK activation in esophageal carcinoma cells [PMID:34995801]. In model organisms it operates within RNA-regulatory complexes — with PAB-1 in the C. elegans germline [PMID:15342467] and with TWENTY-FOUR (TYF) to activate PER translation in Drosophila circadian neurons by promoting TYF–PABP interaction [PMID:23687048]. Beyond translation, ATXN2 has broader roles in cell physiology: it regulates centrosome size, microtubule dynamics and cytokinesis in C. elegans via complexes with SZY-20 and modulation of PAR-5 and γ-Tubulin [PMID:27689799, PMID:27559134], acts as an mTOR repressor downstream of AMPK [PMID:27457958], and modifies metabolic and mitochondrial-quality-control programs, including parallel stress-induced regulation with PINK1 [PMID:27597528] and lipid metabolism [PMID:16293225]. ATXN2 expression is autoregulated and transcription-factor controlled, serving as a ZBRK1 co-activator on its own promoter [PMID:20926453] and requiring ETS1 for expression [PMID:22914732]. CAG-repeat (polyglutamine) expansion in ATXN2 causes spinocerebellar ataxia type 2, in which cytoplasmic mutant protein progressively sequesters PABPC1, TDP-43 and TIA1 into insolubility, suppresses cholesterol biosynthesis, and indirectly perturbs calcium homeostasis in neurons [PMID:22956915, PMID:10973246, PMID:33577922, PMID:26868665].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0003723 RNA binding, GO:0045182 translation regulator activity, GO:0140110 transcription regulator activity
- **localization:** GO:0005829 cytosol, GO:0005840 ribosome, GO:0005815 microtubule organizing center
- **pathway (Reactome):** R-HSA-8953854 Metabolism of RNA, R-HSA-1640170 Cell Cycle, R-HSA-9609507 Protein localization
- **partners:** PABPC1, ZBRK1, FBXW8, PARK2, SZY-20, TYF, TDP-43, TIA1
- **complexes:** ATXN2-PABP polyribosome complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2006 | High | Ataxin-2 and its Drosophila homolog ATX2 physically assemble with polyribosomes and poly(A)-binding protein (PABP). Assembly with polyribosomes is mediated independently by two distinct conserved regions: an N-terminal Lsm/LsmAD domain and a PAM2 motif. The PAM2 motif mediates physical interaction with PABP and also promotes polyribosome assembly, suggesting ATX2 binds mRNA directly through its Lsm/LsmAD domain and indirectly via PABP. | PMID:16835262 | Human molecular genetics |
| 2004 | High | C. elegans ATX-2 (ortholog of human ataxin-2) forms a complex with PAB-1 (cytoplasmic poly(A)-binding protein) and is required for germline development. Loss of ATX-2 causes reduced germline stem cell proliferation and abnormal masculinization, resulting from inappropriate translational regulation normally mediated by GLD-1 and MEX-3 KH-domain proteins. | PMID:15342467 | Development (Cambridge, England) |
| 2002 | Medium | Drosophila Datx2 (ataxin-2 homolog) is a dosage-sensitive regulator of actin filament formation. Loss-of-function or overexpression results in actin filament formation defects, female sterility, and tissue degeneration. Datx2 does not assemble with actin filaments, indicating its role in actin regulation is indirect. | PMID:12524342 | Genetics |
| 2013 | High | Drosophila ATX2 is required for circadian locomotor behavior and PER accumulation in circadian pacemaker neurons. ATX2 functions as an activator of PER translation by forming a complex with TWENTY-FOUR (TYF) and promoting TYF's interaction with poly(A)-binding protein (PABP). | PMID:23687048 | Science (New York, N.Y.) |
| 2005 | Medium | Ataxin-2 knockout mice are viable but show adult-onset obesity on a fat-enriched diet, and female Sca2-/- mice show reduced birth frequency (segregation distortion). No major histological abnormalities were observed in surviving knockout mice, indicating ataxin-2 is not essential for development but affects metabolic regulation. | PMID:16293225 | Biochemical and biophysical research communications |
| 2012 | Medium | Expanded ATXN2 (CAG42 knock-in) sequesters PABPC1 into insolubility in mouse cerebellum. In vitro, ATXN2 overexpression reduces PABPC1 levels. FBXW8 is selectively induced in old CAG42 knock-in cerebellum and decreases the level of expanded insoluble ATXN2 protein in vitro, suggesting FBXW8 partially alleviates ATXN2 aggregation. | PMID:22956915 | PLoS genetics |
| 2015 | High | ATXN2 interacts selectively with RGS8 mRNA as shown by RNA immunoprecipitation. Expanded polyglutamine ATXN2 impairs this interaction, reduces RGS8 mRNA levels, and reduces RGS8 protein levels more severely than mRNA levels. Mutant ATXN2 reduces RGS8 expression in an in vitro coupled translation assay, supporting a role for ATXN2 in translational regulation of RGS8. | PMID:25902068 | PLoS genetics |
| 2010 | Medium | ZBRK1 (a KRAB zinc-finger transcriptional regulator) is an interaction partner of ataxin-2, and elevated ZBRK1 levels increase ataxin-2 levels. A ZBRK1/ataxin-2 complex regulates SCA2 gene transcription via ZBRK1-binding sites in the SCA2 promoter. Ataxin-2 thus acts as a co-activator of ZBRK1 to upregulate its own transcription. | PMID:20926453 | Human molecular genetics |
| 2012 | Medium | ETS1 transcription factor binds the ATXN2 promoter at an ETS-binding site and is required for ATXN2 expression. ETS1 overexpression increases endogenous ATXN2 expression; dominant-negative ETS1 or ETS1 shRNA reduces ATXN2-luciferase expression. The second of two possible start codons is confirmed as the functional start codon in ATXN2. | PMID:22914732 | Human molecular genetics |
| 2016 | Medium | C. elegans ATX-2 (ataxin-2 ortholog) regulates centrosome size and microtubule dynamics. ATX-2 forms a complex with SZY-20 in an RNA-independent manner. Depletion of ATX-2 causes embryonic lethality and cytokinesis failure, increases centrosome size and levels of centrosome factors (ZYG-1, SPD-5, γ-Tubulin), and impairs MT growth. ATX-2 influences MT behavior through γ-Tubulin at the centrosome. | PMID:27689799 | PLoS genetics |
| 2016 | Medium | C. elegans ATX-2 regulates cytokinesis by targeting ZEN-4 to the spindle midzone through modulation of PAR-5 levels. Preventing ATX-2 function elevates PAR-5 at mitotic structures (spindle, centrosomes, midbody), reducing ZEN-4-GFP at the spindle midzone. Codepletion of ATX-2 and PAR-5 rescues ZEN-4 localization, placing ATX-2 upstream of PAR-5 in this pathway. | PMID:27559134 | Molecular biology of the cell |
| 2016 | Medium | C. elegans atx-2 acts as an mTOR repressor, regulating cell size and fat content under dietary restriction. ATX-2 functions downstream of AMPK and upstream of ribosomal S6 kinase and TORC1 by direct association with Rab GDP dissociation inhibitor β, which likely regulates RHEB shuttling between GDP- and GTP-bound forms. | PMID:27457958 | Proceedings of the National Academy of Sciences of the United States of America |
| 2000 | Medium | In SCA2 human brains, ataxin-2 forms cytoplasmic (not nuclear) microaggregates. In transgenic mice expressing ataxin-2[Q58], the protein remains cytoplasmic without detectable ubiquitination, despite causing progressive Purkinje cell dendritic arbor loss and Purkinje cell death. Nuclear localization or inclusion body formation of ataxin-2 are not necessary for SCA2 pathogenesis. | PMID:10973246 | Nature genetics |
| 2015 | Medium | FBXW8 (an SCF-type E3 ubiquitin ligase component) co-immunoprecipitates with ATXN2 both in vitro and in vivo, and FBXW8 protein is sequestered into insolubility by expanded ATXN2. PARK2 also co-immunoprecipitates with ATXN2 and FBXW8 and is similarly driven into insolubility by expanded ATXN2. FBXW8 transcript is upregulated by ATXN2 expansion, suggesting FBXW8 mediates degradation of both wildtype and mutant ATXN2. | PMID:25790475 | PloS one |
| 2019 | Medium | ATXN2 selectively regulates Nat8l mRNA (encoding the enzyme responsible for N-acetylaspartate synthesis) in an Atxn2-CAG100 knock-in mouse model, with early and strong downregulation of Nat8l transcript before onset of motor deficits. This is associated with reduced N-acetylaspartate brain metabolites detectable by in vivo MR spectroscopy. | PMID:31376479 | Neurobiology of disease |
| 2021 | Medium | In an Atxn2-CAG100 knock-in mouse spinal cord, cytosolic ATXN2 aggregates sequester TDP-43 and TIA1 from the nucleus. This is accompanied by elevated CASP3, RIPK1, and PQBP1 protein levels, and progressive downregulation of cholesterol biosynthesis enzymes (Dhcr24, Msmo1, Idi1, Hmgcs1), with gas chromatography confirming loss of cholesterol precursor metabolites. | PMID:33577922 | Neurobiology of disease |
| 2017 | Medium | ATXN2 acts as a strong modifier of PINK1 levels. ATXN2 knockout mouse cerebellum and liver show severe decrease in Pink1 expression alongside effects on Opa1 and Ghitm (mitochondrial dynamics regulators). In human neuroblastoma cells, starvation stress induces ATXN2 and PINK1 in parallel, and knockdown of one enhances expression of the other during stress response. | PMID:27597528 | Neurobiology of disease |
| 2022 | Medium | ATXN2 augments translation of TNFRSF1A (TNFR1) by binding to m6A-modified TNFRSF1A mRNA, upregulating TNFR1 protein levels and consequently activating NF-κB and MAPK pathways in esophageal squamous cell carcinoma cells. | PMID:34995801 | Molecular therapy : the journal of the American Society of Gene Therapy |
| 2015 | Medium | Repeat-associated non-AUG (RAN) translation occurs for ATXN2 but is weak compared to AUG-dependent translation, does not increase with longer CAG repeat lengths, and is dependent on ATXN2 sequences downstream of the CAG repeat. RAN translation was detected with CMV but not ATXN2 endogenous promoter constructs. | PMID:26086378 | PloS one |
| 2017 | Medium | Atxn2 knockout mouse cerebellum shows dysregulation of calcium homeostasis pathway genes including downregulation of Rora, Itpr1, Atp2a2, and Inpp5a. ITPR1 protein accumulates in membrane-associated fractions in the SCA2 CAG42 knock-in model but not in knockout. Co-immunoprecipitation showed no association of ITPR1 with either Q42-expanded or wild-type ATXN2, indicating the effect on calcium signaling is indirect. | PMID:26868665 | Cerebellum (London, England) |

## Citations

- PMID:10973246
- PMID:12524342
- PMID:15342467
- PMID:16293225
- PMID:16835262
- PMID:20926453
- PMID:22914732
- PMID:22956915
- PMID:23687048
- PMID:25790475
- PMID:25902068
- PMID:26086378
- PMID:26868665
- PMID:27457958
- PMID:27559134
- PMID:27597528
- PMID:27689799
- PMID:31376479
- PMID:33577922
- PMID:34995801
