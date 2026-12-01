# APP curation notes

## Scope

- Reviewed `A0A144A2H0` / `PF3D7_1454400`, UniProt mnemonic `AMPP_PLAF7`.
- `just fetch-gene PLAF7 APP` seeded 23 GOA rows and fetched `PMID:17895246`,
  `PMID:19574214` and `PMID:27462122`; all three publication caches are
  abstract-only, so the review quotes only their abstracts or the cached
  Swiss-Prot record.
- `just fetch-gene-pmids PLAF7 APP` confirmed the three seeded PMIDs were
  already cached.
- `just paint-losses PLAF7 APP` reported no IRD or IKR on the PLAF7 APP
  lineage.
- `just mod-description-deep-research PLAF7 APP` skipped because `PLAF7` has no
  configured MOD provider.
- `just deep-research-falcon PLAF7 APP --fallback perplexity-lite` failed:
  Falcon was not available in the local deep-research wrapper and the Perplexity
  fallback provider was also unavailable. I therefore used the cached primary
  publication abstracts and the Swiss-Prot record directly.

## Evidence synthesis

Dalal and Klemba `PMID:17895246` localized four parasite aminopeptidases and, on
abstract-level text, already assign PfAPP to proline-containing peptide
catabolism in both the food vacuole and cytosol.

Ragheb et al. `PMID:19574214` sharpened that model with recombinant PfAPP
biochemistry: the abstract identifies APP as a metalloenzyme, states that PfAPP
is most active with Mn(II), places it in the food vacuole and cytosol, and shows
efficient X-Pro hydrolysis of bradykinin and two globin pentapeptides at acidic
and slightly basic pH.

Drinkwater et al. `PMID:27462122` is the structure/substrate-fingerprint paper.
The abstract ties PfAPP to the final metalloaminopeptidase step of hemoglobin
digestion and says the enzyme can remove any residue immediately before proline.
UniProt curates the same paper for PfAPP crystal structures with the Mn(2+)
cofactors.

## Annotation decisions

- The three experimental `GO:0004177` rows and the ARBA/EC IEA row are correct
  but general; they are all refined to the existing exact term
  `GO:0070006 metalloaminopeptidase activity`.
- The direct `GO:0005737 cytoplasm` rows are refined to `GO:0005829 cytosol`
  because the abstract evidence itself resolves the soluble non-vacuolar pool.
  The ARBA/UniProtKB-SubCell cytoplasm row is kept as `TOO_GENERAL`, following
  the eukaryotic cytoplasm policy for propagated keyword rows.
- `GO:0005775 vacuolar lumen` and `GO:0020020 food vacuole` are both retained:
  food vacuole captures the parasite digestive organelle, while vacuolar lumen
  captures the soluble lumenal site of PfAPP activity.
- `GO:0006508 proteolysis` is refined to `GO:0042540 hemoglobin catabolic
  process`, matching the treatment of the generic proteolysis row in the PMII
  review.
- PANTHER family `PTHR43763` covers Xaa-Pro aminopeptidases including PfAPP
  (`PTHR43763:SF6`), but this checkout has no PAINT file for the family and
  current GOA has no IBA on PfAPP. A candidate PAINT request is to seed
  metalloaminopeptidase activity and manganese ion binding for the conserved
  Xaa-Pro aminopeptidase clade, while avoiding propagation of Plasmodium
  food-vacuole hemoglobin catabolism to mammalian cytosolic XPNPEP1-like
  orthologs.
