# EBPL annotation sources

Retrieved 2026-12-25.

## InterPro2GO

Release 2026-10-30.

```text
InterPro:IPR007905 Emopamil-binding protein > GO:cholestenol delta-isomerase activity ; GO:0047750
InterPro:IPR007905 Emopamil-binding protein > GO:sterol metabolic process ; GO:0016125
InterPro:IPR007905 Emopamil-binding protein > GO:membrane ; GO:0016020
```

[InterPro2GO](https://ftp.ebi.ac.uk/pub/databases/interpro/current_release/interpro2go)

## UniProt subcellular location vocabulary

```tsv
Subcellular location ID	Name	Gene Ontologies
SL-0097	Endoplasmic reticulum membrane	GO:0005789:endoplasmic reticulum membrane
```

[SL-0097](https://rest.uniprot.org/locations/SL-0097)

## Human Protein Atlas

The v25 subcellular location table records the reliability of the ER assignment.

```tsv
Gene	Gene name	Reliability	Main location	Additional location	Extracellular location	Enhanced	Supported	Approved	Uncertain	Single-cell variation intensity	Single-cell variation spatial	Cell cycle dependency	GO id
ENSG00000123179	EBPL	Supported	Endoplasmic reticulum				Endoplasmic reticulum						Endoplasmic reticulum (GO:0005783)
```

The EBPL XML record reports these HPA049891 ICC/IF observations. The U2OS image has no assigned location.

```text
HPA049891 | HEK293 (CVCL_0045) | GO:0005783 | endoplasmic reticulum
HPA049891 | PC-3 (CVCL_0035) | GO:0005783 | endoplasmic reticulum
```

Selected image caption: “Immunofluorescent staining of human cell line PC-3 shows localization to endoplasmic reticulum.”

[HPA EBPL record](https://www.proteinatlas.org/ENSG00000123179.xml)

## Steroid substrates

QuickGO definitions distinguish the substrate and double-bond positions.

- GO:0000247 (C-8 sterol isomerase activity). Catalysis of the reaction: fecosterol = episterol.
- GO:0004769 (steroid Delta-isomerase activity). Catalysis of the reaction: a 3-oxo-delta(5)-steroid = a 3-oxo-delta(4)-steroid.
- GO:0047750 (cholestenol delta-isomerase activity). Catalysis of the reaction: 5-alpha-cholest-7-en-3-beta-ol = 5-alpha-cholest-8-en-3-beta-ol.

[QuickGO term records](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0000247,GO:0004769,GO:0047750)
