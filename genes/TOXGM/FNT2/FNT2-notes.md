# TgFNT2 evidence notes

## ME49 and GT1

The GT1 protein EPR59697.1 (TGGT1_292110) and ME49 S8EXD2 (TGME49_292110) have 460 identical positions in 463 aligned residues, with three substitutions and no gaps. Global end-to-end protein alignment used match 2, mismatch −1, gap open −8 and extension −1. The two source records are [GT1 EPR59697.1](https://www.ncbi.nlm.nih.gov/protein/EPR59697.1) and the adjacent ME49 UniProt flat file. The strain assignment of the paper is kept distinct from the ME49 entry. [source: PMID:33762657 "The T. gondii genome encodes three members of the FNT family, termed TgFNT1 (TGGT1_209800), TgFNT2 (TGGT1_292110) and TgFNT3 (TGGT1_229170)22."]

## Experiments

Erler et al. measured two substrates in the transporter panel. [source: PMID:30237165 "We observed that all three proteins transport both l-lactate and formate in a pH-dependent manner and are inhibited by 2-hydroxy-chromanones (a class of small synthetic molecules)."]

Zeng et al. distinguish the truncated yeast proteins from the full-length proteins. [source: PMID:33762657 "Furthermore, in line with previous evidence that truncated forms of TgFNT1-3 transport l-lactate in yeast22, our data suggest that (full-length) TgFNT2 and TgFNT3 can transport l-lactate."]

Localization was measured with ectopic, tagged proteins. [source: PMID:33762657 "Consistent with the findings of Erler et al.22, the ectopically expressed TgFNT2-HA3 and TgFNT3-HA3 proteins both localized to the T. gondii plasma membrane (Fig. 1c,d)."]

Transport capacity and the endogenous contribution to extracellular tachyzoite flux were assessed separately. [source: PMID:33762657 "Our data indicate that, despite being capable of transporting l-lactate, TgFNT2 and TgFNT3 make little contribution to l-lactate transport across the plasma membrane in wild-type extracellular tachyzoites."]

## Annotation mappings

InterPro2GO assigns three general terms to IPR000292. The substrate and compartment come from the experiments. [source: PMID:30237165 "Herein, we report three formate-nitrite transporter (FNT)-type monocarboxylate/proton symporters located in the plasma membrane of the T. gondii tachyzoite stage."]

InterPro:IPR000292 Formate/nitrite transporter > GO:transmembrane transporter activity ; GO:0022857
InterPro:IPR000292 Formate/nitrite transporter > GO:transmembrane transport ; GO:0055085
InterPro:IPR000292 Formate/nitrite transporter > GO:membrane ; GO:0016020

UniProtKB subcellular-location mapping and TreeGrafter classification. [source: PMID:33762657 "Consistent with the findings of Erler et al.22, the ectopically expressed TgFNT2-HA3 and TgFNT3-HA3 proteins both localized to the T. gondii plasma membrane (Fig. 1c,d)."]

UniProtKB-SubCell:SL-0039 Cell membrane > GO:plasma membrane ; GO:0005886

PTHR30520:AN26	PTHR30520:SF6  GO:0005886;GO:0015513;GO:0015707;  PC00227;	PTN001253897

[UniProtKB SubCell to GO](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go) · [InterPro2GO](https://current.geneontology.org/ontology/external2go/interpro2go) · [PANTHER 19.0 graft assignments](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz)

The inherited nitrite terms originate at PTN000775604. Another branch, PTN000775620, loses both nitrite annotations and gains formate terms. This shows why substrate choice needs member-level evidence. [source: PMID:30237165 "We observed that all three proteins transport both l-lactate and formate in a pH-dependent manner and are inhibited by 2-hydroxy-chromanones (a class of small synthetic molecules)."]

```text
PANTHER	PTN000775604	PTN000775604		GO:0005886	GO_REF:0000033	IBD	UniProtKB:P0AC26|UniProtKB:P77733|UniProtKB:P0AC23|UniProtKB:O77389	C			protein	taxon:	20260828	GO_Central
PANTHER	PTN000775620	PTN000775620	NOT	GO:0015513	GO_REF:0000033	IRD	PANTHER:PTN000775604	F			protein	taxon:2	20230406	GO_Central
PANTHER	PTN000775620	PTN000775620	NOT	GO:0015707	GO_REF:0000033	IRD	PANTHER:PTN000775604	P			protein	taxon:2	20240731	GO_Central
PANTHER	PTN000775620	PTN000775620		GO:0015499	GO_REF:0000033	IBD	UniProtKB:P0AC23|UniProtKB:P77733	F			protein	taxon:2	20240731	GO_Central
PANTHER	PTN000775604	PTN000775604		GO:0015707	GO_REF:0000033	IBD	UniProtKB:Q5AST3|UniProtKB:P0AC26	P			protein	taxon:	20240731	GO_Central
PANTHER	PTN000775620	PTN000775620		GO:0015724	GO_REF:0000033	IBD	UniProtKB:P0AC23|UniProtKB:P77733	P			protein	taxon:2	20240731	GO_Central
PANTHER	PTN000775604	PTN000775604		GO:0015513	GO_REF:0000033	IBD	UniProtKB:Q5AST3	F			protein	taxon:	20230406	GO_Central
```

[PANTHER 19.0 ancestral assertions](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf)

QuickGO lists GO:0015513 as an is_a child of GO:0015112 (nitrate transmembrane transporter activity).
{"id":"GO:0015513","name":"high-affinity secondary active nitrite transmembrane transporter activity","relation":"is_a","hasChildren":true}

[QuickGO direct children of GO:0015112](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0015112/children)

## Respiratory readout

Key et al. interpret the combined FNT1/FNT2 result as evidence for monocarboxylate import. Respiratory responses do not provide substrate-specific kinetics for FNT2 alone. [source: PMID:42124602 "Overall, these results identify TgFNT1 and TgFNT2 as the principal routes for importing exogenous lactate/pyruvate across the tachyzoite plasma membrane before they are utilized in mitochondria for further metabolism."] [source: PMID:42124602 "Because the transport kinetics and substrate affinities of TgFNT1 and TgFNT2 for lactate and pyruvate remain unknown, it remains possible that differences in abundance are offset by differences in catalytic efficiency under relevant substrate concentrations."]
