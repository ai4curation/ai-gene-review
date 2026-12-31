# Provenance of the five imported uL5 annotations

The three InterPro signatures identify the structural protein, translation and ribosome. [InterPro2GO](../../../../rules/arba/_interpro2go.txt)

```text
InterPro:IPR002132 Large ribosomal subunit protein uL5 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR002132 Large ribosomal subunit protein uL5 > GO:translation ; GO:0006412
InterPro:IPR002132 Large ribosomal subunit protein uL5 > GO:ribosome ; GO:0005840
InterPro:IPR020929 Large ribosomal subunit protein uL5, conserved site > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR020929 Large ribosomal subunit protein uL5, conserved site > GO:translation ; GO:0006412
InterPro:IPR020929 Large ribosomal subunit protein uL5, conserved site > GO:ribosome ; GO:0005840
InterPro:IPR020930 Large ribosomal subunit protein uL5, bacterial-type > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR020930 Large ribosomal subunit protein uL5, bacterial-type > GO:translation ; GO:0006412
InterPro:IPR020930 Large ribosomal subunit protein uL5, bacterial-type > GO:ribosome ; GO:0005840
```

UniRule UR000101794 version 25 accepts the bacterial nonfragment matching MF_01333_B. The main rule outputs translation and rRNA binding. The nonchloroplast subrule outputs tRNA binding. The bacterial function statement specifies the RNA ligands and intersubunit bridge. [UniRule](https://rest.uniprot.org/unirule/UR000101794)

```json
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0019843","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0000049","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"texts": [{"value": "This is 1 of the proteins that bind and probably mediate the attachment of the 5S RNA into the large ribosomal subunit, where it forms part of the central protuberance. In the 70S ribosome it contacts protein S13 of the 30S subunit (bridge B1b), connecting the 2 subunits; this bridge is implicated in subunit movement. Contacts the P site tRNA; the 5S rRNA and some of its associated proteins might help stabilize positioning of ribosome-bound tRNAs"}], "commentType": "FUNCTION"}
```
