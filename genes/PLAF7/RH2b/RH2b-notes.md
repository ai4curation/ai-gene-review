# RH2b notes

## Manual literature review

No provider deep-research output was generated for this review. I curated RH2b
from the cached UniProt flat file, the QuickGO-seeded rows in `RH2b-goa.tsv`,
and the cached primary publications.

PfRH2b is a very large reticulocyte-binding-like merozoite ligand. The first
study found a pair of high-molecular-mass P. falciparum homologs of P. vivax
RBP1/RBP2, placed them at the merozoite apical end, and saw antibody inhibition
of erythrocyte invasion even though mature-RBC/reticulocyte binding was not yet
detectable in that assay [source: PMID:11160005 "Antibodies to these proteins can inhibit merozoite invasion of RBCs."]. Taylor et al. then showed
strain-variable PfRh1/PfRh2a/PfRh2b expression and localized PfRh2b in 3D7 late
schizonts and merozoites to apical organelles and the apical surface
[source: PMID:12228308 "The PfRH1, PfRH2a, and PfRH2b proteins are expressed in late schizonts and merozoites and are located in apical organelles and on the apical surface."].

Duraisingh et al. disrupted RH2b and showed that it mediates a discrete
erythrocyte invasion pathway [source: PMID:12606570 "Targeted gene disruption shows that PfRh2b mediates a novel invasion pathway and that it functions independently of other related proteins."]. Triglia et al. later showed that the
full-length PfRh2a/b precursors are cleaved to an N-terminal 85 kDa product plus
large C-terminal products, that the RH2b 297 kDa product forms a complex with
the 85 kDa fragment, and that these complexes are shed into culture supernatant
during invasion. The 85 kDa fragment and a 15 kDa rRh215 fragment bind
erythrocytes, and anti-rRh215 antibodies block invasion by RH2b-expressing
parasites but not by RH2b-disrupted parasites [source: PMID:21698217 "Antibodies to rRh215 block invasion mediated by PfRh2b but not PfRh2a in 3D7 parasites."].
They also report that the large 285/297 kDa C-terminal fragments did not bind
erythrocytes in those assays, and propose that the C-terminal fragment instead
scaffolds the 85 kDa binding domain.

Aniweh et al. specifically connected processed RH2b fragments to
chymotrypsin-sensitive RBC surface receptor binding, host-symbiont
tight-junction tracking, and the Ca2+/EBA175 step of merozoite invasion
[source: PMID:27438226 "mAbs binding to PfRH2b block merozoites intracellular Ca2+ signal necessary for EBA175 surface expression."]. The top-level description
and core function therefore frame the signal cautiously: RH2b binding is
upstream of the Ca2+ signal and EBA175 surface exposure, but the direct receptor
remains unidentified. Because the cached 2016 paper is abstract-only, its claim
that different processed fragments bind RBC receptors is recorded as broader
than, not a replacement for, the 2011 full-text mapping of binding to the
N-terminal fragment. UniProt curates the 2016 study as showing receptor binding
by the 250 kDa and 300 kDa processed forms, and the reference findings now
record this as a formal dispute between the accessible 2011 mapping and the
later 2016/UniProt fragment-specific summary.

## GO review decisions

- The `GO:0046789 host cell surface receptor binding` rows are accepted for the
  2011 erythrocyte-binding domain and 2016 RH2b-fragment experiments; no more
  specific MF is available because the erythrocyte receptor is unknown.
- All broad `GO:0044409 symbiont entry into host` rows are modified to
  `GO:0085017 entry into host cell by a symbiont-containing vacuole`, matching
  the parasitophorous-vacuole entry term used by the earlier RH5, RH1, CyRPA,
  and CSP PLAF7 reviews.
- The `GO:0044650 adhesion of symbiont to host cell` row is accepted, and the
  generic ISS `GO:0098609 cell-cell adhesion` transfer is retargeted from the
  broad host-neutral wording to that parasite-host term.
- The `GO:0044647 host-symbiont bicellular tight junction` row is the exact
  parasite-host moving-junction location and is accepted. The generic
  `GO:0005923 bicellular tight junction` and `GO:0070160 tight junction` rows
  preserve a real RH2b localization but use animal epithelial terms, so both are
  modified to `GO:0044647`.
- `GO:0008201 heparin binding` is kept non-core. Kobayashi et al. detected
  native PfRH2-family heparin binding with an antibody that recognizes PfRH2a/b,
  but the paper used heparin as an invasion inhibitor rather than identifying it
  as the unknown RH2b erythrocyte receptor.
- UniProt curates a YF-motif interaction between RH2b and aldolase FBPA from
  PMID:22991428. That reference was not part of the GOA seed, so the
  interaction is noted as an expert question rather than folded into the core
  receptor-binding activity.

## PANTHER and PAINT

RH2b has UniProt cross-references to `PTHR13270` and `PTHR13270:SF14`, but the
QuickGO rows for P. falciparum 3D7 include no IBA annotations. A useful PAINT
request once the PLAF7/GO export gap is resolved would place host receptor
binding, symbiont adhesion, vacuole-mediated entry, rhoptry/apical locations,
and erythrocyte-invasion phenotypes on experimentally supported Plasmodium
reticulocyte-binding-like protein nodes while avoiding blanket propagation to
uncharacterized distant members of PTHR13270.
