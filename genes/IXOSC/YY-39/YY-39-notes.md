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
  platelet aggregation. I did not add a broader blood-coagulation or thrombosis
  process row because the rat arteriovenous shunt and mouse tail thrombosis
  experiments are in vivo consequences of platelet inhibition rather than the
  direct process YY-39 executes.
