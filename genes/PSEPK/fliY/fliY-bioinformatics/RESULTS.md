# KT2440 cystine importer comparison

PP_0227, PP_0226 and PP_0225 encode the substrate receptor FliY (K02424), permease SctS (K10009) and ATPase SctC (K10010) on the reverse strand. E. coli YecSC–FliY provides an experimentally characterized comparator. KEGG also assigns the more distant, separately encoded KT2440 protein PP_5157 to the receptor KO. [KT2440 locus](https://rest.kegg.jp/get/ppu:PP_0225+ppu:PP_0226+ppu:PP_0227+ppu:PP_5157)

Global alignments of the complete UniProt sequences gave the following counts. Gapped columns count toward alignment length. [Reproduce the alignments](compare.py)

- Q88RA6.1 / P0AEM9.1: 165 identities in 268 columns (lengths 264, 266)
- Q88CM3.1 / P0AEM9.1: 51 identities in 270 columns (lengths 162, 266)
- Q88RA7.1 / P0AFT2.1: 160 identities in 223 columns (lengths 222, 222)

KT2440 FliY falls in the TcyJ receptor subfamily PTHR35936:SF35 and aligns to the E. coli receptor at 165 of 268 positions. [Native sequence record](https://www.uniprot.org/uniprotkb/Q88RA6/entry)

KT2440 SctS falls in the TcyL permease subfamily PTHR30614:SF0 and aligns to the E. coli permease at 160 of 223 positions. [Native sequence record](https://www.uniprot.org/uniprotkb/Q88RA7/entry)

The two overlapping domains cover residues 39–261 and 39–260 of KT2440 FliY. Its only predicted signal peptide ends at residue 27. The mature chain starts with glycine and has no annotated transmembrane helix. The predicted ligand-binding domain occupies almost all of the processed receptor. Its partner SctS has four predicted membrane segments. [KT2440 FliY sequence](https://www.uniprot.org/uniprotkb/Q88RA6/entry) and [SctS sequence](https://www.uniprot.org/uniprotkb/Q88RA7/entry)

The SctS graft PTN002024099 is an Enterobacteriaceae speciation node in PTHR30614:SF0 with four descendant leaves, including the E. coli TcyL (b1918) leaf PTN000770170. The node lists neutral L-amino acid transport and plasma membrane among its GO-slim terms. The cystine assignment has independent support from the homologous uptake system and the native gene neighborhood. [PANTHER v20 tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30614)

ARBA00027128 includes a branch requiring IPR001638, PTHR35936 and Pseudomonadati. The output is GO:0005576 extracellular region. These conditions can match an exported solute receptor that remains in the bacterial periplasm. [UniProt rule](https://rest.uniprot.org/arba/ARBA00027128.json)
