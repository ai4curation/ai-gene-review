# CCDC107 source records

Retrieved 2026-12-27.

## UniProt location vocabulary

https://ftp.ebi.ac.uk/pub/databases/GO/goa/external2go/uniprotkb_sl2go

```text
!version date: 2026/08/03 14:18:06
UniProtKB-SubCell:SL-0162 Membrane > GO:membrane ; GO:0016020
```

## Human Protein Atlas

https://www.proteinatlas.org/ENSG00000159884-CCDC107/subcellular

```text
<verification type="reliability">approved</verification>
<summary><![CDATA[Mainly localized to the plasma membrane and cell junctions. In addition localized to the nucleoplasm.]]></summary>
<antibody id="HPA016857" releaseVersion="7.0" releaseDate="2010-11-15" RRID="AB_10669751" clonality="pAb">
<antigenSequence source="HPA">FERVTTLAGAQQELLNMKLWTIHELLQDSKPDKDMEASEPEASRPLPEDFCLKEDEEEVGDSQAWEEPTNWSTETWNLAT</antigenSequence>
<image imageType="selected" description="Immunofluorescent staining of human cell line U-251MG shows localization to nucleoplasm, plasma membrane, cell junctions and cytosol.">
<antibody id="HPA050442" releaseVersion="13.0" releaseDate="2014-11-06" RRID="AB_2681128" clonality="pAb">
<antigenSequence source="HPA">DRANPDLRAHPGNAAHPGSGATEPRRRPPLKDQRERT</antigenSequence>
<image imageType="selected" description="Immunofluorescent staining of human cell line PC-3 shows localization to nucleoplasm and plasma membrane.">
```

The verification element belongs to the gene-level subcellular record. Approved is the reported reliability grade. The two image profiles below were compared directly in U2OS.

HPA016857 | U2OS | nucleoplasm, cytosol

HPA050442 | U2OS | nucleoplasm, plasma membrane

Canonical sequence alignment of the recorded immunogens (1-based):

HPA050442 immunogen: Q8WV48 residues 25–61, in the predicted lumenal/extracellular segment.

HPA016857 immunogen: canonical residues 135–174 and 202–241 with I220V. This matches the isoform-5 deletion of 175–201 and the rs1339374 variant, in the predicted cytoplasmic tail.

## HuRI interaction records in IntAct

https://www.ebi.ac.uk/intact/search?query=Q8WV48

Selected PSI-MITAB columns for the validated pairs assigned to PMID:32296183.

```text
uniprotkb:P01375	uniprotkb:Q8WV48	psi-mi:"MI:1356"(validated two hybrid)	pubmed:32296183|imex:IM-25472	intact:EBI-25268505|imex:IM-25472-160471
uniprotkb:Q15848	uniprotkb:Q8WV48	psi-mi:"MI:1356"(validated two hybrid)	pubmed:32296183|imex:IM-25472	intact:EBI-24643848|imex:IM-25472-145448
uniprotkb:Q14416	uniprotkb:Q8WV48	psi-mi:"MI:1356"(validated two hybrid)	pubmed:32296183|imex:IM-25472	intact:EBI-24714023|imex:IM-25472-151656
uniprotkb:Q8WV48	uniprotkb:Q9H1C4	psi-mi:"MI:1356"(validated two hybrid)	pubmed:32296183|imex:IM-25472	intact:EBI-25286093|imex:IM-25472-162021
uniprotkb:P78383	uniprotkb:Q8WV48	psi-mi:"MI:1356"(validated two hybrid)	pubmed:32296183|imex:IM-25472	intact:EBI-24810745|imex:IM-25472-160192
uniprotkb:Q8WV48	uniprotkb:Q9UHX3	psi-mi:"MI:1356"(validated two hybrid)	pubmed:32296183|imex:IM-25472	intact:EBI-24707605|imex:IM-25472-151086
```

## UniProt reviewed members

https://rest.uniprot.org/uniprotkb/search?query=xref:panther-PTHR37345%20AND%20reviewed:true

```text
Entry	Gene Names (primary)	Organism	Transmembrane
Q8WV48	CCDC107	Homo sapiens (Human)	TRANSMEM 65..85; /note="Helical"; /evidence="ECO:0000255"
Q2NL23	CCDC107	Bos taurus (Bovine)	TRANSMEM 66..86; /note="Helical"; /evidence="ECO:0000255"
Q9DCC3	Ccdc107	Mus musculus (Mouse)	TRANSMEM 65..85; /note="Helical"; /evidence="ECO:0000255"
```

## PANTHER 19.0 reference tree

Release identifiers and subfamilies for PTHR37345.

```text
HUMAN|HGNC=28465|UniProtKB=Q8WV48	PTHR37345:SF1
PANTR|Ensembl=ENSPTRG00000020914.5|UniProtKB=H2QX84	PTHR37345:SF1
GORGO|Ensembl=ENSGGOG00000038271.1|UniProtKB=A0A2I2ZNZ4	PTHR37345:SF1
MACMU|Ensembl=ENSMMUG00000016327.4|UniProtKB=F7GSW6	PTHR37345:SF1
MOUSE|MGI=MGI=1913423|UniProtKB=Q9DCC3	PTHR37345:SF1
RAT|RGD=1560252|UniProtKB=A0A8I6ADG1	PTHR37345:SF1
BOVIN|Ensembl=ENSBTAG00000011413|UniProtKB=Q2NL23	PTHR37345:SF1
PIG|Ensembl=ENSSSCG00000005313.4|UniProtKB=F1SG03	PTHR37345:SF1
HORSE|Ensembl=ENSECAG00000009013.4|UniProtKB=A0A9L0S528	PTHR37345:SF1
FELCA|Ensembl=ENSFCAG00000012740.5|UniProtKB=A0A5F5XHS2	PTHR37345:SF1
CANLF|Ensembl=ENSCAFG00845008499.1|UniProtKB=A0A8I3MY52	PTHR37345:SF1
```
