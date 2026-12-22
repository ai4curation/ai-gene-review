# KBTBD13 and KLHL42 family evidence

Current Swiss-Prot and InterPro place human KBTBD13 (C9JR72) in PTHR46375:SF3 and human KLHL42 (Q9P2K6) in PTHR46375:SF4. Both human records identify a CUL3-associated adaptor. The best-characterized substrate of the KLHL42 complex in dividing cells is katanin p60. KBTBD13 also binds skeletal-muscle thin filaments. [KBTBD13](https://www.uniprot.org/uniprotkb/C9JR72/entry) [KLHL42](https://www.uniprot.org/uniprotkb/Q9P2K6/entry) [Muscle study](https://www.jci.org/articles/view/124000) [Katanin study](https://pubmed.ncbi.nlm.nih.gov/19261606/)

## PAINT and release 19.0

The release 19.0 PTHR46375 tree has 44 leaves from 21 species. Human KBTBD13 is leaf PTN002521106 in SF3. Its two inherited muscle-process annotations derive from PTN000697629, the amniote ancestor of 12 members. Both experimentally annotated seeds (human and mouse) are on the mammalian branch. The other daughter contains two saurian sequences. [KBTBD13 tree placement](../../../genes/human/KBTBD13/KBTBD13-phylo.yaml)

The four KLHL42 assertions are in the PAINT table for current PTHR46375. Their node, PTN002915601, belongs to PTHR45972 in release 19.0. Human KLHL42 is leaf PTN002521048 in PTHR45972:SF2; the node covers 15 bony vertebrates. Human Q9P2K6 supplies the experimental seed for each assertion. The KLHL42 gene projection locates this source node and identifies the branch covered by its evidence. [KLHL42 tree placement](../../../genes/human/KLHL42/KLHL42-phylo.yaml)

## Vertebrate evidence

The release tree contains 23 SF3, 16 SF4, three SF5 and two SF6 leaves. Only the two SF3 muscle assertions are placed on this tree. The current human SF4 representative is placed on another tree in the release alignment. [Source](https://www.pantherdb.org/panther/family.do?clsAccession=PTHR46375)

The 15 leaves below release node PTN002915601 include human Q9P2K6, mouse Q8BFQ9, chicken F1P5X6, medaka H2MPP3, zebrafish A0A2R8QC39 and spotted gar W5NJ94. Current UniProt places Q9P2K6, Q8BFQ9, F1P5X6 and H2MPP3 in PTHR46375:SF4, A0A2R8QC39 in PTHR46375:SF3, and W5NJ94 in PTHR45972:SF2. The studied zebrafish klhl42 (A4IGE1) belongs to current SF4 but is outside this release node. [Source](https://www.pantherdb.org/panther/family.do?clsAccession=PTHR46375)

Mouse Kbtbd13 and chicken KBTBD13 share 384 of 436 and 278 of 437 aligned positions, respectively, with human KBTBD13. Mouse retains Arg at human position 408. Chicken and green anole have Lys at the corresponding alignment column 422. All three retain Cys at the position corresponding to human Cys367. The human R408C experiment tested a disease substitution. It does not establish an invariant Arg requirement for filament binding. [Source](https://pubmed.ncbi.nlm.nih.gov/31671076/)

Zebrafish SF5 includes kbtbd13a (A0A8M1PS76) and kbtbd13b (X1WCK8). The myofibril and Z-disc IDAs from the de Winter study belong to kbtbd13a. The accession-level search returned no experimental GO annotation on kbtbd13b. Both copies retain Arg at the position aligning to human Arg408. [Source](https://pubmed.ncbi.nlm.nih.gov/31671076/)

The two SF6 leaves are medaka H2LJG7 and zebrafish release accession A0A8M9Q942. H2LJG7 has His at the position corresponding to human Arg408. UniProt marks A0A8M9Q942 as deleted for sequence redundancy. The accession-level GO search supplied no experimental function for these two release records. [Source](https://www.pantherdb.org/panther/family.do?clsAccession=PTHR46375)

Zebrafish klhl42 (A4IGE1, formerly klhdc5) has three experimental process annotations from the endocrine-pancreas screen of O’Hare and colleagues. The study associated klhdc5 depletion with altered larval glucose control. These experiments do not measure recognition or turnover of katanin. [Source](https://pubmed.ncbi.nlm.nih.gov/26963759/)

The human and mouse muscle-process donors are both from PMID:31671076. In that paper, mouse knockout reduced maximal tetanic tension but left relaxation kinetics comparable to wild type. R408C knock-in slowed relaxation while preserving maximal tetanic tension. In humans, patient fibers and isolated myofibrils showed lower force and slower relaxation. [Source](https://pubmed.ncbi.nlm.nih.gov/31671076/)
