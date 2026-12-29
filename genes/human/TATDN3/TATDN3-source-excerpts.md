# Human TATDN3 source excerpts

## Annotation mappings

[InterPro2GO](https://current.geneontology.org/ontology/external2go/interpro2go) and [UniProt subcellular locations to GO](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

```text
InterPro:IPR001130 3'-5' ssDNA/RNA exonuclease TatD-like > GO:hydrolase activity, acting on ester bonds ; GO:0016788
UniProtKB-SubCell:SL-0191 Nucleus > GO:nucleus ; GO:0005634
```

## Human Protein Atlas ICC/IF

[Human TATDN3 record](https://www.proteinatlas.org/ENSG00000203705.xml) and [selected U-251MG image](https://images.proteinatlas.org/32092/if_selected.jpg). The XML associates the following elements with this antibody.

```xml
<antibody id="HPA032092" releaseVersion="7.0" releaseDate="2010-11-15" RRID="AB_10671086" clonality="pAb">
<verification type="validation">approved</verification>
<image imageType="selected" description="Immunofluorescent staining of human cell line U-251MG shows localization to nucleoplasm, the Golgi apparatus and focal adhesion sites.">
```

The entry-level summary reads “Mainly localized to the nucleoplasm. In addition localized to the Golgi apparatus and focal adhesion sites.”

The antibody record lists these cell lines and locations in document order.

A-431 | nucleoplasm | golgi apparatus | cell junctions | focal adhesion sites
U-251MG | nucleoplasm | golgi apparatus | focal adhesion sites
U2OS | nucleoplasm | golgi apparatus | focal adhesion sites

## Human mitochondrial proteome

[Morgenstern et al., PMID:34800366, Table S1B](https://ars.els-cdn.com/content/image/1-s2.0-S1550413121005295-mmc2.xlsx). Worksheet “(B) MitoCoP (1,134 genes)”, header in row 2 and TATDN3 in row 1021, columns A–G. The final cell is blank.

```text
Protein Group IDs | Simplified protein IDs | Gene name | MitoCoP | MitoCoP identified/ validated | MitoCoP identified | MitoCoP validated
6475 | Q17R31 | TATDN3 | 1 | 1 | 1 |
```

## Human TATDN3 crystal structure

[2Y1H coordinate deposition](https://www.rcsb.org/structure/2Y1H). The two chain A records report the distances in ångströms from Glu107 to each modeled zinc ion.

```text
TITLE     CRYSTAL STRUCTURE OF THE HUMAN TATD-DOMAIN PROTEIN 3 (TATDN3)
COMPND   4 FRAGMENT: RESIDUES 5-274;
LINK         OE2 GLU A 107                ZN    ZN A1273     1555   1555  2.13
LINK         OE1 GLU A 107                ZN    ZN A1274     1555   1555  2.11
```
