# RIPR manual review notes

Deep research via `perplexity-lite` was attempted first, but the wrapper reported that the Perplexity
provider was unavailable and no `RIPR-deep-research-perplexity-lite.md` file was written. I therefore
reviewed the local UniProt record, GOA export, the cached primary papers cited by GOA, and the already
merged RH5 and CyRPA partner reviews.

## Evidence synthesis

- PMID:21909261 is full text and is the discovery paper for PFC1045c/PfRipr. It purified the
  PfRh5-containing culture-supernatant complex, identified PfRipr peptides by mass spectrometry, showed
  PfRh5/PfRipr co-immunoprecipitation from schizonts and culture supernatants, placed PfRipr in
  micronemes before invasion, and showed that antibodies to PfRipr block merozoite invasion.
- PMID:25583518 is full text and expands the complex to RH5, PfRipr and CyRPA. It co-immunoprecipitated
  all three native proteins, showed co-elution of all three at about 200 kDa in parasite lysates and
  culture supernatants, and imaged all three proteins at the nonpermeabilized apical surface of invading
  merozoites. Its model that CyRPA is GPI-anchored was revised later, so the review keeps the surface and
  complex evidence but does not cite the GPI-anchor claim.
- PMID:27374406 is abstract-only in the cache. The abstract verifies that conditional loss of PfRipr or
  CyRPA blocks growth because merozoites cannot invade erythrocytes, and that PfRipr, CyRPA and RH5
  colocalize at the junction between merozoites and erythrocytes during invasion. It does not expose the
  full-text localization behind GOA's microneme row.
- PMID:27692771 is abstract-only in the cache. The abstract supports a strain-transcending growth
  inhibition phenotype for antibodies against recombinant 3D7 PfRipr, but not the GOA
  microneme-lumen row.
- PMID:28186186 is full text and resolves the direct interaction logic: P113 and CyRPA bind RH5 directly,
  CyRPA binds RIPR directly, RIPR does not bind RH5 directly, and CyRPA can recruit RIPR into an RH5
  complex in the AVEXIS add-in experiment.
- PMID:30542156 is abstract-only in the cache. The abstract verifies that cryo-EM resolved the
  RH5-CyRPA-Ripr invasion complex and that binding to host cells occurs through insertion of RH5 and
  Ripr into host membranes.

## GO decisions

- The six `GO:0005515` protein-binding rows all reflect true complex association or the direct
  CyRPA-Ripr interface, but they are uninformative as molecular functions. The RH5/CyRPA/PfRipr complex
  is a reproducible cellular component, so the specific information belongs in the `GO:0032991` row
  refined to an NTR for the RH5-CyRPA-Ripr invasion complex.
- PfRipr is not the scaffold of the invasion complex. The 2017 direct-binding work and the 2019 cryo-EM
  abstract both point to CyRPA as the bridging subunit, so the CyRPA review is the right place for
  `GO:0140378` protein complex scaffold activity.
- `GO:0044409` symbiont entry into host is correct but broad. RH5 and CyRPA already refine the same
  Plasmodium red-cell invasion biology to `GO:0085017` entry into host cell by a symbiont-containing
  vacuole, which also fits PfRipr.
- `GO:0020009` microneme and `GO:0034494` microneme lumen are both retained: the former records the
  experimentally observed apical secretory organelle and the latter captures the soluble topology implied
  by PfRipr's signal peptide and lack of an anchor.
- The PANTHER fetch placed O97302 in `PTHR24038:SF11`, a broad stabilin/integrin-like subfamily that
  does not name Ripr; `just paint-losses PLAF7 RIPR` reported that O97302 is not a leaf of the PTHR24038
  tree. A PAINT follow-up would need a Ripr/apicomplexan-specific node before it could propagate the
  microneme and erythrocyte-entry biology.
