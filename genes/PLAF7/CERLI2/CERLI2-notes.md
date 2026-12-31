# CERLI2 curation notes

## Evidence summary

`just fetch-gene PLAF7 CERLI2` created the Q8I1X7 seed with five cellular-component rows:
two `GO:0005886 plasma membrane` rows, two `GO:0020002 host cell plasma membrane` rows, and
one UniProt-SubCell `GO:0033016 rhoptry membrane` row. The seeded GOA has no IBA rows, as
expected for the current PLAF7 export gap.

PMID:19777263 is the original PfMAg-1 antibody paper and is abstract-only in the local cache.
I therefore quote only the abstract, which says PfMAg-1 was characterized as a
membrane-associated protein expressed on the merozoite surface
[source: PMID:19777263 "The protein PfMAg-1 was characterized as a membrane-associated protein that expressed on the surface of merozoite during erythrocytic stage"].

PMID:35140336 is full text and supersedes that topology with endogenously tagged PfCERLI2.
Liffner et al. colocalized PfCERLI2 with RAP1 rather than RON4, AMA1 or MSP1-19, used
proteinase protection and carbonate extraction to place it on the cytosolic face of the
rhoptry bulb membrane, and directly flagged the older M26-32 antibody result as unlikely
to reflect host-exposed CERLI2
[source: PMID:35140336 "Combining the localisation analyses with the proteinase protection and solubility assays suggest that PfCERLI2 localises to the cytosolic face of the rhoptry bulb membrane"].

The same paper showed that inducible PfCERLI2 knockdown reduces blood-stage growth by
blocking merozoite invasion rather than merozoite development or egress. Knockdown increased
free merozoites and RBC-bound merozoites, reduced newly invaded rings, decreased AMA1 ring
diameter in attached merozoites, interfered with RAP1 processing after egress, and produced
elongated rhoptry structures
[source: PMID:35140336 "Put together, these data indicate that GLCN inducible PfCERLI2 knockdown inhibits invasion at, or prior to, the formation of the tight junction"].

## Annotation decisions

| Term | Decision | Notes |
| --- | --- | --- |
| `GO:0005886 plasma membrane` | `REMOVE` | The two rows trace to the older PfMAg-1 surface claim. Endogenous-tagging, protection and carbonate-extraction evidence instead place CERLI2 on the cytosolic side of the internal rhoptry bulb membrane. |
| `GO:0020002 host cell plasma membrane` | `REMOVE` | The abstract-only 2009 paper does not support a host-cell plasma-membrane claim, and the newer cytosolic-rhoptry topology contradicts host erythrocyte membrane exposure. |
| `GO:0033016 rhoptry membrane` | `ACCEPT` | The UniProt-SubCell row is correct; the accepted row cites PMID:35140336 as the primary evidence to replace the superseded surface locations. |
| `GO:0044409 symbiont entry into host` | `NEW` | CERLI2 knockdown directly impairs erythrocyte invasion at or before tight-junction formation. I used the broad Plasmodium entry term rather than adhesin or host-surface-binding terms because CERLI2 acts on the cytosolic rhoptry leaflet rather than directly binding red cells. |

## PANTHER and PAINT follow-up

UniProt assigns Q8I1X7 to `PTHR37320:SF1 RHOPTRY SURFACE PROTEIN CERLI2`. `just paint-losses
PLAF7 CERLI2` reported no IRD or IKR losses on this gene lineage, but GOA currently exports no
IBA rows for CERLI2. The immediate PAINT request is to check whether the `PTHR37320:SF1`
orthology boundary can be seeded with `GO:0033016 rhoptry membrane` and a broad erythrocyte-entry
process from the P. falciparum evidence in PMID:35140336, without propagating the older
merozoite-surface or host-cell-membrane locations from PfMAg-1 antibody staining.
