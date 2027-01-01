# Curation Notes for Mouse Catip (`UniProtKB:B9EKE5`)

## Identity, Orthology, and Sequence Architecture (`PANTHER:PTHR15505:SF3`)

- Mouse `Catip` (`UniProtKB:B9EKE5`, 520 aa; alternative splice isoform `B9EKE5-2`) is the 1:1 murine ortholog of human `CATIP` (`UniProtKB:Q7Z7H3`) in `PANTHER:PTHR15505:SF3` (`PANTHER:PTN001435991`).
- Like human `CATIP`, mouse `Catip` combines an N-terminal globular `CATIP_N` domain with a conserved C-terminal RIIa-like dimerization/docking (`D/D`) helical bundle (`296..360`, carrying the invariant inter-helical turn proline `Pro327` aligned to human `Pro340`), followed in murid rodents by an ~160-aa low-complexity Asp/Glu-rich acidic C-terminal extension (`53.7%` `Asp/Glu` in `B9EKE5`, accounting for its ~59 kDa molecular mass) [source: file:interpro/panther/PTHR15505/PTHR15505-bioinformatics/RESULTS.md "In addition, `2` `SF3` leaves (`MOUSE:B9EKE5, RAT:M0RAU5`) append an extended low-complexity acidic C-terminal tail (`130–160` aa, `53.7%–56.9%` `Asp/Glu`) absent from human `Q7Z7H3` (`14` aa post-core tail)."].

## Direct Structural Characterization in Mouse Respiratory Motile Cilia (`PMID:40579595`)

- Although MGI historically assigned `GO:0003674` (`molecular_function`, `ND`, `GO_REF:0000015`, dated `20100202`) before `Catip` was experimentally studied, Zhao et al. (`PMID:40579595`, *Nat Struct Mol Biol* 2025) solved the cryo-EM structure of intact radial spoke 3 (`RS3`, `PDB:9D2F`) purified directly from mouse respiratory motile cilia [source: PMID:40579595 "In this study, we solve the cryo-EM structure of intact, full-length RS3 from mouse respiratory cilia."].
- Comparative proteomics of wild-type versus `Cfap61`-KO and `Ak7`-KO mouse axonemes together with atomic modeling proved that mouse `Catip` (`59 kDa`) is an integral component of the distal stalk of `RS3`, where its RIIa-like docking domain binds `C10orf53`, `Prkar2a`, `Akap14`, and the hook-shaped C-terminal helix of `Cfap91`, anchoring `Catip`'s flexibly positioned N-terminal functional domain into the radial spoke regulatory hub [source: PMID:40579595 "The distal part of the stalk is formed by C10ORF53 (10 kDa) that interacts with the N-terminal domain of MDH1B and the docking domains of both PRKAR2A (45 kDa) and CATIP (59 kDa), with a long α-helix buttressed into the hook-shaped C-terminal end of CFAP91"] [source: PMID:40579595 "Only the small segments that attach these two proteins to the RS3 stalk by interacting with CFAP91 and each other are clearly resolved (Fig. 4d and Extended Data Fig. 7c)."].

## Key Curation Decisions and Ortholog Harmonization

- **`GO:0003674` (`molecular_function`, `ND`, `GO_REF:0000015`)**: `REMOVE` with `nd_case: STALE`, quoting `PMID:40579595`, because direct cryo-EM and biochemical/proteomic characterization in mouse respiratory cilia establishes mouse `Catip` as a docking/scaffolding subunit (`NEW` `GO:0030674` `protein-macromolecule adaptor activity`) anchored in `RS3` (`NEW` `GO:0120335` `radial spoke 3` and `NEW` `GO:0031514` `motile cilium`).
- **Harmonization with human `CATIP` (`Q7Z7H3`)**:
  - `GO:0044782` (`cilium organization`, `IBA`/`ISO`/`ISS`): `ACCEPT`.
  - `GO:0030041` (`actin filament polymerization`, `IBA`/`ISO`/`ISS`): `MODIFY` to `GO:0030837` (`negative regulation of actin filament polymerization`).
  - `GO:0015629` (`actin cytoskeleton`, `ISO`/`ISS`): `ACCEPT`.
  - `GO:0005856` (`cytoskeleton`, `IEA`) and `GO:0005737` (`cytoplasm`, `IEA`/`ISO`/`ISS`): `TOO_GENERAL` (entailed by `GO:0015629` `actin cytoskeleton` and `GO:0120335` `radial spoke 3` / `GO:0031514` `motile cilium`).
  - `GO:0005634` (`nucleus`, `IEA`/`ISO`/`ISS`) and `GO:0005886` (`plasma membrane`, `IEA`/`ISO`/`ISS`): `MARK_AS_OVER_ANNOTATED` (propagated from transient `V5-`/`EGFP-CATIP` overexpression artifacts in `PMID:24475127`; consistent with `PTHR15505-review.yaml` scoping `GO:0005886` to `PTHR15505:SF1`).
