# YY-39 notes

## 2026-12-06 de novo review

- Fetched the reviewed I. scapularis UniProtKB entry `Q4PMW1` with
  `just fetch-gene IXOSC YY-39 --uniprot-id Q4PMW1` because the record has no
  `GN` line. The resulting GOA seed has one UniProtKB-SubCell row for
  `GO:0005576` extracellular region, and UniProt does not assign this entry to
  a PANTHER family.

- The ixodegrin search found three reviewed I. scapularis Swiss-Prot records:
  `Q4PMW1` YY-39, `Q4PMX3` ixodegrin-like peptide and `B7Q052` ixodegrin-like
  peptide. `Q4PMW1` is the experimentally characterized family member; the
  other two I. scapularis records have platelet-inhibitor function statements
  by similarity to `Q4PMW1`, so this one-gene PR reviews only YY-39.

- The Falcon/perplexity deep-research recipe did not emit a provider research
  file in this environment, so this pass used manual primary-literature review
  of PMID:25152502 and the Q4PMW1 UniProt record.

- PMID:25152502 is abstract-only in the local cache. The abstract is still
  sufficient for the two added rows: it reports that synthetic YY-39 inhibited
  platelet aggregation induced by ADP, thrombin and thromboxane A2, and that
  YY-39 bound purified GPIIb/IIIa in a dose-dependent manner.

- I added `GO:0005178` integrin binding and `GO:0090331` negative regulation of
- I added `GO:0005178` integrin binding and `GO:1900047` negative regulation of
  hemostasis. The more platelet-specific `GO:0090331` negative regulation of
  platelet aggregation names the host platelet process directly; the
  taxon-compatible hemostasis term follows the precedent from Aedes Aegyptin and
  the Anopheles D7 proteins.

- Q4PMW1 carries the UniProt `Toxin`, `Hemostasis impairing toxin` and
  `Platelet aggregation inhibiting toxin` keywords, but I did not add
  `GO:0090729` toxin activity from the abstract-only 2015 paper. The available
  text supports direct integrin binding, platelet-aggregation inhibition and
  downstream antithrombotic activity, but does not show that YY-39 initiates a
  pathogenic state in the host.
