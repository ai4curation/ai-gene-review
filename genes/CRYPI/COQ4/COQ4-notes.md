# COQ4 in Cryptosporidium parvum Iowa II

Q5CT19 (cgd1_380) is a 305-residue COQ4-family protein. A PubMed search on 17 December 2026 for `Cryptosporidium AND (COQ4 OR cgd1_380 OR Q5CT19)` returned zero records. The Falcon and Perplexity research providers were unavailable. I checked the ortholog papers and the parasite record directly. All six imported annotations are electronic.

## Catalysis and zinc

Nicoll et al. observed C1 decarboxylation with reconstructed animal COQ4 and found that zinc supported turnover. Pelosi et al. found that human COQ4 complements a decarboxylation defect and binds zinc. Their system provided evidence for a net oxidative transformation in cells. Nicoll et al. resolved the decarboxylation step in vitro. The evidence supports transferring EC 4.1.1.130 to Q5CT19. The subsequent hydroxylation has not been established as a second activity of the parasite protein. Plant COQ4 also restored CoQ production in the corresponding fission yeast deletion strain, extending the evidence for pathway participation outside opisthokonts. [Nicoll et al.](https://pubmed.ncbi.nlm.nih.gov/38425362/) · [Pelosi et al.](https://pubmed.ncbi.nlm.nih.gov/38295803/) · [Plant COQ4 complementation](https://pubmed.ncbi.nlm.nih.gov/24911838/)

Human COQ4 and Q5CT19 share subfamily PTHR12922:SF7. Reading residues 150–166 from the deposited Iowa II sequence (one-based) gives HDILHTAFELNITVESE. H150, D151, H154 and E166 retain the spacing of human H163, D164, H167 and E179. HAMAP rule MF_03111 assigns those four parasite residues as zinc-binding features. Zinc-dependent catalysis is inferred here; the metal stoichiometry of native Q5CT19 is unknown. [Q5CT19 sequence and feature table](COQ4-uniprot.txt) · [PANTHER family review](../../../interpro/panther/PTHR12922/PTHR12922-review.yaml)

## Iowa II pathway context

KEGG assigns COQ4 (cgd1_380) and COQ5 (cgd1_2860) in Iowa II. COQ3 has a gene-name candidate, while COQ2, COQ6 and COQ7 lack specific KEGG orthology assignments. I compared the orthology assignments for the eukaryotic CoQ module (M00128) with the Iowa II gene list and KEGG orthology links on 17 December 2026. [Eukaryotic CoQ module](https://www.kegg.jp/entry/M00128) · [Iowa II pathway](https://www.kegg.jp/pathway/cpv00130) · [Iowa II orthology assignments](https://rest.kegg.jp/link/ko/cpv)

| Enzyme | Iowa II evidence |
| --- | --- |
| COQ2 | No K06125 assignment. cgd3_2460 has a UbiA-family prenyltransferase annotation that leaves its substrate unresolved. [KEGG](https://www.kegg.jp/entry/cpv:cgd3_2460) |
| COQ3 | cgd2_2830 is named coenzyme Q3 methyltransferase. It lacks K00591. cgd8_3290 has a broader UbiG-like description. [cgd2_2830](https://www.kegg.jp/entry/cpv:cgd2_2830) · [cgd8_3290](https://www.kegg.jp/entry/cpv:cgd8_3290) |
| COQ4 and COQ5 | cgd1_380 has K18586 and cgd1_2860 has K06127. These are the two genes on the Iowa II pathway map. [COQ4](https://www.kegg.jp/entry/cpv:cgd1_380) · [COQ5](https://www.kegg.jp/entry/cpv:cgd1_2860) |
| COQ6 and COQ7 | No K06126 or K28034 assignment, respectively. The database omissions leave these steps unresolved. [Iowa II orthology assignments](https://rest.kegg.jp/link/ko/cpv) |
| AOX and NDH2 | cgd3_3120 is named alternative oxidase. cgd7_1900 has K03885, NADH:quinone reductase. [AOX](https://www.kegg.jp/entry/cpv:cgd3_3120) · [NDH2](https://www.kegg.jp/entry/cpv:cgd7_1900) |

Deng et al. describe ubiquinone pathway retention as background. Their experiments placed NDH2 at parasite surface membranes and found both AOX and NDH2 dispensable under the conditions tested. The oxidoreductases provide a biological context for quinone use. Their presence alone cannot establish a coupled mitosomal respiratory chain, pathway flux, or the location of Q5CT19. The COQ5 assignment and candidate COQ3 support participation of Q5CT19 in ubiquinone synthesis, with the specific reaction inferred separately from its conserved active site and ortholog biochemistry. [Deng et al.](https://pubmed.ncbi.nlm.nih.gov/41369256/)

## Location and phylogenetic coverage

The yeast Coq4p study places that ortholog on the matrix face of the mitochondrial inner membrane. Deng et al. describe ubiquinone synthesis as mitosomal pathway context and examine AOX and NDH2. Neither study localizes native Iowa II Q5CT19. Mitosomal import is therefore a prediction, and its membrane association and sidedness remain open. [Yeast localization](https://pubmed.ncbi.nlm.nih.gov/11469793/) · [Iowa II study](https://pubmed.ncbi.nlm.nih.gov/41369256/)

The GO:0005739 usage comment directs mitosomal proteins to GO:0032047. The GO basic ontology (data version 2026-07-26) places mitochondrion and mitosome in separate branches and has no membrane or matrix child of mitosome. Both electronic membrane rows name the wrong organelle in Iowa II. The two Trichomonas reviews also remove mitochondrial assignments on this ground. Their proteins have experimental hydrogenosome locations. For COQ4, the evidence leaves the cellular component open. [GO basic ontology](https://current.geneontology.org/ontology/go-basic.obo) · [Q03184 precedent](../../TRIVA/Q03184/Q03184-ai-review.yaml) · [ALPHA-SCS1 precedent](../../TRIVA/ALPHA-SCS1/ALPHA-SCS1-ai-review.yaml) · [UniRule](https://www.uniprot.org/unirule/UR000375762)

PAINT asserts GO:0120539 and GO:0006744 at the eukaryotic node PTN000308947. The activity has one human seed, and all four process seeds are opisthokonts. The family review proposes pruning the divergent C. briggsae C0HL94 leaf from catalytic propagation. Q5CT19 retains the terminal glutamate lost in that leaf. Both eukaryotic assertions merit assessment if PAINT adds an Iowa II leaf. The mitochondrial IBD at PTN000308948 is on the unikont branch. [PAINT assertions](../../../interpro/panther/PTHR12922/PTHR12922-paint.tsv) · [Family assessment](../../../interpro/panther/PTHR12922/PTHR12922-review.yaml) · [Taxon coverage audit](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)
