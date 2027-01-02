# Source records for alanyl-tRNA charging and proofreading

Retrieved 27 December 2026. Each excerpt reproduces the named field of its linked record. The TreeGrafter line uses normalized whitespace.

**UPI000042FA36** · `uniParcCrossReferences entry for Q5CXL6` · [Source](https://rest.uniprot.org/uniparc/UPI000042FA36.json)

```text
{"database":"UniProtKB/TrEMBL","id":"Q5CXL6","versionI":1,"version":1,"active":true,"created":"2005-04-12","lastUpdated":"2026-11-04","geneName":"cgd6_560","proteinName":"Alanine--tRNA ligase (Fragment)","organism":{"scientificName":"Cryptosporidium parvum (strain Iowa II)","taxonId":353152},"proteomes":[{"id":"UP000006726","component":"Chromosome 6"}]}
```

**UPI000042FA36** · `sequenceFeatures entry for TIGR00344` · [Source](https://rest.uniprot.org/uniparc/UPI000042FA36.json)

```text
{"interproGroup":{"id":"IPR002318","name":"Alanine-tRNA ligase, class IIc"},"database":"NCBIfam","databaseId":"TIGR00344","locations":[{"start":25,"end":972}]}
```

**UPI000042FA36** · `sequenceFeatures entry for PF01411` · [Source](https://rest.uniprot.org/uniparc/UPI000042FA36.json)

```text
{"interproGroup":{"id":"IPR018164","name":"Alanyl-tRNA synthetase, class IIc, N-terminal"},"database":"Pfam","databaseId":"PF01411","locations":[{"start":25,"end":619}]}
```

**UPI000042FA36** · `sequenceFeatures entry for SSF55186` · [Source](https://rest.uniprot.org/uniparc/UPI000042FA36.json)

```text
{"interproGroup":{"id":"IPR018163","name":"Threonyl/alanyl tRNA synthetase, class II-like, putative editing domain superfamily"},"database":"SUPFAM","databaseId":"SSF55186","locations":[{"start":630,"end":791}]}
```

**Q5CXL6** · `uniProtKBCrossReferences entry for PTHR11777:SF9` · [Source](https://rest.uniprot.org/uniprotkb/Q5CXL6.json)

```text
{"database":"PANTHER","id":"PTHR11777:SF9","properties":[{"key":"EntryName","value":"ALANINE--TRNA LIGASE, CYTOPLASMIC"},{"key":"MatchStatus","value":"1"}]}
```

**PTN008329535** · `PANTHER 20.0 transfer line, normalized whitespace` · [Source](https://data.pantherdb.org/ftp/downloads/paint/20.0/2026-12-15/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz)

```text
PTHR11777:AN180 PTHR11777:SF9 GO:0002161;GO:0004813;GO:0006419; PC00047; PTN008329535
```

**Q5CXL6** · `target annotation fields` · [Source](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q5CXL6&goId=GO:0002161)

```text
{"GENE PRODUCT ID":"Q5CXL6","GO TERM":"GO:0002161","GO EVIDENCE CODE":"IEA","WITH/FROM":"PANTHER:PTN008329535"}
```

**ARBA00008429** · `mainRule.conditionSets[0]` · [Source](https://rest.uniprot.org/arba/ARBA00008429.json)

```text
{"conditions":[{"conditionValues":[{"value":"IPR009000"}],"type":"InterPro id","isNegative":false},{"conditionValues":[{"value":"IPR012947"}],"type":"InterPro id","isNegative":false},{"conditionValues":[{"value":"Eukaryota","cvId":"2759"}],"type":"taxon","isNegative":false}]}
```

**Q5CXL6** · `CC SIMILARITY with attribution` · [Source](https://rest.uniprot.org/uniprotkb/Q5CXL6.json)

```text
{"evidences":[{"evidenceCode":"ECO:0000256","source":"ARBA","id":"ARBA00008429"}],"value":"Belongs to the class-II aminoacyl-tRNA synthetase family. Alax-L subfamily"}
```

**RHEA:12540** · `rhea:equation` · [Source](https://www.rhea-db.org/rhea/12540)

```text
tRNA(Ala) + L-alanine + ATP = L-alanyl-tRNA(Ala) + AMP + diphosphate
```

**RHEA:74223** · `rhea:equation` · [Source](https://www.rhea-db.org/rhea/74223)

```text
L-seryl-tRNA(Ala) + H2O = tRNA(Ala) + L-serine
```

**P49588 v222** · `genes[0].geneName` · [Source](https://rest.uniprot.org/uniprotkb/P49588.json)

```text
{"evidences":[{"evidenceCode":"ECO:0000303","source":"PubMed","id":"38653238"},{"evidenceCode":"ECO:0000312","source":"HGNC","id":"HGNC:20"}],"value":"AARS1"}
```

**Q9BTE6 v187** · `genes[0].geneName` · [Source](https://rest.uniprot.org/uniprotkb/Q9BTE6.json)

```text
{"value":"AARSD1"}
```

The UniProt similarity comment above records the origin of the Alax-L label. The independent PF01411 ligase-domain match, TIGR00344 AlaRS signature and SF9 placement support the protein’s assignment as an alanyl-tRNA synthetase.

## Nakaseomyces glabratus CBS 138 Ala1

Retrieved 1 January 2027. Each block preserves consecutive source lines.

**Q6FV21, protein identity and sequence signatures** · [UniProtKB entry version 126](https://rest.uniprot.org/unisave/Q6FV21?format=txt&versions=126)

```text
ID   Q6FV21_CANGA            Unreviewed;       956 AA.
AC   Q6FV21;
DT   19-JUL-2004, integrated into UniProtKB/TrEMBL.
DT   19-JUL-2004, sequence version 1.
DT   04-NOV-2026, entry version 126.
DE   RecName: Full=Alanine--tRNA ligase {ECO:0000256|HAMAP-Rule:MF_03133};
DE            EC=6.1.1.7 {ECO:0000256|HAMAP-Rule:MF_03133};
DE   AltName: Full=Alanyl-tRNA synthetase {ECO:0000256|HAMAP-Rule:MF_03133};
DE            Short=AlaRS {ECO:0000256|HAMAP-Rule:MF_03133};
GN   Name=ALA1 {ECO:0000256|HAMAP-Rule:MF_03133,
GN   ECO:0000313|CGD:CAL0128942};
GN   OrderedLocusNames=CAGL0E05390g {ECO:0000313|CGD:CAL0128942,
GN   ECO:0000313|EMBL:CAG58842.1};
OS   Candida glabrata (strain ATCC 2001 / BCRC 20586 / JCM 3761 / NBRC 0622 /
OS   NRRL Y-65 / CBS 138) (Yeast) (Nakaseomyces glabratus).
OC   Eukaryota; Fungi; Dikarya; Ascomycota; Saccharomycotina; Saccharomycetes;
OC   Saccharomycetales; Saccharomycetaceae; Nakaseomyces.
OX   NCBI_TaxID=284593 {ECO:0000313|EMBL:CAG58842.1, ECO:0000313|Proteomes:UP000002428};
```

```text
DR   RefSeq; XP_445923.1; XM_445923.1.
```

```text
DR   InterPro; IPR045864; aa-tRNA-synth_II/BPL/LPL.
DR   InterPro; IPR002318; Ala-tRNA-lgiase_IIc.
DR   InterPro; IPR018162; Ala-tRNA-ligase_IIc_anticod-bd.
DR   InterPro; IPR018165; Ala-tRNA-synth_IIc_core.
DR   InterPro; IPR018164; Ala-tRNA-synth_IIc_N.
DR   InterPro; IPR059090; ALA1_helical.
DR   InterPro; IPR023033; Ala_tRNA_ligase_euk/bac.
DR   InterPro; IPR003156; DHHA1_dom.
DR   InterPro; IPR018163; Thr/Ala-tRNA-synth_IIc_edit.
DR   InterPro; IPR009000; Transl_B-barrel_sf.
DR   InterPro; IPR012947; tRNA_SAD.
DR   NCBIfam; TIGR00344; alaS; 1.
DR   PANTHER; PTHR11777:SF9; ALANINE--TRNA LIGASE, CYTOPLASMIC; 1.
DR   PANTHER; PTHR11777; ALANYL-TRNA SYNTHETASE; 1.
```

**CGD orthology** · [CBS 138 to S. cerevisiae ortholog table](https://www.candidagenome.org/download/homology/orthologs/C_glabrata_CBS138_S_cerevisiae_by_CGOB/C_glabrata_CBS138_S_cerevisiae_orthologs.txt)

```text
# File name: C_glabrata_CBS138_S_cerevisiae_orthologs.txt
# Organism: Candida glabrata CBS138
# Genome version: s05-m03-r42
# Date created: Tue Oct 14 10:57:02 2025
```

```text
CAGL0E05390g	ALA1	CAL0128942	YOR335C	ALA1	S000005862
```
