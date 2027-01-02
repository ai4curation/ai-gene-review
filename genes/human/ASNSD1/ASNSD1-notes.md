# ASNSD1 notes

- Dark protein. The only phenotype is [source: PMID:32638637 "Mice with an inactivating mutation in the gene encoding asparagine synthetase domain containing 1 (ASNSD1) develop a progressive degenerative myopathy that results in severe sarcopenia and myosteatosis."]. No muscle process is annotated, because it is necessity evidence with no mechanism.
- The affinage narrative is mostly about ASDURF, the uORF microprotein (PAQosome subunit; PMID:31738558, PMID:38176414). It is a different gene product, and its PAQosome/chaperone grounding is not applied to Q9NWL6.
- 24 PDZ-screen protein-binding rows (PMID:36115835, PMID:30126976) are changed (MODIFY) to GO:0030165 PDZ domain binding, as for NRXN3 from the same screen. All 22 unique partners are PDZ proteins, and the ASNSD1 C-terminus ends ...IEKETKL, a class I PBM. The one BioPlex AP-MS row (PDZK1) is removed. Q86UT5 is listed under its current HGNC symbol NHERF4 (formerly PDZD3).
- The MF ND row is removed (superseded by PDZ domain binding); the CC and BP ND rows are accepted. The core function is the PBM/PDZ binding, with the catalytic question kept in a WHOLLY_DARK gap.
- The liver-fibrosis NS3TP1 studies (PMID:37274069, PMID:36983568) are not cached and not used.
- ASDURF has its own review at genes/human/ASDURF/.

## ND re-check (2027-01-01)

- PubMed searched 2027-01-01 through E-utilities: (ASNSD1), All Fields: 16 hits; the gene-specific ones are the mouse myopathy phenotype (PMID:32638637), the upstream-ORF product ASDURF (PMID:31738558, PMID:40058972) and association studies. The Affinage record for this gene is cached beside this file as the literature narrative.
- No paper identifies a cellular component or biological process of the ASNSD1 protein itself. The CC and BP ND rows stay ACCEPT, now with nd_case TRUE_GAP, matching the WHOLLY_DARK knowledge gap.
