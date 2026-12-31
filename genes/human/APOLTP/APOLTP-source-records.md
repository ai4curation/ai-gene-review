# Source records for human APOLTP

## Human Protein Atlas

Selected XML elements from the [version 26 entry for ENSG00000188897](https://v26.proteinatlas.org/ENSG00000188897.xml), retrieved 2026-12-31. The gene-level prediction covers several transcript models.

```xml
<xref id="400499" db="NCBI GeneID"/>
<proteinClass source="SCAMPI" id="Mh" parent_id="" name="SCAMPI predicted membrane proteins"/>
<proteinClass source="SignalP" id="Sb" parent_id="Se" name="SignalP predicted secreted proteins"/>
<proteinClass source="DeepSig" id="Sg" parent_id="Se" name="DeepSig predicted secreted proteins"/>
<predictedLocation>Intracellular</predictedLocation>
<chain chain="A" length="3266" gene="ENSG00000188897" ensembl_peptide_id="ENSP00000470478" ensembl_transcript_id="ENST00000598234"/>
<chain chain="A" length="46" gene="ENSG00000188897" ensembl_peptide_id="ENSP00000472593" ensembl_transcript_id="ENST00000595168"/>
<chain chain="A" length="3320" gene="ENSG00000188897" ensembl_peptide_id="ENSP00000512464" ensembl_transcript_id="ENST00000696174"/>
```

## Insect particle sequence records

[UniProtKB Q68YP1](https://rest.uniprot.org/uniprotkb/Q68YP1.txt), retrieved 2026-12-31.

```text
ID   APLP_GALME              Reviewed;        1515 AA.
AC   Q68YP1;
DE   RecName: Full=Apolipophorin {ECO:0000303|PubMed:16386790};
DE   Flags: Fragment;
OS   Galleria mellonella (Greater wax moth).
RX   PubMed=16386790; DOI=10.1016/j.dci.2005.09.003;
RX   PubMed=34443685; DOI=10.3390/molecules26165097;
DR   PANTHER; PTHR37860:SF1; -; 1.
DR   PANTHER; PTHR37860; AGAP008810-PA; 1.
```

[UniProtKB S0BCV4](https://rest.uniprot.org/uniprotkb/S0BCV4.txt), retrieved 2026-12-31.

```text
ID   S0BCV4_BOMMO            Unreviewed;      4121 AA.
AC   S0BCV4;
DE   SubName: Full=Apolipoprotein of lipid transfer particle-I/II {ECO:0000313|EMBL:BAN58736.1};
OS   Bombyx mori (Silk moth).
RX   PubMed=23812557; DOI=10.1194/jlr.M037093;
DR   PANTHER; PTHR23345:SF15; VITELLOGENIN 1-RELATED; 1.
DR   PANTHER; PTHR23345; VITELLOGENIN-RELATED; 1.
```

## InterPro matches on human APOLTP

The InterPro protein endpoint reports these nine entries on the 3,320-residue Q6ZTK2 sequence. Coordinates are 1-based and inclusive. Separate intervals denote separate matches to the same signature. [InterPro matches for Q6ZTK2](https://www.ebi.ac.uk/interpro/api/entry/interpro/protein/uniprot/Q6ZTK2/?page_size=100)

| Entry | InterPro name | Residues in Q6ZTK2 |
| --- | --- | --- |
| IPR001747 | Vitellogenin, middle region | 47–654 |
| IPR001846 | von Willebrand factor, type D domain | 3067–3237 |
| IPR011030 | Lipovitellin-phosvitin complex, superhelical domain | 298–605 |
| IPR015255 | Vitellinogen, open beta-sheet | 618–917 |
| IPR015816 | Vitellinogen, beta-sheet N-terminal | 48–281 |
| IPR015817 | Vitellinogen, open beta-sheet, subdomain 1 | 618–695 |
| IPR015819 | Lipid transport protein, beta-sheet shell | 50–297, 632–992 |
| IPR048484 | APOLTP domain | 1079–1605 |
| IPR063611 | Vitellogenin, N-terminal domain | 50–267 |

## PANTHER subfamily roots

For each PTHR37860 subfamily in release 19.0, the root is the node that carries its label and whose parent has another label or is absent. The counts give leaves assigned to the subfamily and all leaves under its root, respectively. SF2 and SF3 are nested under the SF1-labelled family root. [PANTHER release files](https://data.pantherdb.org/ftp/sequence_classifications/)

| Subfamily | Tree node | Persistent node | Assigned leaves | All descendant leaves |
| --- | --- | --- | ---: | ---: |
| PTHR37860:SF1 | AN0 | PTN005119214 | 2 | 18 |
| PTHR37860:SF2 | AN3 | PTN008446388 | 14 | 14 |
| PTHR37860:SF3 | AN30 | PTN009162240 | 2 | 2 |
