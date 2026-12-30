# Human OGFOD3

## Predicted oxygenase chemistry

The canonical protein retains the predicted iron and 2-oxoglutarate sites. The alternative C terminus replaces two of those positions. Protein-specific ascorbate binding and the oxidized substrate remain open.

[PMID:35852137](https://pubmed.ncbi.nlm.nih.gov/35852137/) “Few studies have focused on OGFOD2 and OGFOD3 (C17orf101) and their functions are unknown.”

## Membrane precursor and released protein

The original HDA paper describes membrane fractionation in YTS cells. In HEK293 cells, endogenous OGFOD3 enters the medium and its release depends on SPPL3. The study does not assign a cleavage position or extracellular enzyme activity.

[PMID:19946888](https://pubmed.ncbi.nlm.nih.gov/19946888/) “The present study was initiated to define the composition of the membrane proteome of the Natural Killer (NK) like cell line YTS.”

[PMID:19946888](https://pubmed.ncbi.nlm.nih.gov/19946888/) “Mass spectrometric analysis identified 1843 proteins with high confidence scores.”

[PMID:25827571](https://pubmed.ncbi.nlm.nih.gov/25827571/) “In order to validate selected type II substrate candidates, we next analyzed protein levels of selected candidate substrates in TCA-precipitated conditioned supernatants and whole-cell lysates of HEK293 cells.”

[PMID:25827571](https://pubmed.ncbi.nlm.nih.gov/25827571/) “Transfection with candidate substrate-specific siRNA pools strongly reduced signals for secreted and cellular proteins demonstrating that the antibodies used are specific.”

[PMID:25827571](https://pubmed.ncbi.nlm.nih.gov/25827571/) “In control cells ( Fig. 2 and supplemental Fig. S2 , − Dox) we observed constitutive secretion of endogenous XylT2 ( Fig. 2 A ), HS6ST2 ( Fig. 2 B ), HS6ST1 ( Fig. 2 C ), β3GalT6 ( Fig. 2 D ), Sgk196 ( Fig. 2 E ), EXTL3 ( Fig. 2 F ) and OGFOD3 ( supplemental Fig. S2 ).”

[PMID:25827571](https://pubmed.ncbi.nlm.nih.gov/25827571/) “Indeed, in supernatants of cells with reduced endogenous SPPL3 expression, we observed a reduced secretion for most of the candidate substrates tested (HS6ST2 ( Fig. 2 B), HS6ST1 ( Fig. 2 C ), β3GalT6 ( Fig. 2 D ), Sgk196 ( Fig. 2 E ), EXTL3 ( Fig. 2 F ) and OGFOD3 ( supplemental Fig. S2 )).”

## Organelle evidence

The mouse C3H study tested ectopic Ogfod3 with N- and C-terminal V5 tags. The nuclear-envelope fraction result and the imaging experiment resolve different questions. The latter gives no selective enrichment over adjacent ER. Native human ER residence remains open.

[PMID:37433644](https://pubmed.ncbi.nlm.nih.gov/37433644/) “For this analysis, we analyzed membrane fractions isolated from C3H10T1/2 murine mesenchymal stem cells (designated “C3H” cells below), a model for human diseases linked to the NE (Worman et al, 2010).”

[PMID:37433644](https://pubmed.ncbi.nlm.nih.gov/37433644/) “The remaining genes were cloned from a cDNA library constructed from the C3H cells.”

[PMID:37433644](https://pubmed.ncbi.nlm.nih.gov/37433644/) “Proteins listed in Table 1 were tagged with a V5 epitope and transiently expressed in C3H cells using a lentiviral vector (see Fig S2).”

[PMID:37433644](https://pubmed.ncbi.nlm.nih.gov/37433644/) “The work also analyzed versions of Tmem53, Gpat4, Zdhhc6, Hsd11b1, Ogfod3, and Tmem161a with an N-terminal V5 epitope tag (not shown), in addition to the diagrammed constructs with a C-terminal tag.”

[PMID:37433644](https://pubmed.ncbi.nlm.nih.gov/37433644/) “By contrast, the peripheral ER marker Sec61β appeared to be less concentrated at the NE than the adjacent ER (NE/ER, ∼0.8) as observed previously (Cheng et al, 2019), as were some of the candidates tested (Ogfod3, Pigb).”

## Glioblastoma phenotype

The GO terms were selection criteria. The two shRNAs provide an independent phenotype, while the MTT assay leaves the enzyme substrate and mitochondrial mechanism open.

[PMID:43211528](https://pubmed.ncbi.nlm.nih.gov/43211528/) “We used a Gene Ontology-guided screening strategy based on iron ion binding (GO:0005506) and L-ascorbic acid binding (GO:0031418), followed by differential-expression and survival screening.”

[PMID:43211528](https://pubmed.ncbi.nlm.nih.gov/43211528/) “Initial loss-of-function experiments using two independent OGFOD3-targeting shRNAs in Pt#3 patient-derived GBM cells reduced OGFOD3 expression and attenuated MTT-based metabolic activity over 72 h.”

## Source checks

HPA052099 stained the nucleoplasm in A-431 cells. The same antibody gave no staining in U-251MG or U2OS despite similar RNA levels. This Approved observation has no independent antibody support and conflicts with the membrane evidence for the precursor. No nucleoplasm assignment follows. [HPA panel and external mappings](OGFOD3-source-records.md)

QuickGO has five original records and no extensions. The production GO-CAM index has no Q6PK18 activity. The [PANTHER alignment analysis](../../../interpro/panther/PTHR14650/PTHR14650-bioinformatics/RESULTS.md) reports all 28 sequences.

On 2026-12-30, QuickGO marked GO:0005615 (extracellular space) obsolete and listed GO:0005576 (extracellular region) as its `replaced_by` term because both represent the same concept. The GO label cache in `cache/go/terms.csv` still lists the older label. GO:0005576 therefore applies to the released OGFOD3 recovered in conditioned medium. [QuickGO term record and replacement](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0005615/complete)

Exact-term queries on that date returned zero GO:0005615 annotations for either shed membrane enzyme. GO:0005576 returned three rows for XYLT2 (Q9H1B5), including IDA, and two for MGAT5 (Q09328), including EXP. [XYLT2 and MGAT5, GO:0005615](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=Q9H1B5%2CQ09328&goId=GO%3A0005615&goUsage=exact) · [XYLT2 and MGAT5, GO:0005576](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=Q9H1B5%2CQ09328&goId=GO%3A0005576&goUsage=exact)
