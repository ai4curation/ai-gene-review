# Nt5e (mouse) review notes

- **`GO:0033198` response to ATP: one ISO row transfers from human ENPP1.** Its With/From is
  `UniProtKB:P22413` (ENPP1_HUMAN, checked against UniProt), the enzyme that *makes* the AMP CD73
  consumes, not an NT5E ortholog. The claim is independently carried by a second ISO row from human
  NT5E, so the row is kept as non-core and a `WRONG_WITH_FROM` `CHECK` (PROBABLE) is filed to MGI.

- **Nucleoplasm and cytosol marked as over-annotation.** Both are transfers of human annotations and
  cannot be reconciled with the curated GPI anchor and signal peptide; a shed, soluble CD73 exists but
  it is extracellular, not cytosolic. Not removed, because the human source rows could not be read.

- **ADP and ATP metabolic rows marked as over-annotation**: those steps belong to CD39/ENTPD1
  upstream. The human review marks the ATP row the same way.

- **`GO:0008198` ferrous iron binding left undecided**: a rat transfer with no readable donor
  evidence, against a curated binuclear zinc centre with its full ligand set on the record.

- `GO:0000166` nucleotide binding is kept as non-core here, where the human review marks it
  over-annotation, for consistency with the other nucleotide-handling enzymes in this batch
  (Nt5c1a, Ada, Adss1, Adss2, Impdh1, Ampd1): a true but uninformative substrate-binding row.

- The plasma-membrane IDA row is keyed to PMID:11375348, an adipocyte fractionation study in which
  5'-nucleotidase is the conventional plasma-membrane marker; only the abstract is cached, so the
  curator's call is deferred to.
