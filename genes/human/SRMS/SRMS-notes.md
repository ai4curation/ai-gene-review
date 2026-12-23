# SRMS review notes

## 2026-12-23 review (AI, mTORC1 regulators batch)

Sources read:
- `SRMS-uniprot.txt` (Q9H3Y6): function, catalytic activity, subunit, location (punctate cytoplasmic), Tyr-380
  autophosphorylation, K258M and W223A mutants.
- Cached publications: PMID:23822091 (DOK1 substrate, N-terminal autoregulation; abstract only), PMID:29496907
  (phosphoproteomics, vimentin/Sam68; abstract only), PMID:25897081 (BRK Tyr-447 phosphorylation; full text),
  PMID:35927303 (OTUB1 Y26, Raptor stabilisation; abstract only), PMID:32296183 (HuRI).
- Reactome R-HSA-8849472 title from HEAD cache; R-HSA-8849102 not cached (left TODO; reactome.org blocked).
- No PubMed searches beyond the cached set; no deep-research file.

Decisions:
- Tyrosine kinase activity (5), non-membrane spanning PTK (2), ATP binding, peptidyl-tyrosine phosphorylation ACCEPT.
- Protein kinase activity (IEA) TOO_GENERAL.
- Protein binding DOK1, NCK2 REMOVE.
- Cytoplasm (3) and cytosol (2) KEEP_AS_NON_CORE: punctate structures of unknown identity; cytosol plausible (kinase-dead
  mutant diffuse) but not shown.
- RTK signaling (IBA), Reactome negative regulation of signal transduction (PTK6 Y447), autophosphorylation, positive
  regulation of TORC1 signaling (OTUB1/Raptor, shared with SRC) KEEP_AS_NON_CORE.
- IBA signaling receptor binding, plasma membrane and cell differentiation UNDECIDED (doubt: SRMS lacks the myristoyl
  anchor and has no reported receptor partner or differentiation role; tree unreadable, nodes not judged).

mTORC1 link is weak: one abstract-level report (OTUB1 Y26 phosphorylation by SRC and SRMS stabilises Raptor).
