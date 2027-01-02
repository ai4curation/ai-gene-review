# CBS 138 Trm6 and Trm61 source records

The UniSave URLs identify the versions used for both CBS 138 proteins.

## Q6FNP9

[UniProtKB entry version 104](https://rest.uniprot.org/unisave/Q6FNP9?format=txt&versions=104)

```text
ID   TRM6_CANGA              Reviewed;         473 AA.
AC   Q6FNP9;
DT   31-OCT-2006, integrated into UniProtKB/Swiss-Prot.
DT   19-JUL-2004, sequence version 1.
DT   04-NOV-2026, entry version 104.
DE   RecName: Full=tRNA (adenine(58)-N(1))-methyltransferase non-catalytic subunit TRM6;
DE   AltName: Full=tRNA(m1A58)-methyltransferase subunit TRM6;
DE            Short=tRNA(m1A58)MTase subunit TRM6;
GN   Name=TRM6; OrderedLocusNames=CAGL0J10010g;
OS   Candida glabrata (strain ATCC 2001 / BCRC 20586 / JCM 3761 / NBRC 0622 /
OS   NRRL Y-65 / CBS 138) (Yeast) (Nakaseomyces glabratus).
```

```text
CC   -!- FUNCTION: Substrate-binding subunit of tRNA (adenine-N(1)-)-
CC       methyltransferase, which catalyzes the formation of N(1)-methyladenine
CC       at position 58 (m1A58) in initiator methionyl-tRNA.
CC       {ECO:0000250|UniProtKB:P41814}.
CC   -!- SUBUNIT: Heterotetramer; composed of two copies of TRM6 and two copies
CC       of TRM61. {ECO:0000250|UniProtKB:P41814}.
CC   -!- SUBCELLULAR LOCATION: Nucleus {ECO:0000250|UniProtKB:P41814}.
CC   -!- SIMILARITY: Belongs to the TRM6/GCD10 family. {ECO:0000305}.
```

```text
DR   PANTHER; PTHR12945; TRANSLATION INITIATION FACTOR EIF3-RELATED; 1.
DR   PANTHER; PTHR12945:SF0; TRNA (ADENINE(58)-N(1))-METHYLTRANSFERASE NON-CATALYTIC SUBUNIT TRM6; 1.
```

```text
DR   InterPro; IPR017423; TRM6.
```

## Q6FL77

[UniProtKB entry version 114](https://rest.uniprot.org/unisave/Q6FL77?format=txt&versions=114)

```text
ID   TRM61_CANGA             Reviewed;         374 AA.
AC   Q6FL77;
DT   31-OCT-2006, integrated into UniProtKB/Swiss-Prot.
DT   19-JUL-2004, sequence version 1.
DT   04-NOV-2026, entry version 114.
DE   RecName: Full=tRNA (adenine(58)-N(1))-methyltransferase catalytic subunit TRM61;
DE            EC=2.1.1.220;
DE   AltName: Full=tRNA(m1A58)-methyltransferase subunit TRM61;
DE            Short=tRNA(m1A58)MTase subunit TRM61;
GN   Name=TRM61; OrderedLocusNames=CAGL0L05566g;
OS   Candida glabrata (strain ATCC 2001 / BCRC 20586 / JCM 3761 / NBRC 0622 /
OS   NRRL Y-65 / CBS 138) (Yeast) (Nakaseomyces glabratus).
```

```text
CC   -!- FUNCTION: Catalytic subunit of tRNA (adenine-N(1)-)-methyltransferase,
CC       which catalyzes the formation of N(1)-methyladenine at position 58
CC       (m1A58) in initiator methionyl-tRNA. {ECO:0000250|UniProtKB:P46959}.
CC   -!- CATALYTIC ACTIVITY:
CC       Reaction=adenosine(58) in tRNA + S-adenosyl-L-methionine = N(1)-
CC         methyladenosine(58) in tRNA + S-adenosyl-L-homocysteine + H(+);
CC         Xref=Rhea:RHEA:43152, Rhea:RHEA-COMP:10365, Rhea:RHEA-COMP:10366,
CC         ChEBI:CHEBI:15378, ChEBI:CHEBI:57856, ChEBI:CHEBI:59789,
CC         ChEBI:CHEBI:74411, ChEBI:CHEBI:74491; EC=2.1.1.220;
CC         Evidence={ECO:0000255|PROSITE-ProRule:PRU00952};
CC   -!- SUBUNIT: Heterotetramer; composed of two copies of TRM6 and two copies
CC       of TRM61. {ECO:0000250|UniProtKB:P46959}.
CC   -!- SUBCELLULAR LOCATION: Nucleus {ECO:0000250|UniProtKB:P46959}.
CC   -!- SIMILARITY: Belongs to the class I-like SAM-binding methyltransferase
CC       superfamily. TRM61 family. {ECO:0000255|PROSITE-ProRule:PRU00952}.
```

```text
DR   PANTHER; PTHR12133; TRNA (ADENINE(58)-N(1))-METHYLTRANSFERASE; 1.
DR   PANTHER; PTHR12133:SF2; TRNA (ADENINE(58)-N(1))-METHYLTRANSFERASE CATALYTIC SUBUNIT TRMT61A; 1.
```

```text
DR   InterPro; IPR029063; SAM-dependent_MTases_sf.
DR   InterPro; IPR049470; TRM61_C.
DR   InterPro; IPR014816; tRNA_MeTrfase_Gcd14.
```

## Orthology

[CGD CBS 138 to S. cerevisiae orthologs](https://www.candidagenome.org/download/homology/orthologs/C_glabrata_CBS138_S_cerevisiae_by_CGOB/C_glabrata_CBS138_S_cerevisiae_orthologs.txt)

```text
# File name: C_glabrata_CBS138_S_cerevisiae_orthologs.txt
# Organism: Candida glabrata CBS138
# Genome version: s05-m03-r42
# Date created: Tue Oct 14 10:57:02 2025
CAGL0L05566g		CAL0135342	YJL125C	GCD14	S000003661
CAGL0J10010g		CAL0133494	YNL062C	GCD10	S000005006
```

## Literature search

A Europe PMC search on 1 January 2027 returned no records for either CBS 138 locus or protein accession, or for the species and complex names in titles and abstracts.

```text
((TITLE_ABS:"Candida glabrata" OR TITLE_ABS:"Nakaseomyces glabratus") AND (TITLE_ABS:TRM61 OR TITLE_ABS:TRM6 OR TITLE_ABS:"m1A58" OR TITLE_ABS:GCD14 OR TITLE_ABS:GCD10)) OR Q6FNP9 OR Q6FL77 OR CAGL0L05566g OR CAGL0J10010g
```
