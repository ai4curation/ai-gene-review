# KT2440 amino acid importer at PP_4748–PP_4751

The four consecutive reverse-strand genes PP_4751, PP_4750, PP_4749 and PP_4748 encode a predicted ATP-binding subunit (K02028), two permeases (K02029) and a polar amino acid receptor (K02030), respectively. The orientation and complementary subunit functions support a shared importer. Co-transcription and physical assembly in KT2440 remain untested. [KT2440 locus records](https://rest.kegg.jp/get/ppu:PP_4748+ppu:PP_4749+ppu:PP_4750+ppu:PP_4751)

## Receptor localization

A 33-base upstream extension of the KT2440 coding sequence translates to an 11-residue extension of Q88DS5 and gives a 277-residue protein identical to Pa_12 A0ACN4WU91, which has a SignalP prediction at residues 1–26. On AE015451.1 the ATGs start at 5,405,217 and 5,405,250 on the reverse strand. The shorter translation matches all 266 residues of Q88DS5. The predicted cleavage site on the longer protein aligns immediately before Glu16 of Q88DS5. Its lysine- and arginine-rich extension supplies the N-terminal region of the predicted signal peptide. Which start is used in KT2440 remains unmeasured. The exported binding domain and its adjacent membrane partners support a periplasmic receptor. [KT2440 chromosome](https://www.ncbi.nlm.nih.gov/nuccore/AE015451.1?from=5404415&to=5405252) and [Pa_12 sequence and feature prediction](https://www.uniprot.org/uniprotkb/A0ACN4WU91/entry)

One ARBA00027128 branch assigns extracellular region to Pseudomonadati proteins matching both IPR001638 and PTHR35936. The rule establishes neither release past the outer membrane nor the final location of a transport receptor. [UniProt ARBA00027128](https://rest.uniprot.org/arba/ARBA00027128.json)

QuickGO places GO:0030288 (outer membrane-bounded periplasmic space) under GO:0042597 (periplasmic space) by is_a, and GO:0042597 under GO:0005576 (extracellular region) by part_of. [QuickGO path](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0030288/paths/GO%3A0005576?relations=is_a,part_of)

## Subunit families

KEGG assigns PP_4748 to K02030, the substrate-binding protein of a polar amino acid transport system. K02030 links to transporter family TC 3.A.1.3. [PP_4748 orthology](https://www.kegg.jp/entry/ppu:PP_4748) and [K02030 classification](https://www.kegg.jp/entry/K02030)

PP_4748 carries the YxeM-related PTHR35936:SF19 receptor signature. Both permeases carry IPR010065, the amino acid ABC transporter permease signature. The PP_4749 TreeGrafter node PTN000770159 is a bacterial duplication in the YxeN-related subfamily PTHR30614:SF48. Its GO-slim annotations include amino acid transport, amino acid transmembrane transporter activity and plasma membrane. The sequence classifier assigns both permeases to the TcyL-named PTHR30614:SF0. The PP_4749 graft supports an amino acid substrate class and does not identify cystine. [PANTHER v20 family tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30614)

The reviewed Escherichia coli K-12 homolog TcyL (P0AFT2) carries the same IPR010065 and PTHR30614:SF0 signatures as both KT2440 permeases. Its UniProt location is “Cell inner membrane”. This comparison supports compartment assignment. Ligand identities can differ within the family. [E. coli TcyL](https://www.uniprot.org/uniprotkb/P0AFT2/entry)

## Native fitness data

The table uses all 332 experiment columns in the Borchert et al. KT2440 fitness matrix. The two cysteine conditions used L-cysteine as nitrogen source. The sample descriptions contain no cystine condition. None of the three reviewed genes had a fitness score below −0.53 in the panel. Mutant fitness under these conditions does not identify the transported substrate. [Borchert et al.](https://doi.org/10.1128/msystems.00942-23) and [versioned data](https://github.com/fModules/putida-code/tree/f68ee007573255e9ef2fc63385037a79620d983d/data/raw_data)

```text
PP_4748: 332 scores, range -0.524 to 0.570
  set27IT048 L-Cysteine (N): 0.036
  set27IT049 L-Cysteine (N): -0.198
PP_4749: 332 scores, range -0.409 to 0.384
  set27IT048 L-Cysteine (N): -0.224
  set27IT049 L-Cysteine (N): -0.085
PP_4750: 332 scores, range -0.374 to 0.410
  set27IT048 L-Cysteine (N): -0.006
  set27IT049 L-Cysteine (N): -0.080
PP_4751: 332 scores, range -0.742 to 0.448
  set27IT048 L-Cysteine (N): 0.136
  set27IT049 L-Cysteine (N): 0.120
```

Run `python check_evidence.py` to reproduce the two genome translations and the fitness summary. The script also accepts `--data-dir` with local copies of both published CSVs. [Analysis script](check_evidence.py)
