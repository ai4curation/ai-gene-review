# KT2440 and E. coli bL12

KT2440 bL12 (P0A157, 121 residues) and E. coli K-12 bL12 (P0A7K2, 121 residues) share 77 identities over 118 aligned residue pairs. The global alignment uses BLOSUM62 and gap opening and extension scores of −10 and −0.5. Run `python genes/PSEPK/rplL/rplL-bioinformatics/compare_bl12.py` to reproduce it. [KT2440 sequence](https://www.uniprot.org/uniprotkb/P0A157/entry) · [E. coli K-12 sequence, entry version 165](https://rest.uniprot.org/unisave/P0A7K2?format=txt&versions=165)

```text
target            0 MSLTNEQIIEAIGQKTVLEVVELIKAMEETFGVTAAVA---AAGPAAAAAVVEEQTEFNV
                  0 ||.|..|||||.....|..|||||.||||.|||.||.|---||||..||---||.|||.|
query             0 MSITKDQIIEAVAAMSVMDVVELISAMEEKFGVSAAAAVAVAAGPVEAA---EEKTEFDV

target           57 VLVEAGDKKVNVIKAVRELTGLGLKEAKEKVDGAPQVVAEGVSKEAAEDAKKKLEEAGAK
                 60 .|..||..||.||||||..|||||||||..|..||....|||||..||..||.||||||.
query            57 ILKAAGANKVAVIKAVRGATGLGLKEAKDLVESAPAALKEGVSKDDAEALKKALEEAGAE

target          117 VELK 121
                120 ||.| 124
query           117 VEVK 121
```

## Factor-binding surface

KT2440 retains six of the seven E. coli factor-interface residues highlighted by the NMR study. E. coli mature-chain Ala67 corresponds to Asn68 in the KT2440 UniProt sequence. The paper uses mature-chain numbering. Both precursor sequences have an initiator methionine preceding the mature chain. The PAO1 bL12 sequence at the TreeGrafter leaf was aligned to the same E. coli coordinate axis.

“This region includes three strictly conserved residues, K70, L80, and E82, and a set of highly conserved residues, including V66, A67, V68 and G79.” [PMID 17070545](https://pubmed.ncbi.nlm.nih.gov/17070545/) · [PAO1 sequence, version 133](https://rest.uniprot.org/unisave/Q9HWC8?format=txt&versions=133)

```text
Mature EC site	P0A7K2	P0A157	Q9HWC8
V66	V67	V67	V68
A67	A68	N68	N69
V68	V69	V69	V70
K70	K71	K71	K72
G79	G80	G80	G81
L80	L81	L81	L82
E82	E83	E83	E84
```
