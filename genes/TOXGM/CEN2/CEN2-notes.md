# CEN2 (Toxoplasma gondii ME49; UniProt A0A125YZN2; TGME49_250340) - curation notes

**Note:** automated deep research was unavailable in this environment. These notes are a
manual literature review built from the UniProt record and primary papers cached in
`publications/`. No `*-deep-research-*.md` file exists for this gene.

## 2026-12-12 - initial review

### Identity and molecular properties

- CEN2 is TgCentrin2, UniProt reviewed accession A0A125YZN2, a 170 aa EF-hand protein
  with four predicted EF-hands.
- Direct in vitro NMR and ITC assays found a single low-affinity Ca2+ site in EF-hand 1:
  [source: PMID:32759683 "TgCEN2 binds only one Ca2+ ion through EF-1 with low affinity"]. The
  same paper showed that TgCEN2 does not self-assemble under the conditions in which
  TgCEN1 self-assembles.

### Localization and biological role

- Early basal-complex imaging placed TgCentrin2 at the posterior basal complex:
  [source: PMID:18208326 "TgCentrin2 is concentrated at the posterior tip of the basal complex"].
- CEN2 localizes to four cytoskeletal pools, with the centriolar pool supporting the
  current `centrosome` GO term: [source: PMID:31182647 "CEN2 is incorporated into multiple cytoskeletal structures to serve distinct functions that are required for parasite survival."].
- Conditional-depletion kinetics separated the functions of those pools. The earliest
  phenotype came from loss of the apical pool and affected regulated microneme secretion:
  [source: PMID:31206964 "the essential function of the apical pool of CEN2 for microneme secretion, motility, invasion and egress"].
- A basal CEN2 pool works with the class XIV myosin MyoJ, not with a myosin II complex:
  [source: PMID:28593938 "TgMyoJ and TgCEN2 act in concert to constrict the basal complex at the end of division"].

### Curation decisions

- `GO:0005509 calcium ion binding`: ACCEPT for both the direct IMP row and the InterPro
  EF-hand IEA row; only EF-1 bound calcium in the biochemical assays, but the GO term
  itself is correct.
- `GO:0005813 centrosome`: ACCEPT because centriolar/centrosomal CEN2 is a real pool.
  The term misses the apical, annular and basal pools, so the review adds
  `GO:0020007 apical complex` as the best available GO term for the functionally
  important apical pool. GO currently lacks precise terms for preconoidal rings,
  peripheral annuli and the Toxoplasma basal complex.
- `GO:0005814 centriole`: NEW because the direct localization paper named a centriolar
  CEN2 pool and GOA had only the broader electronic centrosome row.
- `GO:0020007 apical complex`: NEW as the closest current GO cellular-component term for
  the preconoidal-ring/peripheral-annulus pool whose depletion disrupts microneme
  secretion, motility, invasion and egress.
- `GO:0016460 myosin II complex`: REMOVE. TgCEN2 acts with TgMyoJ, a parasite class XIV
  myosin, at the basal complex; it is not a subunit of a myosin II complex. The
  TreeGrafter term comes from a broad family that also contains myosin II light chains.
- `GO:1903307 positive regulation of regulated secretory pathway`: ACCEPT. It is a broad
  stopgap for CEN2's apical role in microneme secretion until GO can represent apical
  microneme exocytosis more directly.
