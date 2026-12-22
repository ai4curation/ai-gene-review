# Aedes aegypti KCP2 (AAEL007634, Q1HQF8)

## What the mosquito study measured

GenBank DQ440486 identifies AET-78 as the clone that encodes ABF18519.1, the protein cross-referenced by UniProt Q1HQF8. In Ribeiro et al., the “Supplemental table 2” worksheet, row 666, matches AET-78 to AAEL007634-RA at 100% identity across all 132 residues. Column 109, “2 D gel results (spot) match,” is empty for this clone. The authors' gel experiment used gland homogenates. The signal peptide program called a cleavage site at 16–17, while TMHMM in the same row predicted four membrane-spanning helices. These are computational predictions. The paper establishes the transcript source but leaves extracellular localization of the protein unresolved. [GenBank DQ440486](https://www.ncbi.nlm.nih.gov/nuccore/DQ440486) · [Ribeiro et al., Supplementary Table S2](https://static-content.springer.com/esm/art%3A10.1186%2F1471-2164-8-6/MediaObjects/12864_2006_719_MOESM2_ESM.xls)

## Comparative evidence

The human KRTCAP2 homolog is an integral ER protein. Roboti and High localized it to the ER and showed that its depletion selectively affected glycosylation of protein precursors. Shrimal and colleagues placed KCP2 and DC2 in the STT3A complex and found that they mediate association with the ER protein translocation channel. Removing them leaves a catalytically active complex. This supports an accessory role for the mosquito homolog. The Aedes record predicts four helices. The human alternative start and its reported topology are specific to the mammalian study. [Human KCP2 localization](https://pubmed.ncbi.nlm.nih.gov/22266900/) · [Substrate glycosylation](https://pubmed.ncbi.nlm.nih.gov/22467853/) · [OST-A coupling to the translocon](https://pubmed.ncbi.nlm.nih.gov/28860277/)

## Candidate PAINT request

Both Aedes Q1HQF8 and human Q8N6L1 map to PTHR32001:SF1. The tick Q5Q995 phylogeny traces GO:0006487 to node PTN001278656 at the family root and identifies Q8N6L1 as its experimental seed. The two Aedes GOA records contain no IBA. Ask PAINT to verify the Aedes placement and check for an intervening loss before exporting protein N-linked glycosylation. The human experimental annotations independently support the functional inferences in this review. [UniProt Q1HQF8](https://www.uniprot.org/uniprotkb/Q1HQF8/entry) · [Q5Q995 phylogenetic evidence](../../IXOSC/Q5Q995/Q5Q995-phylo.yaml) · [Human KRTCAP2 GO annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q8N6L1)

## OST module follow-up

The oligosaccharyltransferase complex module names OSTC/DC2 as the OST-A translocon adaptor. It should also record the evidence for KCP2's contribution with DC2, while keeping the evidence for the individual roles distinct. [Shrimal et al., human OST-A experiments](https://pubmed.ncbi.nlm.nih.gov/28860277/)
