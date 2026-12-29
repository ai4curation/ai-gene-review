# SIX1 notes

## 2026-12-08 manual review

- `just deep-research human SIX1 --provider perplexity` could not run in this workspace because the local
  research provider registry only exposed `claude_code`; no generated provider research file was created.
- SIX1 is the direct human seed for PTHR10390:SF13. Its best-supported core activity is as a sequence-specific
  Pol II homeodomain transcription factor that binds the MEF3/CIDEA-type SIX motif, forms EYA-containing
  coactivator complexes, and activates bound developmental enhancers. UniProt records the MYOG and CIDEA
  motif as `Binds the 5'-TCA[AG][AG]TTNC-3' motif present in the MEF3 element in the MYOG promoter and CIDEA
  enhancer`, and PMID:16670092 directly connected human SIX1 to SALL1 promoter binding and activation.
- The mouse one-to-one ortholog supports the conserved kidney, inner-ear and myogenic developmental rows.
  PMID:12783782 reports that mouse `Loss of Six1 leads to a failure of ureteric bud invasion into the
  mesenchyme`, so the metanephric/ureteric-bud rows are kept as core one-to-one transfers.
- PMID:17300925 supports Six1-dependent mesonephric-tubule formation and a cooperative Six1/Six4 role in
  metanephric Gdnf expression and ureteric-bud formation, but not later ureteric-bud branching rows.
- PMID:19027001 supports Six1-dependent olfactory epithelial proliferation in the single Six1 mutant; it
  leaves the Six4-alone epithelial-proliferation row unresolved because Six4 single mutants have no reported
  embryonic phenotype.
- PMID:15141091 and PMID:19497856 establish the BOR-relevant EYA arm of the bipartite SIX-EYA complex: the
  former assays Eya1-Six1 interaction defects in human BOR variants and the latter shows direct human SIX1-EYA2
  complex formation, EYA nuclear recruitment, DNA binding and transcriptional activation defects.
- PMID:30894749 adds a separate inflammatory repressor context in which NIK stabilizes SIX1/SIX2 and SIX
  proteins target a subset of inflammatory promoters while inhibiting RELA/RELB transactivation.
