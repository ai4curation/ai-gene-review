# XRCC1 review notes

## 2026-11-29

- PANTHER `PTHR11370` contains two reviewed human entries: XRCC1/`P18887`
  in subfamily `PTHR11370:SF5` and the short XRCC1 N-terminal
  domain-containing protein XNDC1N/`Q6ZNB5` in `PTHR11370:SF4`.
  The other reviewed proteins fetched for the family are mouse, rat, Chinese
  hamster, and Arabidopsis XRCC1 orthologs; XNDC1N is not a leaf in the current
  PAINT tree and receives no PAINT model annotations in its UniProt record.
- Falcon and Perplexity deep research were unavailable in this checkout, so
  the review used manual primary-paper notes from the cached GOA references,
  the UniProt records, the PANTHER family metadata, and the Reactome event
  summaries.
- XRCC1 is a nuclear scaffold for base-excision and single-strand-break repair.
  It binds PARylated PARP1/PAR at DNA damage sites, binds damaged nicked DNA,
  and organizes POLB, LIG3, PNKP, APTX, and APLF around the break rather than
  catalyzing the repair chemistry itself.
- The GOA table includes many bare `GO:0005515` IPI rows for known XRCC1
  repair partners and for high-throughput screen hits. The rows were preserved
  one-to-one with their `WITH/FROM` partners but the generic protein-binding
  term was removed under the bare-binding policy.
- The Ensembl Compara telomere and ERCC4-ERCC1-complex rows are inconsistent
  with the XRCC1 scaffold literature and appear to be electronic
  over-propagations from a mouse Xrcc1 source row rather than experimentally
  supported human XRCC1 roles.
- XNDC1N carries only the N-terminal XRCC1-like domain, lacks XRCC1's central
  and C-terminal BRCT domains and CK2-phosphorylated FHA docking region, and
  has no curated UniProt function. Its InterPro2GO repair rows were therefore
  treated as over-propagations from a domain that is insufficient to infer the
  XRCC1 scaffold.
