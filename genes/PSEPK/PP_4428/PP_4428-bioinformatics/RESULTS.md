# Ehu-like ABC importer of KT2440

PP_4428, PP_4427, PP_4426 and PP_4425 occur consecutively on the reverse strand and encode a substrate-binding protein, two permeases and an ATPase, respectively. KEGG assigns the receptor to K02030, the two membrane subunits to K02029 and the ATP-binding subunit to K02028. These assignments describe a polar amino acid transporter family. [KT2440 records](https://rest.kegg.jp/get/ppu:PP_4425+ppu:PP_4426+ppu:PP_4427+ppu:PP_4428)

PP_4428 matches the EhuB receptor signature IPR014337. PP_4427 matches EhuC (IPR014342), and PP_4426 matches EhuD (IPR014341). The more general PANTHER matches name ArtP for the receptor and TcyL for the permeases. The experimentally studied *Sinorhizobium meliloti* Ehu proteins provide a three-subunit comparison. Each membrane subunit aligns better to its corresponding Ehu partner than to the other permease. The receptor matches the protein whose structures contain ectoine and hydroxyectoine. [Jebbar et al.](https://pubmed.ncbi.nlm.nih.gov/15687193/) and [EhuB structures](https://pubmed.ncbi.nlm.nih.gov/17996893/)

Six of 13 EhuB residues within 4 Å of ectoine in 2Q88 are identical in PP_4428, including E48, R112 and E161 (donor numbering). The same 13 positions contact hydroxyectoine in 2Q89. The nonidentical contacts include P156/M, G159/T, T160/V and P199/T. The observed differences limit any prediction of affinity or relative recognition of the hydroxyl group. [Ectoine complex](https://www.rcsb.org/structure/2Q88) and [hydroxyectoine complex](https://www.rcsb.org/structure/2Q89)

Global BLOSUM62 alignments use gap opening −10 and extension −0.5. The denominator counts pairs of residues and excludes gaps. The first six lines identify the full sequences by accession, length and SHA-256. [Reproduce with Biopython](compare_ehu.py)

```text
Q88EM8 218 3d2417fab264dac697df86516c89fc18aaa946f7b104ae35bfe23837edd6a9e6
Q88EM7 218 a7dc9f913ca847c064825f7bc08f86882221d5f0f5cb90aa9894b120a4956d61
Q88EM6 284 3d7d88caaaf99e172e8a2ab010a46df8a86c404e77145541ab035ed66ff32ec0
Q92WC6 220 a4e4e1e49de8775c28ce4acdd05b6ec297c063ff110189865e6d11040df7191f
Q92WC7 219 15b855b58635546f0eac3838be48ae8158280402bf1622efcadc228d2f6090b7
Q92WC8 283 415104208e8d2a63910ce0c023741bdb17727db2adba8e10cd55fc5b1d84456a
PP_4426 (Q88EM8) vs EhuD (Q92WC6): 105 identical of 217 aligned residue pairs, score 555.0.
EhuD 120–122 EAA aligns to PP_4426 121–123 EAV.
PP_4426 (Q88EM8) vs EhuC (Q92WC7): 79 identical of 213 aligned residue pairs, score 306.0.
PP_4427 (Q88EM7) vs EhuD (Q92WC6): 65 identical of 213 aligned residue pairs, score 269.5.
PP_4427 (Q88EM7) vs EhuC (Q92WC7): 105 identical of 216 aligned residue pairs, score 490.5.
PP_4428 (Q88EM6) vs EhuB (Q92WC8): 106 identical of 281 aligned residue pairs, score 452.0.
2Q88 4CS: 6 of 13 donor contact residues identical in PP_4428.
  E48/E, F51/F, Y87/W, A104/A, G105/G, L106/M, F107/Y, R112/R, P156/M, G159/T, T160/V, E161/E, P199/T
2Q89 6CS: 6 of 13 donor contact residues identical in PP_4428.
  E48/E, F51/F, Y87/W, A104/A, G105/G, L106/M, F107/Y, R112/R, P156/M, G159/T, T160/V, E161/E, P199/T
```

The PP_4426 graft PTN001255433 is the Streptomyces coelicolor SCO2830 leaf (Q9RDC1). The PP_4427 graft PTN001255435 is the Streptomyces coelicolor SCO2829 leaf (Q9RDC2). Both are PTHR30614:SF48 leaves with general amino acid terms. Neither identifies a transported KT2440 ligand. The Ehu-specific profiles and the matched subunit set independently favor ectoine. [PANTHER v20](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30614)

## Receptor location

The ARBA00027128 branch matching PP_4428 uses IPR001638, PTHR35936 and the Pseudomonadati lineage to assign extracellular region. QuickGO places GO:0030288 under GO:0042597 by is_a and GO:0042597 under GO:0005576 by part_of. The native export signal spans residues 1–29. The mature solute-binding domain and its association with the two inner-membrane permeases support a periplasmic receptor. Jebbar et al. assign the corresponding periplasmic binding role to the S. meliloti EhuB protein. [UniProt ARBA rule](https://rest.uniprot.org/arba/ARBA00027128.json) · [QuickGO path](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0030288/paths/GO%3A0005576?relations=is_a,part_of) · [Jebbar et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC545623/)

RefSeq assigns GO:0030288 to PP_4428 (WP_010955136.1) and names PP_4425, PP_4426, PP_4427 and PP_4428 as EhuA, EhuD, EhuC and EhuB, respectively. The RefSeq naming evidence lists the same TIGR profiles found in the UniProt records, so the agreement is between sequence annotations. [RefSeq protein assignments](../../../../projects/REFSEQ_GO/results/PSEPK/ncbi_proteins.tsv)

## PP_4426 coupling motif

The type-1 permease EAA motif lies in a cytoplasmic loop implicated in ATPase interaction. The alignment preserves the glutamate and first alanine of the S. meliloti EhuD motif in PP_4426. Val123 occupies the position of the second alanine. PRU00441 flags a feature-propagation criterion in PP_4426 without naming the residue. The comparison identifies a candidate difference and leaves physical coupling to PP_4425 untested. [PROSITE domain documentation](https://prosite.expasy.org/PDOC00364) · [ProRule PRU00441](https://prosite.expasy.org/rule/PRU00441)
