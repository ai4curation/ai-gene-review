# Source records for CIMIP4

## Deposited sperm structures

PDBe SIFTS UniProt mappings (9V10 and 8OTZ) and the 9V10 entity list, retrieved 2026-12-26. Chain IDs below are author IDs. PMID:41764189 and PMID:37327785 describe the respective native samples.

9V10 | Mus musculus | Q9D9J2 CIMIP4, author chain Ga (entity 21) | P05214 alpha-tubulin (entity 8), P68372 beta-tubulin (entity 9) | A0JLY1 CFAP210, chains o and p (entity 57).

8OTZ | Bos taurus | UniProtKB:Q32LI7 TEX33 | entity 37 | author chain De | struct_asym_id UH.

The first four rows give distances in ångströms between model atoms, with each author chain and its deposited molecular entity. The cross-section rows give the protofilament prefix, representative chain, mean Cα x and y in ångströms, and entity. The doublet axis runs approximately along z. Author chain series A–M form the 13-protofilament ring. N–W form the open ten-protofilament arc of the B-tubule. The TEX33 contacts TD and TE are on the T protofilament of that arc. The modeled TEX33 segment lies toward the lumen from its tubulin partners (mean x 532.8 Å for Ga versus 552.2 and 553.3 Å for TD and TE, at similar y). Only part of TEX33 is resolved. Reproduce with CIMIP4-bioinformatics/inspect_9v10.py and the deposited 9V10.cif.gz.

    9V10 | Ga (entity 21) LYS206 O | TD (entity 9) ARG320 NH2 | 2.38 Å
    9V10 | Ga (entity 21) THR233 OG1 | TE (entity 8) ASP47 N | 2.46 Å
    9V10 | Ga (entity 21) ARG223 NH1 | p (entity 57) GLU424 OE1 | 2.15 Å
    9V10 | Ga (entity 21) HIS192 NE2 | o (entity 57) GLN139 OE1 | 2.65 Å
    A | AA | 347.5 | 282.1 | entity 8
    B | BB | 304.4 | 250.9 | entity 9
    C | CC | 251.5 | 246.0 | entity 8
    D | DC | 203.1 | 268.2 | entity 8
    E | EA | 172.7 | 313.6 | entity 8
    F | FB | 166.2 | 364.1 | entity 9
    G | GB | 178.1 | 415.4 | entity 9
    H | HB | 212.6 | 457.6 | entity 9
    I | IB | 261.8 | 476.4 | entity 9
    J | JC | 316.2 | 468.6 | entity 8
    K | KA | 353.2 | 430.4 | entity 8
    L | LA | 370.3 | 381.8 | entity 8
    M | MA | 370.7 | 330.5 | entity 8
    N | NA | 362.9 | 490.5 | entity 8
    O | OB | 414.9 | 504.4 | entity 9
    P | PB | 467.0 | 499.0 | entity 9
    Q | QC | 513.6 | 472.6 | entity 8
    R | RC | 545.2 | 431.0 | entity 8
    S | SA | 556.8 | 380.4 | entity 8
    T | TA | 547.7 | 329.5 | entity 8
    U | UA | 518.1 | 285.4 | entity 8
    V | VA | 474.6 | 255.9 | entity 8
    W | WB | 422.1 | 243.1 | entity 9
    CIMIP4 modeled C-alpha atoms: 73
    Mean C-alpha position in x,y | Ga | 532.8, 327.9 Å | entity 21
    Mean C-alpha position in x,y | TD | 552.2, 326.0 Å | entity 9
    Mean C-alpha position in x,y | TE | 553.3, 325.9 Å | entity 8

## UniProt subcellular-location mappings

GO external2go uniprotkb_sl2go, entries used by GO_REF:0000044.

    UniProtKB-SubCell:SL-0007 Acrosome > GO:acrosomal vesicle ; GO:0001669
    UniProtKB-SubCell:SL-0117 Flagellum > GO:motile cilium ; GO:0031514

## PANTHER 19.0

Reference tree PTN, subfamily and leaf identifiers. The last two lines give the speciation ancestor and pairwise aligned-residue counts. The PAINT extraction found 31 tree nodes and no node-level annotations.

    TreeNode(an='AN0', parent=None, children=('AN1', 'AN28'), branch_length=None, event='SPECIATION', taxon='Deuterostomia', long_id='') PTN001588496
    PTN002527602 PTHR31702:SF2 HUMAN|HGNC=28568|UniProtKB=O43247
    PTN001271648 PTHR31702:SF2 PANTR|Ensembl=ENSPTRG00000014321.4|UniProtKB=A0A2J8QPJ9
    PTN001271649 PTHR31702:SF2 MACMU|Ensembl=ENSMMUG00000014986.4|UniProtKB=F6VKL5
    PTN000785009 PTHR31702:SF2 MOUSE|MGI=MGI=1920626|UniProtKB=Q9D9J2
    PTN009126214 PTHR31702:SF2 RAT|RGD=1592508|UniProtKB=A0A8I5Y7Z3
    PTN000785012 PTHR31702:SF2 BOVIN|Ensembl=ENSBTAG00000030652.4|UniProtKB=Q32LI7
    PTN009126215 PTHR31702:SF2 PIG|Ensembl=ENSSSCG00000000132.5|UniProtKB=F1SKL3
    PTN009126216 PTHR31702:SF2 HORSE|Ensembl=ENSECAG00000000330.4|UniProtKB=A0A5F5PXR1
    PTN009126217 PTHR31702:SF2 CANLF|Ensembl=ENSCAFG00845007936.1|UniProtKB=A0A8I3N7E0
    PTN001588502 PTHR31702:SF2 MONDO|Ensembl=ENSMODG00000000725.3|UniProtKB=F6W611
    PTN001271654 PTHR31702:SF2 CHICK|Ensembl=ENSGALG00010014818.1|UniProtKB=A0A8V0YPV4
    PTN009126219 PTHR31702:SF2 ANOCA|Ensembl=ENSACAG00000038745.1|UniProtKB=A0A803TCV8
    PTN009126220 PTHR31702:SF2 XENTR|Gene=tex33|UniProtKB=A0A8J0SJB3
    PTN001271655 PTHR31702:SF2 BRAFL|Gene=LOC118428617|UniProtKB=A0A9J7M8N0
    PTN001588503 PTHR31702:SF2 STRPU|EnsemblGenome=LOC763851|UniProtKB=A0A7M7G1I3
    PTN008638194 PTHR31702:SF2 STRPU|EnsemblGenome=LOC115923533|UniProtKB=A0A7M7NRA7
    O43247 Q9D9J2 PTN000785006 SPECIATION Euarchontoglires AlignmentStats(aligned=261, identical=174, self_length=271, other_length=261, self_regions_missing_in_other=[], other_regions_missing_in_self=[])
    O43247 Q32LI7 PTN000785005 SPECIATION Eutheria AlignmentStats(aligned=266, identical=197, self_length=271, other_length=267, self_regions_missing_in_other=[], other_regions_missing_in_self=[])
