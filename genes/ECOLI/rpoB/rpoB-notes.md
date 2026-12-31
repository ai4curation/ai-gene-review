# rpoB (E. coli K-12) notes

## 2026-11-13 annotation review

Reviewed every GOA row against the UniProt record (experimental CC statements,
ECO:0000269) and the cached publications for each cited PMID. No deep-research
provider report was generated for this gene; claims rest on UniProt and the
cached papers.

Cross-subunit policy, applied identically to rpoA, rpoB, rpoC and rpoZ in
E. coli K-12 and P. putida KT2440 (see projects/PROTEIN_COMPLEX_FUNCTIONS.md):

- DNA-directed RNA polymerase activity (GO:0003899) is a core function only of
  the beta and beta-prime active-centre subunits, recorded with contribution
  semantics because neither is active alone. On alpha and omega the
  complex-level activity is MARK_AS_OVER_ANNOTATED. GO:0034062 on beta/beta' is
  MODIFY to the specific GO:0003899.
- Alpha's core function is protein dimerization (assembly platform); omega's is
  bacterial-type RNA polymerase core enzyme binding (latching beta-prime).
- ComplexPortal holoenzyme rows: complex membership (GO:0000345) and
  transcription initiation are accepted (omega initiation kept as non-core).
  Regulon-level physiology (iron homeostasis, heat response, nitrate
  assimilation, motility, flagellum assembly, biofilm, envelope stress) and
  regulation of initiation are MARK_AS_OVER_ANNOTATED: the specificity in each
  cited paper belongs to a sigma factor or regulator
  [source: PMID:28666008 "The promoter selectivity of Escherichia coli RNA polymerase (RNAP) is determined by the sigma subunit."].
  GO:0008023 (a factor complex that acts on RNAP) is over-annotated for an RNAP
  subunit. Antitermination is kept as non-core: RNAP is part of the processive
  antitermination complex [source: PMID:28452979 "render elongating RNA polymerase termination-resistant"].
- Bare protein binding rows are removed under the protein-binding policy.
- Membrane (HDA, blue-native complexome) is over-annotated; RNAP has no
  membrane anchor.

Regulation of elongation (GO:0032784) is kept as non-core for beta and
beta-prime because pausing is intrinsic to the active centre
[source: PMID:26132790 "Pausing is thus an intrinsic property of RNAP augmented by sequence context"].

## 2026-12-15 PANTHER 19.0 IBA Phylogenetic Context Audit
- Generated `rpoB-phylo.yaml` (`PANTHER:PTHR20856`, 498 leaves across 141 species; `rpoB` / `UniProtKB:P0A8V2` at leaf `PTN000466111` in `PTHR20856:SF20`, 5 steps below LUCA family root `PTN000465875` and 4 steps below Eubacteria speciation node `PTN000466095` across 0 duplications, path lengths 0.585 / 0.319).
- Added structured `propagation_review` and verbatim `rpoB-phylo.yaml` quotes (cross-referencing `interpro/panther/PTHR20856/PTHR20856-review.yaml`) on all 4 GOA `IBA` rows:
  - `GO:0000345` (`cytosolic DNA-directed RNA polymerase complex`, Eubacteria node `PTN000466095`, sole seed `UniProtKB:P0A8V2`, the target itself): `ACCEPT` (`NO_FAILURE_CORE`; sound bacterial clade node grounded on *E. coli* `rpoB`'s own experimental `IPI` structures while encoding phylogenetic inheritance across the 34-leaf bacterial clade).
  - `GO:0003899` (`DNA-directed RNA polymerase activity`, `contributes_to`, LUCA root `PTN000465875`, 6 eukaryotic Pol I/II/III subunit-2 seeds including `PomBase:SPAC23G3.01` `rpb2` at 24% identity over 911 aligned columns): `ACCEPT` (`NO_FAILURE_CORE`).
  - `GO:0006352` (`DNA-templated transcription initiation`, Eubacteria node `PTN000466095`, sole seed `UniProtKB:P0A8V2`, the target itself): `ACCEPT` (`NO_FAILURE_CORE`; grounded on *E. coli* `rpoB`'s own `IDA` initiation rows while `PTN000466095` encodes bacterial-clade inheritance).
  - `GO:0006354` (`DNA-templated transcription elongation`, LUCA root `PTN000465875`, 5 eukaryotic Pol I/II subunit-2 seeds including human `UniProtKB:P30876` `POLR2B` at 24% identity over 915 aligned columns): `ACCEPT` (`NO_FAILURE_CORE`).

## 2026-12-27 Re-check of over-annotated calls
- GO:0008023 transcription elongation factor complex: changed from MARK_AS_OVER_ANNOTATED
  to REMOVE. The term is defined for RNA polymerase II and GO restricts it to Eukaryota;
  the earlier reason quoted the definition without "II". The row comes from Complex Portal
  CPX-5674, recorded as a source defect.
- GO:2000142 regulation of initiation (3 rows): left as MARK_AS_OVER_ANNOTATED. The evidence that
  changed this call for alpha, beta-prime and omega (UP elements, CAP, ppGpp site) is not about beta.
