# EPHA3 (P29320) curation notes

## Research scope (2026-12-11)

No provider deep-research file exists; no deep-research API was available. Literature work by
hand:

- Read every cached publication cited by the GOA file. Full text available: PMID:21135139,
  22036564, 33961781, 35384245, 35512704. Abstract only: PMID:11519828, 11870224, 11877430,
  17910947.
- PubMed query `EphA3 AND (ephrin-B2 OR ephrin-B3 OR ephrinB)` (19 hits, titles screened);
  fetched PMID:27533087 (ephrin-B3 binds EphA2/3/4/5) and PMID:9195962 (ephrin-A5/LERK7 is the
  preferred HEK = EPHA3 ligand).
- QuickGO annotation-by-reference queries for PMID:11877430, PMID:11519828 and PMID:17910947.
- UniProt P29320 and `EPHA3-phylo.yaml` (PTHR46877:SF12).

## Ligand class

- Ephrin-A5 is the preferred high-affinity ligand [source: PMID:9195962 "Our results indicate that AL1/LERK7 is the preferred high-affinity ligand for HEK, forming a stable 1:1 complex with a dissociation constant of 12 nM"]. Ephrin-A5 clustering activates EPHA3 kinase and
  CrkII/RhoA-driven de-adhesion [source: PMID:11870224 "ephrin-A5-mediated receptor clustering and EphA3 tyrosine kinase activity are essential for this response"].
- GO:0005004 IDA (PMID:11870224) is ACCEPTED.
- GO:0005005 transmembrane-ephrin receptor activity IBA: PAINT node PTN000699977 (Bilateria),
  seeds mouse Epha4, mouse Ephb2, EPHB1, EPHA10, all paralogs. EPHA3 is inside the seed clade, but
  that clade is the vertebrate duplication covering all EphA and EphB receptors. The only
  ephrin-B evidence for EPHA3 is binding of ephrin-B3 in lung cancer cells [source: PMID:27533087 "We demonstrate that Ephrin B3 directly binds the EphAs EphA2, EphA3, EphA4, and EphA5"], without
  shown ephrin-B-driven EPHA3 forward signalling. MARK_AS_OVER_ANNOTATED.
- The ARUK-UCL IPI row with ephrin-B3 (PMID:11519828) is UNDECIDED for the same reason.

## Wrong gene product: PMID:11877430 (Etk/BMX)

- The abstract defines the kinase studied as Etk/BMX [source: PMID:11877430 "Etk/BMX tyrosine kinase is involved in regulation of various cellular processes including proliferation, differentiation, motility, and apoptosis"]. EPHA3 carries the legacy synonyms ETK and ETK1 (UniProt GN line:
  "Synonyms=ETK, ETK1, HEK, TYRO4"; DE: "Tyrosine-protein kinase receptor ETK1"), and ETK is the exact
  name in the paper title. Independently of the alias, the abstract says Etk binds RUFY1 through its
  SH3 and SH2 domains [source: PMID:11877430 "Etk interacts with RUFY1 through its SH3 and SH2 domains"];
  EPHA3 has neither (UniProt domains: Eph LBD, two fibronectin type-III, protein kinase, SAM).
- QuickGO by reference: the five rows from this paper sit on EPHA3 (P29320) and the reciprocal
  RUFY1/RUFY2 rows carry P29320 in With/From; BMX (P51813) has none.
- All five EPHA3 rows REMOVED; one CONFIRMED WRONG_GENE_PRODUCT source defect per row, resource
  UNIPROT (the assigning group), REPOINT to UniProtKB:P51813. Basis: abstract only, but the
  abstract names the protein unambiguously.

## Reference to a paralog paper: PMID:11519828

- The abstract characterizes mouse EphA1. ARUK-UCL annotated EPHA3 and mouse Epha1 from it on the
  same day (2020-09-30), and UniProt separately cited it for EPHA3 ephrin receptor signalling.
  The Boyd laboratory also studied HEK/EPHA3, so the full text probably assays EPHA3 as a
  comparator. Per the rule on not overruling curators from incomplete evidence, the GO:0005003
  and GO:0048013 rows are ACCEPTED and the ephrin-A IPI rows MODIFIED to GO:0005004; no source
  defect is filed.

## Other rows

- PMID:17910947 (siRNA kinase screen for neurite extension in RA-differentiated SH-SY5Y; the same
  two terms were applied to seven kinases on 2011-07-07): neuron projection development row
  UNDECIDED; cellular response to retinoic acid MARK_AS_OVER_ANNOTATED (RA is the differentiation
  stimulus, not a response EPHA3 mediates).
- GO:0070507 regulation of microtubule cytoskeleton organization (PMID:11870224): abstract only
  describes actin/myosin; UNDECIDED.
- Extracellular region rows reflect the secreted isoform 2 [source: file:human/EPHA3/EPHA3-uniprot.txt "SUBCELLULAR LOCATION: [Isoform 2]: Secreted"] (UniProt); kept non-core.

## Follow-up (after PR 8184 merged)

- The PMID:11877430 WRONG_GENE source defect now quotes all five UniProt FT DOMAIN entries (Eph LBD, the two fibronectin type-III repeats, the kinase domain and the SAM domain), so the domain-architecture argument rests on the record rather than on prose.
