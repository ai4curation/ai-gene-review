# PfThiD in the pyrimidine branch of thiamine synthesis

UniProtKB Q8I3Q5 identifies the chromosome 5 locus PF3D7_0520500 in the 3D7 proteome. Nine QuickGO rows were present on 2026-12-26, including four IBAs. [UniProt record](ThiD-uniprot.txt) · [QuickGO rows](ThiD-goa.tsv)

## The two substrates

Wrenger et al. identify PfThiD as the HMP/HMP-P kinase. The recombinant enzyme's reported apparent Km of 12 µM is for free HMP. The 68 µM value belongs to PfThiM. The cached abstract identifies the parasite species but gives neither an HMP-P kinetic value nor the isolate, expression host or exact boundaries of the PfThiD construct. [PMID:16497163](https://pubmed.ncbi.nlm.nih.gov/16497163/)

> In contrast, bacteria, fungi, plants and, as reported here, Plasmodium falciparum, possess a vitamin B1 biosynthesis pathway. The plasmodial pathway identified consists of the three vitamin B1 biosynthetic enzymes 5-(2-hydroxy-ethyl)-4-methylthiazole (THZ) kinase (ThiM), 4-amino-5-hydroxymethyl-2-methylpyrimidine (HMP)/HMP-P kinase (ThiD) and thiamine phosphate synthase (ThiE). Recombinant PfThiM and PfThiD proteins were biochemically characterised, revealing K(m)app values of 68 microM for THZ and 12 microM for HMP.

The yeast orthologs Thi20 and Thi21 have experimental support for both phosphorylation steps. [PMID:15614489](https://pubmed.ncbi.nlm.nih.gov/15614489/)

> Two redundant genes, THI20 and THI21, of Saccharomyces cerevisiae encode a 2-methyl-4-amino-5-hydroxymethylpyrimidine monophosphate (HMP-P) kinase required for thiamin biosynthesis. Using functional complementation analysis with an Escherichia coli mutant strain and a defined biochemical system containing partially purified proteins for the reconstitution of thiamin monophosphate synthesis, we demonstrate that both Thi20p and Thi21p proteins also have HMP kinase activity.

## The four PAINT annotations

PANTHER 19.0 places PfThiD at PTN001074491 in PTHR20858:SF17. All four IBAs descend from PTN000466159. Yeast and bacterial donors bracket the root for the kinase and cytosol terms. The negated cytosol annotation starts on the land-plant branch PTN001074493. The PfThiD lineage avoids that branch. Cytosol is supported by inference; a Europe PMC search for PfThiD or falciparum hydroxymethylpyrimidine kinase with localization terms found no direct parasite localization study. [Recipient tree and alignment](ThiD-phylo.yaml) · [PAINT rows](../../../interpro/panther/PTHR20858/PTHR20858-paint.tsv) · [Donor identifiers and references in the propagation reviews](ThiD-ai-review.yaml)

The existing family review flags yeast Thi22 for pruning. Its thiamine biosynthesis seed is expression-based. The parasite enzyme has independent functional evidence, and the yeast Thi22 exception applies to a different leaf. Retain the four transfers to PfThiD. [Family review](../../../interpro/panther/PTHR20858/PTHR20858-review.yaml)

## GeneDB sequence-similarity evidence

Both ISS rows cite the chromosome sequence study and omit a sequence donor. The study covers chromosome 5. The specific activity evidence comes from the recombinant PfThiD assay above. [PMID:12368867](https://pubmed.ncbi.nlm.nih.gov/12368867/)

> Here we report the sequence of chromosomes 1, 3-9 and 13 of P. falciparum clone 3D7--these chromosomes account for approximately 55% of the total genome.
