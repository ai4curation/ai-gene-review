# Salp14 notes

## 2026-12-06 de novo review

- Fetched the reviewed I. scapularis entry `Q95WY7` with `just fetch-gene
  IXOSC Q95WY7 --alias Salp14`. The GOA seed has one row, `GO:0005576`
  extracellular region from the UniProtKB-SubCell `Secreted` mapping.

- Q95WY7 has CDD `cd23501` TSLPI_Salp14_NTD, InterPro `IPR011694`
  Ixonnexin-like and Pfam `PF07771` TSGP1 signatures, but no UniProt PANTHER
  cross-reference. Salp14's absent IBA rows therefore reflect a PANTHER
  classification gap rather than a PAINT propagation gap.

- `just deep-research IXOSC Salp14 --provider perplexity-lite` could not run in
  this runtime because the wrapper reported `Provider 'perplexity' not
  available. Available: claude_code`. This review was therefore built manually
  from the Q95WY7 Swiss-Prot entry, the abstract-only older Salp14 primary
  papers and the full-text 2021 biochemical paper.

- The 2002 Narasimhan et al. paper directly supports Salp14 as an
  anticoagulant in human plasma and as a full-length factor Xa inhibitor, so
  this review adds `GO:0004867` serine-type endopeptidase inhibitor activity.
  QuickGO searches for factor Xa inhibitor and coagulation factor Xa did not
  find a factor-Xa-specific inhibitor term. The newer Denisov et al. paper
  refines the mechanism for Salp14's basic C-terminal tail: full-length Salp14
  and the D70-L104 peptide delay thrombin generation and inhibit factor V
  activation and/or early prothrombinase activity, while the peptide does not
  inhibit factor Xa amidolytic activity directly.

- As in the sibling Aegyptin, YY-39 and IXOL reviews, this review uses
  `GO:1900047` negative regulation of hemostasis rather than more specific
  vertebrate-restricted blood-coagulation or platelet-aggregation regulation
  terms for an I. scapularis gene product.

- Denisov et al. also showed that recombinant Salp14 inhibits the lectin
  complement pathway. The review adds `GO:0001869` for that direct complement
  effect but does not add `GO:0001848` complement binding, because the full
  paper notes that the binding mode and structural determinants for MBL remain
  elusive for the TSLPI-Salp14 family.

- The review does not add `GO:0140106` hematophagy. The adult RNAi paper
  silenced salp14 together with paralogs and found reduced feeding, while the
  nymphal RNAi paper found no engorgement-weight effect from reducing
  Salp14-family expression, so direct Salp14 involvement in blood feeding is
  less certain than the secreted anticoagulant and lectin-complement
  activities.
