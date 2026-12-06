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
  and the reviewed YY-39 donor record `Q4PMW1`.

- Q4PMX3 has no direct linked functional publication in UniProt. Its
  anti-hemostatic function, salivary-gland tissue specificity, RGD motif and
  extracellular-location assertions are similarity transfers from the
  experimentally characterized I. scapularis ixodegrin YY-39.

- I added ISS-style `NEW` rows for `GO:0005178` integrin binding and
  `GO:1900047` negative regulation of hemostasis rather than IDA rows, because
  the reviewed Swiss-Prot record supports the same predicted function for the
  RGD-containing mature chain but no accessible paper directly assays Q4PMX3.

- Following the Aedes Aegyptin and Anopheles D7 reviews, the host platelet
  process should not be recorded as `GO:0090331` negative regulation of
  platelet aggregation on an I. scapularis gene product. The more general
  `GO:1900047` term records the taxon-compatible anti-hemostatic host outcome.

- Q4PMX3 carries the UniProt `Toxin`, `Hemostasis impairing toxin` and
  `Platelet aggregation inhibiting toxin` keywords, but I did not add
  `GO:0090729` toxin activity from keyword assignment alone. The similarity
  evidence is enough for the predicted anti-hemostatic effector function, but
  not for a stronger assertion that IXOL initiates a pathogenic state in the
  host.
