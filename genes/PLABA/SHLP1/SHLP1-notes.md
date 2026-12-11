# PLABA SHLP1 notes

## 2026-12-11

- `just fetch-gene PLABA SHLP1` seeded the P. berghei ANKA SHLP1 review for
  Swiss-Prot `A0A509AQU3`, PlasmoDB locus `PBANKA_1332400`, and PANTHER
  family `PTHR46546`.
- `PMID:23434509` was initially cached as abstract-only after PMC returned
  HTTP 429. The AI review flagged that this open-access article should be
  re-fetched rather than quoted via `supporting_text_fulltext`; rerunning the
  enhanced PMC fetch cached full XML text for `PMCID:PMC3617505`.
- Patzewitz et al. expressed SHLP1-GFP from the endogenous `shlp1` locus and
  found that the protein colocalizes with ER-tracker Red in trophozoites,
  schizonts, female gametocytes and ookinetes. Carbonate fractionation
  recovered much of the SHLP1-GFP signal in the peripheral-membrane fraction.
  Together with the predicted signal peptide and absence of a transmembrane
  segment, the row for generic extrinsic membrane association is better
  refined to `GO:0042406` extrinsic component of endoplasmic reticulum
  membrane; the carbonate-insoluble pool keeps SHLP1's exact topology open.
- SHLP1-GFP hydrolyzed the artificial phosphatase substrate MFP after
  immunoprecipitation from parasite lysates and resisted okadaic acid and
  microcystin-LR. The native SHLP1 substrate is unknown, so the existing broad
  `GO:0016791` phosphatase activity row is the best-supported molecular
  function.
- Deleting `shlp1` reduced ookinete conversion and produced mature ookinetes
  whose apical micronemes were missing or markedly reduced by TEM. QuickGO's
  `GO:0020009` microneme ancestors do not include `GO:0030141` secretory
  granule, so the existing `GO:0033363` row points at the wrong vesicle branch
  and is modified to `GO:0016050` vesicle organization.
- The deleted parasites can cross the A. gambiae L3-5 midgut epithelium but
  fail to form oocysts there, while ookinetes that bypass the midgut by direct
  hemocoel injection can produce infectious sporozoites. That supports a real
  but positional developmental phenotype, so `GO:0044129` positive regulation
  of development of symbiont in host is modified to non-regulatory
  `GO:0044114` development of symbiont in host.
- `just paint-losses PLABA SHLP1` reported that `A0A509AQU3` is not a leaf of
  the local PTHR46546 tree, so losses could not be checked. No IRD or IKR was
  found on the SHLP1 lineage. Candidate PAINT follow-up is to add SHLP1 as a
  Plasmodium leaf and review whether a broad phosphatase activity IBD belongs
  on the SHLP1 subfamily; the P. berghei enzyme hydrolyzes MFP, but no direct
  physiological substrate has been identified.
