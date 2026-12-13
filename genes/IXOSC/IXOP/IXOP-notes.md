# IXOP notes

## 2026-12-06 de novo review

- Fetched the reviewed I. scapularis UniProtKB entry `B7Q052` as `IXOP` with
  `just fetch-gene IXOSC B7Q052 --alias IXOP`. The resulting GOA seed has one
  UniProtKB-SubCell row for `GO:0005576` extracellular region, and UniProt does
  not assign this entry to a PANTHER family.

- The Falcon/perplexity deep-research recipe did not emit a provider research
  file in this environment because neither provider was available to the wrapper
  at run time. This pass therefore used the B7Q052 Swiss-Prot record and the
  reviewed YY-39 donor record `Q4PMW1`.

- B7Q052 has no direct linked functional publication in UniProt. Its
  anti-hemostatic function, salivary-gland tissue specificity, RGD motif and
  extracellular-location assertions are similarity transfers from the
  experimentally characterized I. scapularis paralog ixodegrin YY-39.

- Tang et al. directly tested synthetic YY-39 and reported platelet
  aggregation inhibition, GPIIb/IIIa binding and activity in two thrombosis
  models. The cached Tang abstract does not state whether a refolded peptide
  was assayed or whether an RGD-to-RGE control abolished integrin binding, so I
  kept B7Q052 as a paralogous ISS transfer from Q4PMW1. Q4PMW1 itself
  currently has only a `GO:0005576` extracellular-region row, so these
  functional IXOP predictions transfer from Q4PMW1's Swiss-Prot FUNCTION text
  and PMID:25152502 rather than from donor GO annotations.

- I added ISS-style `NEW` rows for `GO:0005178` integrin binding and
  `GO:1900047` negative regulation of hemostasis rather than IDA rows, because
  the reviewed Swiss-Prot record supports the same predicted function for the
  RGD-containing mature chain but no accessible paper directly assays B7Q052.
  This is a paralogous transfer within I. scapularis, not an orthology
  inference, so the review treats the Q4PMW1 evidence as predictive even though
  both 60-residue precursors conserve the ixodegrin cysteine scaffold and the
  same RPPRGDD sequence around the RGD cell-attachment motif.

- Following the Aedes Aegyptin and Anopheles D7 reviews, the host platelet
  process should not be recorded as `GO:0090331` negative regulation of
  platelet aggregation on an I. scapularis gene product. The more general
  `GO:1900047` term records the taxon-compatible anti-hemostatic host outcome,
  and `GO:0035821` modulation of process of another organism records that the
  predicted salivary peptide effector acts on a host process rather than a tick
  process.

- B7Q052 carries the UniProt `Toxin`, `Hemostasis impairing toxin` and
  `Platelet aggregation inhibiting toxin` keywords, but I did not add
  `GO:0090729` toxin activity from keyword assignment alone. The similarity
  evidence is enough for the predicted anti-hemostatic effector function, but
  not for a stronger assertion that IXOP initiates a pathogenic state in the
  host.
