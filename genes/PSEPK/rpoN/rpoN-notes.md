# rpoN (PP_0952, P0A171) review notes

- Sources: existing Falcon deep research (`rpoN-deep-research-falcon.md`), UniProt P0A171, cached literature.
- Role in the CbrA/CbrB-Crc/Hfq catabolite control module: sigma-54 is the promoter-specificity subunit at the
  crcZ/crcY promoters activated by CbrB [PMID:27777366 "The crcZ and crcY genes are transcribed from promoters PcrcZ and PcrcY, respectively, a process that relies on the CbrB transcriptional activator and the RpoN σ factor."];
  in P. aeruginosa [PMID:20080802 "The sigma factor RpoN and the CbrA/CbrB two-component system, which is known to maintain a healthy carbon-nitrogen balance, were necessary for crcZ expression."]
- 2026-10-23 completion pass: generic DNA binding changed from MARK_AS_OVER_ANNOTATED to MODIFY ->
  GO:0000976 (correct-but-general rule); GO_REF:0000108 title corrected; crcZ/crcY evidence added to the core
  function; status set to COMPLETE.
- DNA-binding transcription activator activity remains MARK_AS_OVER_ANNOTATED on both rows: activation of
  sigma-54 promoters is performed by bEBPs such as CbrB and NtrC, not by sigma-54 itself.
- 2026-11-02 (Ntr module PR): the clause naming CbrB-activated crcZ/crcY promoters was moved out of the
  core-function description, since sigma-54 serves many enhancer-binding-protein outputs; the crcZ/crcY
  quotes stay in that core function's supported_by as examples of RpoN-dependent promoters, and the Cbr/Crc
  output itself is modelled in MODULE:pseudomonad_cbr_crc_catabolite_control.


## 2026-12-19 — nitrogen-regulation audit

[PMID:19570137](https://onlinelibrary.wiley.com/doi/full/10.1111/j.1365-2958.2009.06779.x), full text, Methods and Figures 2, 6–7: native P. putida sigmaN and KT2440 core RNAP were reconstituted for promoter assays. SigmaN was expressed heterologously from pVI903. PatzR originates from Pseudomonas sp. ADP; reporters were tested in KT2442/MPO201. This supports the P. putida protein's promoter-recognition mechanism, not a native KT2440 atzR target. A short exact primary-text excerpt is "reconstituted from purified core RNA polymerase".

The experimental cis-regulatory binding row can be refined to core-promoter binding (GO:0001046). The electronic DNA-binding row actually cites IPR007046 (core-RNAP-binding domain), not IPR007634 (DNA-binding domain). Keep that source distinction: the generic DNA term is TOO_GENERAL beside the experimentally refined core-promoter term, while the ARBA cis-regulatory row remains at its stated granularity. IPR007046 was checked at https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR007046/. QuickGO confirms GO:0001046 is a descendant of both DNA binding and transcription cis-regulatory region binding. Sigma factor activity is not a descendant of DNA-binding transcription activator activity; NtrC supplies the separate enhancer-binding activation step.

The two GO:0032993 rows have the same ontology-scope limitation documented in the NtrC notes. Promoter binding remains accepted. The inherited NEW core-RNAP-binding proposal is now an IC synthesis of purified holoenzyme reconstitution and the sigma54 core-binding domain, replacing unsupported ISS attribution to a provider report.

The UniProt xylCAB/xylS example belongs to the TOL plasmid context and is not a native KT2440 chromosomal regulon claim. The P. aeruginosa crcZ paper remains comparative context and is removed from support for this protein's core function. PMID:27777366 supplies the P. putida regulatory-RNA example; its processed CrcZ* can arise by upstream read-through, so RpoN dependence of PcrcZ is not equivalent to loss of every crcZ-derived RNA species. No new direct target inventory is inferred from these general examples.

Existing Falcon research, figures and publication caches remain unedited. Self-association is retained on the explicit P. putida experimental abstract (PMID:23320542); no claim about unread full-text experiments is introduced.

Original InterPro signature text checked on 2026-12-19 at https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR007046/: "binds and makes a direct interaction with the core RNA polymerase"

FEBA retrieval failed because neither a local database nor the remote data source was reachable; no fitness artifact was written. This is not evidence of no fitness phenotype.
