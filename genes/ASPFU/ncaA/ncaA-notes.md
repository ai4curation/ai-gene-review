# ncaA notes

## Summary

`ncaA` / `AFUA_6g08010` encodes the nuclear coactivator of AtrR. Paul et
al. found NcaA in AtrR-TAP purifications, confirmed the association by
NcaA-3xHA coimmunoprecipitation with AtrR-TAP
[source: PMID:36374043 "Only when both the NcaA-3×HA-tagged allele and the AtrR-TAP fusion were present was coimmunoprecipitation seen"], and localized a
C-terminal NcaA-GFP fusion to Hoechst-stained nuclei
[source: PMID:36374043 "The NcaA-GFP fusion protein was found to be localized to the nucleus in A. fumigatus hyphae"].

ncaA deletion gave a modest but reproducible increase in voriconazole
susceptibility and reduced drug induction of `abcG1` from about 3.5-fold to
about 2-fold, but it did not affect `cyp51A` or `atrR` induction
[source: PMID:36374043 "Loss of ncaA failed to impact expression of either cyp51A or atrR"]. The most defensible new GO terms are therefore `GO:0003713
transcription coactivator activity` and the broad positive RNA polymerase II
transcriptional-regulation process. I am not adding an azole-resistance or
ergosterol-biosynthesis process term because the voriconazole phenotype is
partial and the sterol target gene `cyp51A` was not detectably NcaA-dependent in
this assay.

## Curation decisions

- Accept both `GO:0005634 nucleus` rows. The experimental row is directly
  supported by the NcaA-GFP microscopy experiment, and the UniProtKB-SubCell IEA
  row maps UniProt's experimentally supported subcellular-location statement to
  the same term.
- Add `GO:0003713 transcription coactivator activity` from the combination of
  AtrR copurification/coimmunoprecipitation and the `ncaA` deletion effect on
  `abcG1` transcript induction.
- Add `GO:0045944 positive regulation of transcription by RNA polymerase II` as
  the process output of that coactivator activity.
