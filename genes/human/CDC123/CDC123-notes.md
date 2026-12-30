# CDC123 evidence notes

The human CDC123–eIF2γ domain-3 crystal structure directly identifies the client and distinguishes the ATP-bound state from the assembled translation-initiation factor. In 8PHD, ATP phosphate oxygens, CDC123 Asp246 and Asn248 coordinate the same Mg ion. The thermal shift experiment discriminated ATP from ADP (PMID:37507029). No ATP hydrolysis or covalent ligation reaction is inferred from nucleotide binding.

The stepwise assembly study assigns CDC123 a transient chaperone role. Binding to eIF2γ prepares it for association with α and β. Binding of α releases the chaperone; the study distinguishes the assembly intermediate from a functional heterotrimer (PMID:35031321). Patient-derived human cells with a mutation in EIF2S3 provide separate evidence that disrupting the γ interface impairs CDC123-mediated assembly (PMID:31836389). The mature eIF2 machinery is covered by the existing translation-initiation module.

The Human Protein Atlas records an additional cytosolic signal alongside nucleoplasmic and Golgi signals. The original high-throughput imaging paper (PMID:10942595) is abstract-only in the repository. Its abstract describes a localization survey but does not resolve the CDC123 image. The reviewed human Swiss-Prot cytoplasm assignment is by similarity to rat. Localization alone does not establish the compartment where CDC123 folds the human γ subunit.

The two human eIF2γ interaction rows for PMID:37507029 come independently from UniProt and IntAct (QuickGO O75794!387261465 and O75794!387261466). The IntAct row with P20459 is a separate cross-species interaction. Preserve all three source records.

Erb and Young-Baird independently assayed ATP hydrolysis by purified rat CDC123 and the A109V mutant (PMID:41461316, Figure 4). The mutant increased spontaneous hydrolysis while impairing eIF2 assembly. The human ATP-binding measurement and this rat hydrolysis assay support different evidence codes. A proposed human ATP hydrolysis annotation is an orthology inference, with the rat protein Q62834 retained as donor. The step at which hydrolysis couples to productive human assembly remains open.

## Ontology and comparator checks

The human production GO-CAM index contains no O75794 activity. Q62834 is the rat ortholog and Q05791 the budding yeast ortholog.

GO:0005829 falls under GO:0005737. Exact QuickGO rows for human, rat and budding yeast CDC123 respectively: 0, 0, 0.

GO:0016887 falls under GO:0016787. Exact QuickGO rows for human, rat and budding yeast CDC123 respectively: 0, 0, 0.

## Human localization and nucleotide turnover

HPA v26 reports nucleoplasm and Golgi as main signals and cytosol as additional. All three came from one polyclonal antibody, HPA037830, in A-431, U-251MG and U2OS. Replication across those lines leaves antibody specificity shared. The subcellular record lists standard ICC/IF validation, with no independent antibody or orthogonal localization test for these two main calls. The nuclear and Golgi signals remain observations pending independent confirmation. The cytosol proposal combines the HPA signal with a broader cytoplasm assignment and does not identify where CDC123 assembles eIF2. The versioned HPA record and gene-specific excerpts are retained; GO_REF:0000052 identifies the immunofluorescence annotation method.

Exact QuickGO comparators (human O75794, rat Q62834, yeast Q05791, respectively) returned 0, 0, 0 for GO:0005654 and 0, 0, 0 for GO:0005794. The structural coordinates in 8PHD come from the human crystal structure. PMID:41461316 presents an AlphaFold2/AlphaFill model of the rat monomer in addition to the rat ATPase measurements.
