# TATDN2 source records

GO mappings from the July 6, 2026 releases of [InterPro2GO](https://current.geneontology.org/ontology/external2go/interpro2go) and [UniProt subcellular locations to GO](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go).

```text
InterPro:IPR001130 3'-5' ssDNA/RNA exonuclease TatD-like > GO:hydrolase activity, acting on ester bonds ; GO:0016788
UniProtKB-SubCell:SL-0191 Nucleus > GO:nucleus ; GO:0005634
```

The [Reactome expression event](https://reactome.org/ContentService/data/query/R-HSA-1791156) lists the following display name for its human reference-protein output R-HSA-535508.

> TATDN2 [nucleoplasm]

The [Human Protein Atlas TATDN2 record](https://www.proteinatlas.org/ENSG00000157014.xml) gives this selected ICC/IF image description for antibody HPA036822.

> Immunofluorescent staining of human cell line U-251MG shows localization to nuclear speckles and cytosol.

The gene-level ICC/IF assessment and the cell-line records are listed below. HPA036822 is the sole antibody in the human ICC/IF dataset. All three cell lines have both staining calls.

```xml
<verification type="reliability">approved</verification>
<location status="main" GOId="GO:0016607">nuclear speckles</location>
<cellLine organ="Skin" cellosaurusID="CVCL_0037">A-431</cellLine>
<location GOId="GO:0016607">nuclear speckles</location>
<location GOId="GO:0005829">cytosol</location>
<cellLine organ="Brain" cellosaurusID="CVCL_0021">U-251MG</cellLine>
<location GOId="GO:0016607">nuclear speckles</location>
<location GOId="GO:0005829">cytosol</location>
<cellLine organ="Mesenchymal" cellosaurusID="CVCL_0042">U2OS</cellLine>
<location GOId="GO:0016607">nuclear speckles</location>
<location GOId="GO:0005829">cytosol</location>
```
