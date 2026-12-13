# RH2a notes

## Literature and research

`just fetch-gene PLAF7 RH2a` seeded 20 current GOA rows for Q8IDX6 and fetched
`PMID:21628513` as a new abstract-only publication cache. `just
fetch-gene-pmids PLAF7 RH2a` found five PMIDs in the seeded file and skipped
all of them as already cached.

`just deep-research-falcon PLAF7 RH2a --fallback perplexity-lite` failed before
writing provider output because neither Falcon nor the Perplexity fallback was
available in this workspace. This manual note therefore records the literature
triage used for the review.

`PMID:12228308` is abstract-only locally. Its abstract reports that PfRH1,
PfRH2a and PfRH2b are expressed in late schizonts and merozoites and are
"located in apical organelles and on the apical surface", which supports the
apical/rhoptry-neck localization rows.

`PMID:21628513` is abstract-only locally. Its abstract reports that monoclonal
antibodies raised against a RH2a-specific region showed that "PfRH2a moves from
the rhoptry neck to the moving junction during merozoite invasion" and that
RH2a processing in schizonts and during invasion produces proteins with
different erythrocyte-binding properties. Those abstract claims, plus the
UniProt CC synthesis of the same paper, support the RH2a moving-junction and
fragment-specific receptor-binding rows without quoting uncached
methods/results text.

`PMID:21698217` is the full-text cache for the shared PfRH2a/b processing and
N-terminal binding-domain work. It maps a 15 kDa N-terminal erythrocyte-binding
domain common to PfRH2a and PfRH2b, shows PfRH2a processing into the 85 kDa and
285 kDa products, and shows the 85 kDa product forms a shed complex with the
RH2a-specific C-terminal fragment. Its antibody-inhibition experiments also
argue against a 3D7 RH2a invasion-process annotation: anti-rRh215 blocked
PfRH2b-mediated but not PfRH2a-mediated invasion in 3D7 parasites.

`PMID:24212193` directly detected a PfRH2-family band in heparin affinity
chromatography, but the antibody used for PfRH2 did not separate RH2a from
RH2b. The current evidence therefore supports heparin binding by the native
PfRH2 family, but not a RH2a-specific heparin-binding annotation.

## Annotation decisions

- `GO:0046789 host cell surface receptor binding` and the inferred
  `GO:0044650 adhesion of symbiont to host cell` are accepted for the direct
  erythrocyte-binding activity of full-length and processed RH2a products.
- No direct `entry into host cell by a symbiont-containing vacuole` or broader
  invasion-process row is added in this review. RH2a moves to the moving
  junction, but UniProt curates RH2a as dispensable for merozoite invasion of
  erythrocytes and the full-text 2011 rRh215 inhibition experiment blocked
  PfRH2b-mediated, not PfRH2a-mediated, invasion in 3D7 parasites.
- The UniProtKB-SubCell `GO:0005923 bicellular tight junction` row is
  retargeted to `GO:0044647 host-symbiont bicellular tight junction`. UniProt's
  source phrase refers to the Plasmodium moving junction formed between
  merozoite and erythrocyte membranes, not a metazoan epithelial tight
  junction.
- The two `GO:0016020 membrane` rows are true but too broad because RH2a has
  multiple accepted plasma-membrane and apical plasma-membrane rows.
- The `GO:0098609 cell-cell adhesion` ISS transfer from P. vivax RBP2 is
  correct at the level of erythrocyte binding but generic; it is modified to
  `GO:0044650 adhesion of symbiont to host cell`.
- The `GO:0008201 heparin binding` row is left undecided. The biochemical
  interaction is credible for the RH2 family, but the shared PfRH2a/PfRH2b
  antibody makes it unclear whether RH2a itself binds heparin.

The merged RH2b review kept an equivalent heparin-binding row as non-core on
the same native-band evidence. This RH2a review leaves the row undecided because
the shared S3 antibody does not resolve RH2a-specific heparin binding.

## PANTHER and PAINT

RH2a has UniProt cross-references to `PTHR13270` and `PTHR13270:SF14`, but no
QuickGO IBA rows. That PANTHER placement itself looks spurious: UniProt names
`PTHR13270` as "PROTEIN C20ORF116-RELATED" and `PTHR13270:SF14` as "SEX
DETERMINATION AND DOSAGE COMPENSATION PROTEIN SDC-2", not as a PfRh/RBP
receptor-binding family. A candidate PAINT request cannot propagate host
erythrocyte receptor binding, symbiont adhesion, rhoptry/apical localization, or
moving-junction localization until RH2a is placed in an appropriate PfRh/RBP
tree.
