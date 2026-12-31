# RECQL review notes

## 2026-11-29 manual RecQ-family review

`just deep-research-falcon human WRN --fallback perplexity-lite` failed before provider output because the local
deep-research configuration exposed only `claude_code`, not `falcon` or `perplexity`. I therefore used the fetched
GOA/UniProt records, the cached RECQL primary papers, and the PTHR13710 PAINT context directly.

- RECQL1 is a soluble nuclear RecQ-family DNA helicase. The original human Q1/RECQL cloning and localization
  papers were retained as generic family/localization support, while the direct activity calls were grounded in
  biochemical RECQL1 work and the RECON syndrome paper, where the A459S disease variant "compromised its ATPase,
  helicase, and fork restoration activity" [PMID:35025765].
- The clearest core process is replication-fork remodeling and restart after topoisomerase-associated damage.
  Electron microscopy after camptothecin washout showed that RECQL1-depleted cells failed to resolve regressed
  forks, supporting the row for replication fork processing [source: PMID:23396353 "RECQ1 is essential to restart reversed forks"].
- PAINT homologous-recombination inheritance was kept as a secondary RecQ repair context rather than made core:
  RECQL1 is required for repair of topoisomerase-poison damage [source: PMID:35025765 "repair DNA damage induced by exposure to topoisomerase poisons"], but the BLM/WRN branch supplies the strongest canonical HR biology.
- Bare protein-binding IPI rows to PARP1, RMI1 and screen hits were removed under the project protein-binding
  policy; PARP1 is important mechanistic context for fork restart, but `GO:0005515` itself does not capture that
  function.
- The PANTHER cytoplasm inheritance was removed. The human RECQL1 record and direct sources put the reviewed
  protein in the nucleus, so the row looked like cross-subfamily transfer from other RecQ paralogs rather than
  a supported RECQL1 cytoplasmic pool.
- The RECQL DNA/DNA annealing row was retained on direct RECQL1 evidence, but its source PMID:19177149 is a
  RECQL4 biochemical paper. The row now records a `WRONG_REFERENCE` source defect asking GO Central to check
  PMID:19151156 or PMID:35025765 as candidate RECQL1 supporting references.
