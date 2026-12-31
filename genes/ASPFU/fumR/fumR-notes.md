# fumR notes

## Summary

`fumR` / `AFUA_8G00420` encodes a Zn2Cys6 transcription factor in the
chromosome-8 subtelomeric fumagillin/pseurotin supercluster. The same protein
was named `fapR` in Wiemann et al.; UniProt lists `fumR` as the primary name and
`fapR` as a synonym.

The direct `fumR` deletion paper is Dhingra et al. 2013. They generated a
targeted `fumR` replacement in `CEA17ku80`, checked transformants by PCR and
Southern blot, and found no obvious growth-rate or developmental defect in the
deletion strain. The transcriptional effect was specific and strong:
`Afu8g00370`, the PKS gene, had negligible expression at 48 h and 72 h in the
deletion background, and other predicted fumagillin-cluster genes were
minimally expressed as well [source: PMID:24116213 "Our results indicate that all genes were minimally expressed in the ∆fumR mutant compared to the wild type at both time points tested"]. Consistent with that expression loss, LC-MS detected
no fumagillin in the mutant [source: PMID:24116213 "Deletion of fumR resulted in complete absence of fumagillin production."].

The positive regulation rows are the most exact biological-process annotations.
The biosynthetic enzymes in this cluster make fumagillin and pseurotin A; FumR
is the cluster transcription factor that turns the genes on. Therefore the raw
`GO:1902086 fumagillin biosynthetic process` and
`GO:1900790 pseurotin A biosynthetic process` rows are modified to the existing
positive-regulation terms.

PMID:24082142 is abstract-only in the local cache because both PMC XML and HTML
fallbacks were blocked. Its abstract is nevertheless enough for the pseurotin
claim: the Wiemann et al. deletion panel across 29 adjoining genes found that
fumagillin and pseurotin are coregulated by the embedded regulatory gene even
though the two pathway's biosynthetic genes are noncontiguous.

Lin et al. 2013 did not functionally test FumR, but the paper is still relevant:
it established the authentic `fma` fumagillin gene cluster around `Afu8g00420`
by genetic and biochemical characterization of the PKS, acyltransferase, and
cryptic membrane-bound terpene cyclase that make the beta-trans-bergamotene
intermediate.

## Curation decisions

- Keep `GO:0000981 DNA-binding transcription factor activity, RNA polymerase
  II-specific`. No paper in the cache maps FumR binding sites, but the fungal
  Zn2Cys6 DNA-binding domain plus loss of cluster transcription after `fumR`
  deletion support the exact InterPro2GO molecular-function row. The same
  InterPro2GO mapping gives only generic `GO:0006355 regulation of
  DNA-templated transcription` on the process side; the Pol-II specificity of
  the molecular-function mapping is why that process row is modified to
  `GO:0006357 regulation of transcription by RNA polymerase II`.
- Keep `GO:0005634 nucleus` from UniProtKB-SubCell. The location is predicted by
  PROSITE-ProRule, but it is the expected active compartment for a eukaryotic
  DNA-binding transcription factor.
- Keep `GO:0008270 zinc ion binding` as non-core, because it is the structural
  cofactor of the Zn2Cys6 DNA-binding module rather than the main molecular
  activity.
- Do not add `GO:0045944 positive regulation of transcription by RNA polymerase
  II` in this pass. FumR is clearly a positive regulator of Pol-II-transcribed
  biosynthetic genes, but its direct binding sites have not been mapped and the
  more specific process rows already capture the sign on the fumagillin and
  pseurotin A pathways.
