# CANGA FKS2 notes

`FKS2` is UniProt `Q6FMZ3` / `CAGL0K04037g`, the second FKS catalytic-subunit
paralog in CBS 138. `just fetch-gene CANGA FKS2` seeded 18 rows: the same
automated FKS molecular-function, process, complex, and membrane rows as
`FKS1`, one direct CGD plasma-membrane row, a direct bud-tip row, an
abstract-only biofilm-matrix row, an MF ND root, and seven clinical
echinocandin-resistance rows on `GO:0071466`.

No PAINT IBA rows are present in the `CANGA` GOA. The FKS2 IEA rows therefore
rest on EC/InterPro/TreeGrafter and are checked against the fungal PTHR12741 IBD
node plus direct *C. glabrata* evidence.

## Evidence notes

- FKS2 is the dominant *C. glabrata* echinocandin-resistance locus in many
  clinical series. Alexander et al. introduced an Fks2 F659V-equivalent change
  into a susceptible isolate and confirmed its reduced-echinocandin-susceptibility
  role [source: PMID:16870797 "introduction of this mutation into susceptible C. glabrata confirmed its role in RES"]. Singh-Babak et al. found that an
  evolved `FKS2` mutation was sufficient for resistance in a bloodstream-isolate
  series [source: PMID:22615574 "The FKS2-T1987C mutation was sufficient for echinocandin resistance"].
- The Garcia-Effron kinetic study assayed `FKS1` and `FKS2` mutants and supports
  the FKS catalytic assignment [source: PMID:19546367 "amino acid substitutions in Fks1p and Fks2p reduced drug sensitivity in mutant 1,3-beta-D-glucan synthase"].
- The 2026 native-membrane structural study detected both Fks1 and Fks2 in
  *C. glabrata* plasma-membrane fractions [source: PMID:41087328 "top six candidates are Fks1, Fks2, Aqy1, Pma1, Inp53, and Osh2"].
- Wakade et al. used an endogenous N-terminal HaloTag on Fks2. The fusion
  remained functional in an Fks2-S663P background and localized to the bud tip
  in wild-type cells [source: PMID:40525410 "in larger daughter cells, HT-Fks2 was concentrated near the bud tip"]. In an `fks1` deletion background, excess
  Fks2 was spread more diffusely through the daughter cell rather than always
  targeted to sites of new cell-wall production.
- The `GO:0062040` fungal biofilm matrix row cites a global biofilm matrix
  proteome [PMID:33555340]. The cached abstract shows the study's scope but not
  the Fks2 protein table, so the exact IDA row is not auditable from the local
  cache.

## Curation decisions

- Keep the FKS complex, exact beta-1,3-glucan synthase activity, plasma membrane,
  and bud-tip rows.
- Remove the MF ND row as stale.
- Refine the generic process and molecular-function parents to `GO:0071970` or
  `GO:0003843`.
- Leave `GO:0062040` undecided because the row may be supported by the paper's
  full protein table, but the cached abstract does not identify Fks2.
- Mark the `GO:0071466` rows as over-annotated: FKS2 hotspot substitutions and
  clinical resistance are not the wild-type function of the synthase. FKS2
  transcription is stress responsive, but that regulation is a property of the
  FKS2 locus rather than evidence that Fks2 protein is itself a
  xenobiotic-response effector.
