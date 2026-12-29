# DXS in Plasmodium vivax Sal-1

## Enzyme evidence

UniProtKB A5K817 identifies PVX_082790 as the Salvador I (Sal-1) locus. Handa et al. identify their enzyme as P. vivax DXS in the cached abstract and do not specify an isolate there. In the abstract they report an “active, and soluble form of Plasmodium vivax DXS, the DXS catalytic core”. The abstract incorrectly attributes formation of the downstream isoprenoid precursors to DXS. The curated reaction for the characterized E. coli ortholog (Rhea 12605) gives the stoichiometry: pyruvate and D-glyceraldehyde 3-phosphate yield 1-deoxy-D-xylulose 5-phosphate (DXP) and carbon dioxide. [Handa et al., PMID:23772383](https://doi.org/10.1016/j.fob.2013.01.007)

Battistini et al. studied both the P. vivax and P. falciparum enzymes. Their abstract reports “Both enzymes adhere to a random sequential mechanism with respect to binding of both substrates: pyruvate and D-glyceraldehyde-3-phosphate.” Thus either substrate can bind first. The study calls both enzymes ThDP-dependent. These are measurements on purified enzymes. The UniProt record reports a SignalP prediction consistent with the first part of an apicoplast targeting signal. This prediction alone cannot establish the destination, and neither enzyme study measures native Sal-1 localization. [Battistini et al., PMID:26699947](https://doi.org/10.1016/j.pep.2015.12.003)

## Family placement and PAINT request

The 2026-12-19 QuickGO export for A5K817 has three IEA rows. The broad activity row (GO:0016744) cites ARBA00027716 and PTN000907751 under GO_REF:0000120. UniProt classifies the Sal-1 protein in PTHR43322:SF5. The PANTHER 19.0 query below returned one leaf. Q8IDW0 is P. falciparum 3D7 DXS. Sal-1 has no entry in the PAINT reference taxon set and no IBA export in the project's exact-taxon or species-descendant queries. [QuickGO](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=A5K817) · [PANTHER 19.0 release](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz) · [Taxon audit](../../../projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md)

```sql
SELECT l.accession, n.ptn, n.subfamily
FROM leaf AS l JOIN node AS n USING (family, an)
WHERE l.family = 'PTHR43322' AND l.accession IN ('A5K817', 'Q8IDW0');
```

| Accession | Leaf | Subfamily |
| --- | --- | --- |
| Q8IDW0 | PTN000907751 | PTHR43322:SF5 |

The ARBA/PANTHER row supports the two-carbon transfer class. The Sal-1 review retains GO:0016744 as non-core, following the [PSEPK dxs adjudication](../../PSEPK/dxs/dxs-ai-review.yaml). The substrate-specific GO:0008661 row has its own InterPro and biochemical support.

PTN000179225 at the family root carries the broad activity. PTN000179250, in the bacterial clade, carries GO:0008661 and GO:0019288 and names P77488 and P9WNS3 as seeds. The family review limits both specific terms to SF5. That subfamily assessment and the bacterial PAINT assertion answer different questions: the former records the assessed scope, while the latter records the node carrying inherited evidence. The two parasite enzyme studies are candidates for experimental annotation of DXS activity. PAINT curators could then assess a placement for GO:0008661 that covers the characterized Plasmodium branch while preserving the separate scope of the bacterial assertion. Sal-1 terminal IBA export would additionally require inclusion of that taxon. [Family review](../../../interpro/panther/PTHR43322/PTHR43322-review.yaml) · [MEP module, DXS reaction](../../../modules/mep_isoprenoid_precursor_biosynthesis.yaml)
