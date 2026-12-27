# Human ALKBH2

## Reaction and substrate

Human ABH2 directly repairs 1-methyladenine and 3-methylcytosine in DNA using oxygen, ferrous iron and 2-oxoglutarate. The enzyme prefers duplex DNA. ALKBH3 is a distinct human enzyme outside PTHR31573. Its single-strand preference cannot be transferred to ALKBH2. [Duncan et al.](https://pubmed.ncbi.nlm.nih.gov/12486230/) · [Aas et al.](https://pubmed.ncbi.nlm.nih.gov/12594517/) · [Chen et al.](https://pubmed.ncbi.nlm.nih.gov/20714506/)

Yang et al. used manganese in place of ferrous iron to trap the ABH2–DNA complex. His171, Asp173 and His236 coordinate the metal in the structure. Figure 4 captures a flipped 1-methyladenine. The modified cytosine used to tether other complexes was a cross-linking probe. [Yang et al., Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC2587245/)

The GO definition for GO:0051747 reads “Catalysis of the reaction: methyl-dCpdG DNA + H2O = dCpdG DNA + methanol. This reaction is the hydrolytic removal of the methyl group on the 5 position of cytosine in DNA.” The Bian et al. study detects oxidized cytosines after incubation with 5-methylcytosine in vitro. It does not identify methanol or establish the hydrolytic reaction. The physiological contribution of this oxidative side activity is unresolved. [QuickGO](https://www.ebi.ac.uk/QuickGO/term/GO:0051747) · [Bian et al.](https://pubmed.ncbi.nlm.nih.gov/31114894/)

## Nuclear compartments and recruitment

ALKBH2 associates with ribosomal DNA, concentrates in nucleoli and enters the nucleoplasm after extensive alkylation damage. The Human Protein Atlas JSON record for ENSG00000189046 gives the following fields.

{"Gene": "ALKBH2", "Subcellular main location": ["Nucleoplasm"]}

[Li et al.](https://pubmed.ncbi.nlm.nih.gov/23972994/) · [Human Protein Atlas record](https://www.proteinatlas.org/ENSG00000189046.json)

The APIM motif in human ALKBH2 binds the hydrophobic partner-binding pocket in PCNA. The proteins colocalize at replication foci and their association increases during DNA synthesis. Purified enzyme repairs alkylated DNA. Whether PCNA changes catalytic turnover on a given lesion is a separate question. No production GO-CAM activity indexed Q6NS38. [Gilljam et al.](https://pubmed.ncbi.nlm.nih.gov/19736315/) · [Fu et al.](https://pubmed.ncbi.nlm.nih.gov/26408825/)

## Family comparison

The reviewed PTHR31573 export contains human, bovine, mouse and Arabidopsis SF1 proteins. Mouse enzyme assays and plant enzyme and knockout studies independently support direct repair. Human H171, D173 and H236 correspond to columns 244, 246 and 328 of the PANTHER 19.0 alignment, counting from one. The SF4 branch lacks biochemical evidence in the reviewed-member export. Alignment of a metal-binding site alone cannot identify which modified base an enzyme accepts. [Lee et al.](https://pubmed.ncbi.nlm.nih.gov/16174769/) · [Meza et al.](https://pubmed.ncbi.nlm.nih.gov/22532610/)

Manual searches used ALKBH2 and ABH2 with PCNA, rDNA, nucleoplasm, 5-methylcytosine and Arabidopsis. Perplexity was unavailable for automated deep research.

Reactome event compartments were read from the ContentService data/query endpoint for each event in ALKBH2-reactome-compartments.tsv. The three binding events and the three dealkylation events all name nucleoplasm. The PANTHER root has two daughter branches. All three seeds of the repair and oxidative-demethylase gains fall in one daughter, and the plant seed crosses a PANTHER horizontal-transfer node relative to human ALKBH2. The evidence establishes the human functions while leaving the ancestral depth open.
