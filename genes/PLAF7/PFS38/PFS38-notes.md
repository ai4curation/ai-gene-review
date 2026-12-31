# PFS38 curation notes

## Review provenance

`just deep-research-falcon PLAF7 PFS38 --fallback perplexity-lite` failed
because neither the Falcon nor Perplexity provider was available in this
environment; no `PFS38-deep-research-*.md` file was generated. This review is a
manual literature review based on the cached UniProt record, GOA seed, the two
abstract-only cached papers cited by UniProt, and the full-text 2017 PFS38 paper
fetched as `PMID_28202027.md`.

## Evidence summary

PFS38/Q8I423 is a reviewed, 349 aa P. falciparum 3D7 six-cysteine protein with
a signal peptide, two six-cysteine domains, a mature 22-315 chain, and a
predicted GPI anchor (`PFS38-uniprot.txt`). UniProt places it in the 6-cysteine
InterPro entries `IPR010884` and `IPR051444` and in PANTHER `PTHR38796:SF1`.

The seeded experimental location row comes from Sanders et al. 2005
(`PMID:16203726`), which is abstract-only in the cache. The abstract directly
supports both the surface row and a new apical location:
[source: PMID:16203726 "Pf12, Pf38, and Pf41, were validated as merozoite surface antigens"]
and
[source: PMID:16203726 "In addition to the merozoite surface, Pf38 was particularly prominent in the secretory apical organelles"].
The exact apical organelle was not resolved enough to assert rhoptry or
microneme, so the review adds only `GO:0045177 apical part of cell`.

Gilson et al. 2006 (`PMID:16603573`) is also abstract-only locally. Its abstract
names Pf38 among 11 glucosamine-labeled proteins of the validated
schizont/merozoite GPI-anchored proteome, supporting PFS38 plasma-membrane
tethering and the new `GO:0009897 external side of plasma membrane` row.

Paul et al. 2017 (`PMID:28202027`) identifies a larger PFS38 merozoite surface
assembly. Native immunoprecipitation, co-localization and co-sedimentation
support association of PFS38 with PFS12, PFS41, GLURP, MSP1 and SERA5 on the
surface
[source: PMID:28202027 "Pfs38 partially co-localized with GLURP, Pfs41, Pfs12, and MSP-1"].
The same paper provides the direct molecular-function evidence missing from
GOA: recombinant PFS38, unlike PFS12 or PFS41, bound intact human erythrocytes
and purified glycophorin A
[source: PMID:28202027 "Pfs38 efficiently bound to human erythrocytes and the binding was found to be neuraminidase resistant"]
[source: PMID:28202027 "Recombinant Pfs38 showed a dose-dependent interaction with glycophorin A"].
This supports `GO:0046789 host cell surface receptor binding` and
`GO:0044650 adhesion of symbiont to host cell`.

I did not add `GO:0044409 symbiont entry into host`. Anti-PFS38 IgG inhibited
invasion by about 30-40% at the highest concentration tested, but the paper did
not genetically deplete PFS38, rescue the phenotype, or separate PFS38
erythrocyte binding from possible effects on the larger PFS38 complex. The
evidence is strong for host erythrocyte adhesion and still incomplete for
execution of the irreversible entry step.

## Annotation decisions

| Term | Decision | Notes |
| --- | --- | --- |
| `GO:0005886 plasma membrane` | `ACCEPT` x2 | Surface validation plus GPI-anchor proteomics place mature PFS38 at the merozoite plasma membrane; the UniProt SubCell mapping is faithful to the same claim. |
| `GO:0009986 cell surface` | `ACCEPT` | UniProt's cell-surface statement is experimentally grounded in merozoite-surface staining and PFS38-complex colocalization. |
| `GO:0009897 external side of plasma membrane` | `NEW` | The surface staining and GPI anchoring establish extracellular display of the mature protein. |
| `GO:0045177 apical part of cell` | `NEW` | PFS38 is enriched in secretory apical organelles before reaching the surface, but the precise apical organelle is unresolved. |
| `GO:0046789 host cell surface receptor binding` | `NEW` | PFS38 binds intact host erythrocytes and purified host glycophorin A. |
| `GO:0044650 adhesion of symbiont to host cell` | `NEW` | The host glycophorin A binding event directly mediates a parasite-to-erythrocyte contact. |

## PANTHER and PAINT note

PFS38 is another `PTHR38796:SF1` P. falciparum six-cysteine protein, like PF12,
PF41, PFS230 and PFS230P. Current QuickGO has no IBA row for this PLAF7 entry,
even though PLAF7 itself is a PAINT reference proteome; PFS38 is therefore a
candidate for a new PAINT placement rather than a PLAF7 export-gap case.

`just paint-losses PLAF7 PFS38` reported no IRD or IKR losses on the PFS38
lineage. The conservative PAINT request is to split `PTHR38796` enough to
separate the asexual PFS38/PFS12/PFS41 merozoite branch from gametocyte
P230/P230p and the pre-erythrocytic P36/P36p/P52 branch, then place
GPI-anchored merozoite-surface localization and host glycophorin A binding only
where the experimentally supported PFS38 branch warrants them.
