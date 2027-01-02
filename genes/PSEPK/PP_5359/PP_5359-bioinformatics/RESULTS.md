# PP_5359 and the assayed E. coli YeiR

A global BLOSUM62 alignment compared P. putida KT2440 PP_5359 (Q88C24, sequence version 1) with E. coli K-12 YeiR (P33030, sequence version 2). Run `python compare_yeir.py` with Biopython. The script uses the gene folder's target sequence and retrieves [P33030 entry version 169](https://rest.uniprot.org/unisave/P33030?versions=169&format=txt). Gap opening costs 10 and extension costs 0.5. Both UniProt records carry the YeiR subfamily PTHR13748:SF46 and IPR051316.

P33030 and Q88C24 share 114 identities in 301 aligned residue pairs (328 and 323 residues, respectively).
P33030 9–17 (GFLGSGKTT) aligns to Q88C24 12–20 (GPLGAGKTT).
P33030 63–66 (CMCC) aligns to Q88C24 68–71 (CLCC).

The first segment is the Walker A nucleotide-binding loop. The second preserves all three cysteines of the donor CXCC motif. The alignment supports transfer of the donor's measured activities. It cannot identify the coordinating atoms, metal occupancy in KT2440, or a recipient protein. [Blaby-Haas et al.](https://pubmed.ncbi.nlm.nih.gov/22511334/)

## Native expression

[Zur-gene-table.csv](Zur-gene-table.csv) contains the header and complete PP_5359 row from the [authors' KT2440 Zur iModulon table](https://github.com/SBRG/modulytics/blob/01af982cb604eef842df4209abe39b033d9067d5/organisms/p_putida/precise321/iModulon_files/19/19_gene_table.csv). The loading of 0.1327592379208874 places PP_5359 in a zinc-associated expression group. It does not measure direct Zur binding, metal occupancy or client loading. [Lim et al.](https://pubmed.ncbi.nlm.nih.gov/35489688/)

[RS-counts.csv](RS-counts.csv) retains the header and complete PP_5359 row from the [authors' ribosome-footprint counts](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv). The three KT2440 glucose cultures yielded 2231, 3805 and 1657 footprints at PP_RS27905. This supports translation of the locus. [Tibocha-Bonilla et al.](https://pubmed.ncbi.nlm.nih.gov/40413180/)

## Cytoplasm comparator

[Ishihama-Table-S2.tsv](Ishihama-Table-S2.tsv) retains the first four columns of the header and the P24203 row from sheet 1 of [Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls). The two parent ions belong to E. coli MC4100 YjiA, a paralog of YeiR in the CobW-related family. They support the family-level inference of a cytoplasmic location. This experiment did not localize PP_5359. [Ishihama et al.](https://pubmed.ncbi.nlm.nih.gov/18304323/)

## PAINT placement and topology

PANTHER 19.0 has no reference leaf for Q88C24. The GOA TreeGrafter WITH node PTN002300950 is AN442, the PA5532/Q9HT42 reference leaf from P. aeruginosa. Its path is AN0 → AN14 → AN432 → AN433 → AN437 → AN439 → AN442. AN14 is the PAINT node PTN000348904. This places the target by its graft, without assigning it a reference leaf or an IBA annotation. E. coli YeiR P33030 lies on the AN432 branch at AN446. The mouse, yeast and zebrafish zinc-chaperone seeds, the two protein-maturation seeds and the YjiA paralog lie on the other daughter branch, AN15. The family PAINT slice has four positive IBDs and no recorded loss. [Family PAINT records](../../../../interpro/panther/PTHR13748/PTHR13748-paint.tsv)

Reproduce the placement with the repository's PANTHER 19.0 release database. `just phylo PSEPK PP_5359` reports no IBA rows and writes no extract. The reference-tree checks use the same release reader:

```python
from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease()
tree = release.tree("PTHR13748")
print(release.locate_accession("Q88C24"))
for node in ("PTN000348904", "PTN002300950"):
    family, an = release.locate_node(node)
    print(family, an, tree.lineage(an), tree.nodes[an].long_id)
for seed in ("UniProtKB:P33030", "UniProtKB:P24203", "MGI:MGI:2385089",
             "SGD:S000005312", "ZFIN:ZDB-GENE-040426-2388"):
    print(seed, tree.lineage(tree.find_leaf(seed)))
```

Q88C24 has no annotated SIGNAL or TRANSMEM feature in entry version 92. The first nucleotide-binding domain starts at residue 6 and contains the conserved Walker A loop. Together these observations are consistent with a soluble enzyme. They provide no direct localization measurement. The sequence comparison script checks the recorded features and both family identifiers. [Q88C24, entry 92](https://rest.uniprot.org/unisave/Q88C24?versions=92&format=txt)

## Zur membership cutoff

The [authors’ gene scatter file](https://github.com/SBRG/modulytics/blob/01af982cb604eef842df4209abe39b033d9067d5/organisms/p_putida/precise321/iModulon_files/19/19_gene_scatter.csv) gives a cutoff of 0.037969861255464546. PP_5359 has a loading of 0.1327592379208874, about 3.50 times the positive cutoff. The [extract](Zur-gene-scatter.csv) preserves the header, cutoff and target row. The ratio measures distance from the membership cutoff and does not estimate binding affinity, direct Zur regulation or the probability of a maturation function. [Lim et al.](https://pubmed.ncbi.nlm.nih.gov/35489688/)
