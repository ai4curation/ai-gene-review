# WNT5B (Q9H1J7) curation notes

Human WNT5B, a secreted lipid-modified Wnt-family ligand (signal peptide 1-17, CHAIN 18-359,
palmitoleoylation Ser223; UniProt Q9H1J7). Wnt family (PTHR12027, PTN000246517). Binds Frizzled
receptors [source: file:human/WNT5B/WNT5B-uniprot.txt "Ligand for members of the frizzled family of seven"]. Close paralog of WNT5A; predominantly beta-catenin-independent (non-canonical).

## Core molecular function
- GO:0005109 frizzled binding (IBA). Core extracellular ligand activity.
- Also binds the ROR2 orphan receptor tyrosine kinase coreceptor (IPI, PMID:19486338), the classic
  non-canonical WNT5A/5B coreceptor.
- Secreted, extracellular region / extracellular matrix (UniProt SUBCELLULAR LOCATION).

## Biology
- **Non-canonical / anti-canonical.** WNT5B (like WNT5A) inhibits beta-catenin-dependent Wnt
  signaling [source: PMID:19577541 "both inhibit beta-catenin dependent Wnt signaling"] and stimulates
  adipogenesis by activating PPARgamma (GO:0045444; GO:2000052 positive regulation of non-canonical
  Wnt signaling pathway, ISS). GO:0060070 canonical Wnt IBA is a propagated family term and is
  kept non-core (no activating canonical role shown for WNT5B).
- **Skeletal/cartilage.** Expressed and regulated during chondrocyte differentiation of post-natal
  cells [PMID:15135146]; muscle cell differentiation (ISS).
- **Cancer/migration.** ROR2-WNT5B promotes osteosarcoma cell migration/invasion [PMID:19486338]
  (GO:0030335 positive regulation of cell migration, IDA).
- **Convergent extension / gastrulation (PCP).** Positive regulation of convergent extension
  involved in gastrulation (ISS from Xenopus wnt5b Q92050) — the classic non-canonical/PCP readout.
- Lens fiber cell development, cellular response to retinoic acid (ISS, orthology/context).

## Review decisions of note
- GO:0005102 signaling receptor binding (both the IEA InterPro row and the IPI ROR2 Q01974 row,
  PMID:19486338): ACCEPT. ROR2 is not a Frizzled, so GO:0005109 frizzled binding does NOT entail
  these rows, and GO:0005102 is the most specific GO term available for a ROR2 interaction, so the
  term is genuinely needed (not a too-general stand-in for frizzled binding). The full text shows
  direct binding ("WNT5B could bind to the extracellular domain of ROR2"). Both rows are ACCEPT so
  there is no action_consistency warning on GO:0005102. A second core_functions entry (MF
  GO:0005102, pathway GO:0035567, location GO:0005576) represents the ROR2 engagement as core.
- GO:0016055 Wnt signaling pathway (IEA): TOO_GENERAL (entailed by the specific non-canonical Wnt
  pathway rows GO:2000052/GO:0035567).
- GO:0005125 cytokine activity (IBA family root): MODIFY -> GO:0048018 receptor ligand activity.
- GO:0060070 canonical Wnt signaling pathway (IBA): KEEP_AS_NON_CORE — WNT5B is predominantly
  non-canonical and antagonizes beta-catenin; the canonical IBA is a family-level propagation.
- ER/Golgi lumen & endocytic vesicle Reactome rows: MARK_AS_OVER_ANNOTATED (secretory transit).
  Plasma membrane / exosome / cell surface / ECM: KEEP_AS_NON_CORE.
- GO:0002062 chondrocyte differentiation (IEP, PMID:15135146): KEEP_AS_NON_CORE — expression
  correlation during chondroinduction, a developmental context downstream of the ligand.
