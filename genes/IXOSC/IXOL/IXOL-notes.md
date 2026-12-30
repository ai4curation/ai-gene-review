# IXOL notes

## 2026-12-06 de novo review

- Fetched the reviewed I. scapularis UniProtKB entry `Q4PMX3` as `IXOL` with
  `just fetch-gene IXOSC Q4PMX3 --alias IXOL`. The resulting GOA seed has one
  UniProtKB-SubCell row for `GO:0005576` extracellular region, and UniProt does
  not assign this entry to a PANTHER family.

- `just deep-research-falcon IXOSC IXOL --fallback perplexity-lite` did not
  emit a provider research file in this environment because neither provider
  was available to the wrapper at run time. This pass therefore used the Q4PMX3
  Swiss-Prot record, the abstract-only 2006 salivary-gland transcript catalog,
  the abstract-only Tang et al. primary paper for YY-39, and the reviewed YY-39
  donor record `Q4PMW1`.

- Q4PMX3 has no direct linked functional publication in UniProt. Its
  anti-hemostatic function, salivary-gland tissue specificity, RGD motif and
  extracellular-location assertions are similarity transfers from the
  experimentally characterized I. scapularis ixodegrin YY-39. Q4PMX3 and the
  tested Q4PMW1/YY-39 donor are 54/60 residues identical across the precursor
  and 35/39 residues identical across the predicted mature chain; all six
  cysteines align, and both peptides retain an RGD motif at precursor residues
  49 to 51.

- I added ISS-style `NEW` rows for `GO:0005178` integrin binding and
  `GO:1900047` negative regulation of hemostasis rather than IDA rows, because
  the reviewed Swiss-Prot record and Tang et al.'s abstract support the same
  predicted function for the RGD-containing mature chain but no accessible
  paper directly assays Q4PMX3. Tang et al. show that YY-39 binds purified
  GPIIb/IIIa and blocks platelet adhesion to soluble collagen, but the
  abstract does not report a RGD-substitution test.

- Following the Aedes Aegyptin and Anopheles D7r2 reviews, the host platelet
  process should not be recorded as `GO:0090331` negative regulation of
  platelet aggregation on an I. scapularis gene product because `GO:0090331`
  and its parent `GO:0070527` platelet aggregation are constrained to
  Vertebrata. The Aegyptin review's QuickGO term-id comparator queries found
  GO:1900047 rows on Aedes and Anopheles proteins, supporting GO:1900047 as
  the taxon-compatible arthropod salivary anti-platelet term. The D7L1 review
  was not used as a precedent for this anti-platelet call. `GO:0035821`
  modulation of process of another organism was also considered but not added
  because Q4PMX3 itself has not been assayed.

- Q4PMX3 and Q4PMW1 were both cloned from I. scapularis salivary-gland cDNA
  libraries in the same transcript-catalog study, but Q4PMX3 was cloned from
  strain Is-all-306 and maps to EMBL DQ066000 while Q4PMW1 was cloned from
  strain Is-all-979 and maps to EMBL DQ066012. This review uses the cautious
  ISS action for the Q4PMW1-to-Q4PMX3 functional transfer until the two entries
  can be resolved as separate same-species loci or strain alleles.

- Q4PMX3 carries the UniProt `Toxin`, `Hemostasis impairing toxin` and
  `Platelet aggregation inhibiting toxin` keywords, but I did not add
  `GO:0090729` toxin activity from keyword assignment alone. The similarity
  evidence is enough for the predicted anti-hemostatic effector function, but
  not for a stronger assertion that IXOL initiates a pathogenic state in the
  host.
