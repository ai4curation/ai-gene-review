# Human GLOD5

QuickGO returned zero annotations for UniProtKB:A6NK44. The GOA export contains only its header, and the GO-CAM index contains no entry for the accession. The primary literature was searched under GLOD5, A6NK44 and glyoxalase domain-containing protein 5. The Perplexity provider was unavailable.

The human structure is PDB 3ZW5. UniProt maps the resolved chains to residues 34–157. [PDB 3ZW5](https://www.rcsb.org/structure/3ZW5).

Figure 7A tested the commercial GLOD5 reagent. The separate-substrate results are for MBLAC2 and MCEE. The supplier identifies LS-G73380 as human GLOD5. [source: PMID:41628334 "The autonitration of GLO1 (LS Bio #LS-G66158), GLO2 (OriGene #NM_005326), GLOD5 (LS-G73380), HPD (Origene #TP306860), MBLAC2 (LS Bio#LS-G73730), and HAGHL (OriGene #RC200832) was determined by incubating each protein with 100 μM peroxynitrite (50 μM for HAGHL) with or without 30 μM NB001 (100 μM NB001 for HAGHL), a pan-nitrase inhibitor."] [source: PMID:41628334 "We demonstrated that each evaluated member of the VOC superfamily exhibited autonitration and that all these reactions were inhibited by NB001 (Fig. 7A)."] [source: PMID:41628334 "Specifically, MBLAC2 catalyzes the nitration of polymeric immunoglobulin receptor (PIGR), and methylmalonyl CoA epimerase (MCEE) catalyzes the nitration of creatine kinase mitochondrial 1A (CKMT1A) (Fig. 7B) in a NB001-dependent manner."]

GLO1 performs hemithioacetal isomerization. A mitochondrial targeting sequence for GLOD5 has been proposed. [source: PMID:36048613 "Specifically, GLO1 catalyzes the isomerization of the α-oxoaldehyde-GSH hemithioacetal, producing the stable S-acyl conjugates 33."] [source: PMID:36048613 "Though little is known about GLOD5, it is predicted to be localized in the mitochondria due to the presence of a mitochondrial targeting sequence."]

Renal cancer profiling included GLOD5, whereas HPGD was manipulated in Caki-1 cells. [source: PMID:41971124 "(A,B) mRNA expression analysis in the TCGA-KIRC cohort shows significant downregulation of HPGD, PSAT1, GLOD5, and SMIM24 in tumor tissues compared to normal tissues (both paired and unpaired)."] [source: PMID:41971124 "Based on multi-omics findings, HPGD was selected for functional validation and stably overexpressed in Caki-1 cells, followed by Cell Counting Kit-8 (CCK-8), colony formation, wound-healing, and Transwell assays."]

The cervical and lung carcinoma studies provide expression evidence. [source: PMID:42210945 "Mechanistic characterization of LOC494141 and GLOD5 through functional experiments should be conducted in parallel."] [source: PMID:41697586 "Five key genes (TPPP, FAAH, CACNB1, GLOD5, CCNA2) were validated in local LUAD samples."]

The renal exome cohort nominates a candidate. [source: PMID:38868576 "We identified 13 potential novel candidate genes (GLOD5, MEAK7, NHSL2, GPR63, NTN5, TRPM4, ZNF679, GPRC6A, TNS1, IQCA1, TFCP2L1, DEGS1, and RHPN1) in 13 of 102 (13%) families (Fig. 1 and Table S5)."] [source: PMID:38868576 "However, each gene is so far only reported in 1 family."]

The regional CRISPRi test does not establish a GLOD5 protein phenotype. [source: PMID:32936799 "While the sgRNAs targeting the GATA1 promoter decreased cellular proliferation as expected, targeting of the GLOD5 region did not affect proliferation relative to the negative control (S8B Fig)."]

The chromosome X study supplies sequence provenance. [source: PMID:15772651 "We have determined 99.3% of the euchromatic sequence of the X chromosome."]

MitoCoP and MitoCarta3.0 were checked for an independent human localization measurement. [source: PMID:34800366 "We classified >8,000 proteins in mitochondrial preparations of human cells and defined a mitochondrial high-confidence proteome of >1,100 proteins (MitoCoP)."] [source: PMID:33174596 "Beginning with the MitoCarta2.0 inventory, we performed manual review to remove 100 genes and introduce 78 additional genes, arriving at an updated inventory of 1136 human genes."]

HPA010667 stained mitochondria in A-431, U-251MG and U2OS. The Atlas rates this Uncertain and lists RNA as 0.0 for each line. [HPA](https://www.proteinatlas.org/ENSG00000171433-GLOD5/subcellular). In MitoCoP Table S1A row 4573, A6NK44 has the HPA flag, empty identification and MitoCoP fields, and group ID NotID_255. Its absence from the two positive inventories limits corroboration; it does not rule out residency. See the nearby inventory excerpt for sources and columns.

The family tree and leaf assignments use PANTHER 19.0. Join the release node and leaf tables on family and AN identifier to reproduce the leaf subfamily assignments. The PAINT fetch found no node-level assertions; the empty slice records that result for the node-list generator.

The leaf table can be regenerated from the PANTHER 19.0 SQLite release with tab output and column headers.

```sql
SELECT leaf.accession, node.an AS leaf, node.ptn, node.subfamily
FROM leaf JOIN node USING (family, an)
WHERE leaf.family = 'PTHR21366'
ORDER BY CAST(substr(node.an, 3) AS INTEGER), leaf.accession;
```
