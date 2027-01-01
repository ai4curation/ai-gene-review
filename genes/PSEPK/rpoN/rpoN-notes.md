# rpoN (PP_0952, P0A171) review notes

- Sources: existing Falcon deep research (`rpoN-deep-research-falcon.md`), UniProt P0A171, cached literature.
- Role in the CbrA/CbrB-Crc/Hfq catabolite control module: sigma-54 is the promoter-specificity subunit at the
  crcZ/crcY promoters activated by CbrB [source: PMID:27777366 "The crcZ and crcY genes are transcribed from promoters PcrcZ and PcrcY, respectively, a process that relies on the CbrB transcriptional activator and the RpoN σ factor."];
  in P. aeruginosa [source: PMID:20080802 "The sigma factor RpoN and the CbrA/CbrB two-component system, which is known to maintain a healthy carbon-nitrogen balance, were necessary for crcZ expression."]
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

## 2026-12-21 — review follow-up

Database quotations now cite GO:0032993 and InterPro directly rather than mutable notes. The sources are https://www.ebi.ac.uk/QuickGO/term/GO:0032993 and https://www.ebi.ac.uk/interpro/entry/InterPro/IPR007046/. These externally checked database excerpts are not certified by cached-publication quote matching.
The inherited core-RNAP-binding NEW row is IDA, superseding the earlier IC decision: PMID:19570137 directly reconstitutes functional holoenzyme, and Table 2 identifies pVI903 as encoding KT2440 sigmaN. The uncached primary excerpt uses supporting_text_fulltext on that PMID. The closed-complex mechanism and broader outputs are restored to the description. [PMID:34859548](https://enviromicro-journals.onlinelibrary.wiley.com/doi/full/10.1111/1462-2920.15857) tests KT2442 and its rpoN deletion derivative MRB149 in FleQ-dependent flagellar regulation; this is lineage evidence, not an occupancy map. TOL-plasmid-associated aromatic regulation remains explicitly bounded. No confirmed defect is asserted for IPR007046: InterPro2GO annotates whole proteins using diagnostic signatures, so a domain name alone does not invalidate a whole-protein DNA-binding mapping.


## 2026-12-22 — protein-DNA complex scope correction

The earlier scope exclusion is withdrawn after distinguishing a protein-only TF complex from a functional assembly containing promoter DNA. GO:0032993 includes DNA as a constituent; its is_a child GO:0034206 (enhanceosome) explicitly contains transcription factors and enhancer DNA. This ontology example establishes that functional TF–DNA assemblies are not categorically excluded; it does not assign an enhanceosome to this bacterial protein. The primary promoter-binding evidence supports the DNA-containing assembly as core. This is consistent with the HexR/PtxS control interpretation in COLLECTF_EVALUATION. It is not evidence of a CollecTF or PANTHER source error. Existing provider and publication files remain unchanged.

Ontology checked: [GO:0032993](https://www.ebi.ac.uk/QuickGO/term/GO:0032993) and its [GO:0034206 child](https://www.ebi.ac.uk/QuickGO/term/GO:0034206). This supersedes the earlier categorical over-annotation decision and any corresponding unreported source query. All original annotation payloads and experimental strain limits are preserved.

## 2026-12-22 — review provenance follow-up

The authored GO:0001000 proposal now states the enables qualifier. Its PMID:19570137 full-text evidence has a CHECK_FIGURES_TABLES request for independently checking Table 2 (pVI903/KT2440 sigmaN identity) and the Methods reconstitution assay. The existing manual inspection remains the evidence basis; the request makes the abstract-only cache limitation and exact verification targets explicit. No publication cache was edited.

Removed the erroneous regulatory_evidence section from the earlier 04:36 history record: no RpoN sidecar exists and that session did not edit one. Target and session identifiers are preserved.
