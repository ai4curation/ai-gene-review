# PLABA SHLP1 notes

## 2026-12-11

- `just fetch-gene PLABA SHLP1` seeded the P. berghei ANKA SHLP1 review for
  Swiss-Prot `A0A509AQU3`, PlasmoDB locus `PBANKA_1332400`, and PANTHER
  family `PTHR46546`.
- `PMID:23434509` was newly cached as abstract-only after PMC returned HTTP
  429. The review uses the abstract directly for the high-level ookinete,
  microneme, oocyst and female-gamete phenotype, and uses
  `supporting_text_fulltext` for snippets checked against the open-access Cell
  Reports PDF but not present in the local abstract-only cache.
- Patzewitz et al. expressed SHLP1-GFP from the endogenous `shlp1` locus and
  found that the protein colocalizes with ER-tracker Red in trophozoites,
  schizonts, female gametocytes and ookinetes. Carbonate fractionation
  recovered much of the SHLP1-GFP signal in the peripheral-membrane fraction
  and some in the integral-membrane fraction, so the existing ER and extrinsic
  membrane rows are supported but the exact topology remains open.
- SHLP1-GFP hydrolyzed the artificial phosphatase substrate MFP after
  immunoprecipitation from parasite lysates and resisted okadaic acid and
  microcystin-LR. The native SHLP1 substrate is unknown, so the existing broad
  `GO:0016791` phosphatase activity row is the best-supported molecular
  function.
- Deleting `shlp1` reduced ookinete conversion and produced mature ookinetes
  whose apical micronemes were missing or markedly reduced by TEM. Because the
  mutant ookinetes that did form retained gliding motility and could produce
  infectious sporozoites after direct hemocoel injection into mosquitoes, the
  high-level oocyst phenotype is downstream of ookinete microneme biogenesis.
- `just paint-losses PLABA SHLP1` reported that `A0A509AQU3` is not a leaf of
  the local PTHR46546 tree, so losses could not be checked. No IRD or IKR was
  found on the SHLP1 lineage. Candidate PAINT follow-up is to add SHLP1 as a
  Plasmodium leaf and review whether a broad phosphatase activity IBD belongs
  on the SHLP1 subfamily; the P. berghei enzyme hydrolyzes MFP, but no direct
  physiological substrate has been identified.
