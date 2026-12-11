# ING2 review notes

Reviewed ING2 as the ING1/ING2-side PHD-finger reader in PTHR10333. The main
accepted activity is recognition of H3K4me3 in the Sin3-HDAC repressor complex;
TGF-beta/SMAD effects and spermatogenesis phenotypes were treated as contextual
biology rather than the conserved chromatin-reader core.

Falcon/perplexity deep research was unavailable in this checkout because only
the claude_code provider was installed, so this review was built manually from
the cached UniProt, GOA, PMID, Reactome and PAINT records plus the generated
PTHR10333 phylogenetic slices.

Key curation decisions:

- Bare `GO:0005515` protein binding was removed per the repository protein
  binding policy.
- The full-length ING2 nuclear, Sin3-type complex, chromatin organization and
  H3K4me3 reader rows were accepted.
- The plasma-membrane row from PMID:25578879 was marked as over-annotated
  because the assay localized a triple ING2 PHD-domain PI(5)P probe rather than
  endogenous full-length ING2.
- Mouse Ing2 ISS/IEA rows for spermatogenesis and male meiosis were kept as
  non-core; the more specific male germ-line stem-cell asymmetric division rows
  were marked over-annotated because the cached mouse paper supports meiotic
  progression and spermatogenesis rather than that exact stem-cell process.
- The PI(5)P binding row was narrowed from generic phosphoinositide binding to
  `GO:0010314` based on Gozani et al. 2003.
- SAP30/FAM60A-derived ComplexPortal rows were accepted where the Sin3-HDAC
  ING2 repression claim was true and annotated with source defects where the
  cited reference itself covered another Sin3 subunit.
