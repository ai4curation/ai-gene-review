# MRPL50 annotation decisions

## Protein contacts and the clinical variant

In human 7QI4, mL50 makes 48 residue-pair contacts within 4 Å to uL4m and 34 to mL43. Ser115 OG lies 2.61 Å from Asp185 OD2 of uL4m. The remaining protein neighbors within 4 Å are uL15m, mL63 and mL44. No RNA atoms lie within this cutoff of the modeled mL50 chain. [Source](https://www.rcsb.org/structure/7QI4)

The human large-subunit assembly study placed mL50 in the body module. Loss of uL4m prevented recruitment of mL50 while other proteins could assemble into a subcomplex. This experimental dependency agrees with the extensive mL50–uL4m interface in the mature subunit. [Source](https://pubmed.ncbi.nlm.nih.gov/38992089/)

Patient fibroblasts carrying homozygous MRPL50 p.Val112Asp showed reduced mL50 and depletion of several other large-subunit proteins while the small subunit was relatively preserved. In 7QI4 the Val112 backbone oxygen is 2.87 Å from Trp65 NE1 of uL4m. The closest interprotein contact at Val112 is through its backbone. The structure does not measure the effect of the substitution on binding. [Source](https://pubmed.ncbi.nlm.nih.gov/37148394/)

## Limits of the localization and isoform evidence

Human mitochondrial ribosomes associate with the inner membrane through the mL45 region. mL50 packs against uL4m and mL43 within the body of the matrix-facing particle. The inner-membrane annotations describe the site of the associated complex. [Source](https://pubmed.ncbi.nlm.nih.gov/38992089/)

UniProt records replacement of canonical residues 123–158 by a 13-residue alternative C terminus in isoform 2. The resolved human 7QI4 model follows the canonical sequence through Tyr158. MitoCoP groups Q8N5N7 and Q8N5N7-2 together, so that protein group cannot establish separate 39S incorporation for isoform 2. [Source](https://www.uniprot.org/uniprotkb/Q8N5N7/entry)

Human Protein Atlas ICC/IF assigns mitochondria as the main location for MRPL50 and reports cytosol as an additional location. Its cell records show mitochondrial signal in Hep-G2, U2OS and KOLF2.1J, and cytosolic signal in OE19. They do not distinguish splice products. [Source](https://www.proteinatlas.org/ENSG00000136897-MRPL50/subcellular)

The yeast 3J6B model maps mL50 chain 8 to Q02204, encoded by MRPL13. Budding-yeast MRPL50 encodes bL9m (P53724), chain G in the same particle. The MrpL50 named Ynr022c in PMID:12392552 is the bL9m protein. Neither yeast accession is in the PTHR31542 release-19 tree. [Source](https://www.rcsb.org/structure/3J6B)

Quantitative proteomics of twin 2 fibroblasts showed an 80.4% reduction in mL50 abundance relative to healthy controls. Splicing and transcript expression were preserved. Immunoblots in Figure 3a–b showed lower MRPL50, MRPL13, MRPL44, MRPL39 and MRPL9 in both twin 2 and the independent MRPL39 disease control, with comparable MRPS17, MRPS7 and MRPS34. This shared pattern supports a large-subunit defect. It does not identify which interface fails first. [Figures 2–3 and Supplementary Figure S2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10329598/)

In 7QI4 and 6ZM5 the closest atom of wild-type mL50 Val112 to uL4m is its backbone oxygen, 2.87 Å and 2.96 Å from uL4m Trp65 NE1, respectively. The closest Val112 side-chain atom to uL4m is Cβ at 4.88 Å and 4.56 Å. Together these structures locate Val112 at the interface. Neither contains the Asp112 variant. [7QI4](https://www.rcsb.org/structure/7QI4) · [6ZM5](https://www.rcsb.org/structure/6ZM5)

## Patient fibroblasts and matrix localization

The primary study measured selective loss of mL50 and other 39S proteins in patient fibroblasts. “Consistent with a predicted effect on protein stability, we identified an 80.4% reduction in abundance of MRPL50 protein in patient fibroblasts relative to controls and reduced levels of most detected proteins previously shown to be associated with the large subunit of the mitochondrial ribosome (mtLSU), whilst proteins found associated with the small subunit (mtSSU) were unchanged relative to controls (Fig. 2a), suggesting destabilisation of the mtLSU.” [PMID:37148394, Figure 2a](https://pubmed.ncbi.nlm.nih.gov/37148394/). The authors also measured individual subunit proteins by western blot. “Consistent with quantitative proteomics, western blot analysis of patient fibroblasts also showed decreased levels of MRPL50, MRPL13, MRPL44, MRPL39 and MRPL9 whilst the MRPS17, MRPS7 and MRPS34 levels were unchanged relative to control individuals (Fig. 3a, b).” [PMID:37148394, Figure 3](https://pubmed.ncbi.nlm.nih.gov/37148394/).

MitoCarta row 516 assigns Q8N5N7 to the matrix. MitoCoP group 8174 has ambiguous extraction and four valid carbonate and sonication ratios each. Four accepted 39S annotations entail the matrix through the mitochondrial ribosome. [Primary inventory rows](MRPL50-bioinformatics/inventories.tsv) · [QuickGO relationships](MRPL50-bioinformatics/matrix_location.tsv)
