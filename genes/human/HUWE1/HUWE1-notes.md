# HUWE1 (Q7Z6Z7; Mule, ARF-BP1, HectH9, LASU1, E3Histone) review notes

2026-12-22. De novo review of all 74 GOA rows. No provider deep-research file was available; the literature below
comes from cached publications, PubMed abstracts and PMC full text.

## Core picture

- HECT-type E3 of 482 kDa, purified biochemically twice over
  [source: PMID:15989957 "a 482 kDa HECT-domain-containing ubiquitin ligase named Mule (Mcl-1 ubiquitin ligase E3) that is both required and sufficient for the polyubiquitination of Mcl-1"],
  [source: PMID:15767685 "a 482-kDa HECT domain-containing protein"].
- Monoubiquitinates DNA polymerase beta and so sets the level of the main BER polymerase
  [source: PMID:19713937 "We identified lysines 41, 61 and 81 as the major sites of modification"];
  depletion raises POLB and increases repair [source: PMID:19713937 "siRNA knockdown of Mule leads to accumulation of Pol beta and increased DNA repair"].
- Acts on ubiquitin itself: K48 branches on TRAF6-built K63 chains
  [source: PMID:27746020 "the E3 ubiquitin ligase HUWE1 generates K48 branches on K63 chains formed by TRAF6"], which TAB2 reads
  and CYLD cannot strip [source: PMID:27746020 "protects K63 linkages from CYLD-mediated deubiquitylation, thereby amplifying NF-κB signals"].
- Mitochondrial surface: ubiquitinates mitofusin, limiting fusion [PMID:26214738] and driving AMBRA1-dependent,
  receptor-independent mitophagy [source: PMID:30217973 "we identified the E3 ubiquitin ligase HUWE1 as a key inducing factor in AMBRA1-mediated mitophagy"].

## Decisions worth recording

- **Three IBA rows removed on phylogenetic grounds**: GO:0000139 Golgi membrane, GO:0007030 Golgi organization and
  GO:0061025 membrane fusion. All three sit at PTN007498696, a duplication node, whose only seed is the paralog
  **HACE1** (Q8IYU2): 40% identity over 418 aligned columns spanning 10% of HUWE1, i.e. the shared HECT region.
  HACE1 is the Golgi-associated ligase of the pair. The assertions belong in the HACE1 branch, which is also raised
  as a PAINT question in `suggested_questions`. Each row carries a `propagation_review` naming both the seed and the
  node.
- **GO:0004842 ubiquitin-protein transferase activity** modified to GO:0061630 ubiquitin protein ligase activity on
  all three rows, including the InterPro IEA: a HECT domain is the catalytic ligase module, so the mapping itself
  supports the specific term.
- **GO:0031398 positive regulation of protein ubiquitination** modified to GO:0000209 protein polyubiquitination:
  HUWE1 is the ligase in the Rev-erb alpha reaction, not a regulator of another ligase.
- **GO:1903749** (obsolete positive regulation of protein localization to mitochondrion, HMP from a genome-wide
  siRNA screen) marked over-annotated: a screen-level phenotype with no mechanism in that paper, and the term is
  obsolete so there is no replacement to request.
- **Three Reactome neutrophil-degranulation rows** (extracellular region, secretory granule lumen, ficolin-1-rich
  granule lumen) marked over-annotated: these derive from granule-fraction proteomics, and a large cytosolic ligase
  with nuclear and mitochondrial substrates is not plausibly granule cargo. The exosome HDA row is kept as non-core,
  since the detection stands even if it reflects carryover.
- **GO:0140852 histone ubiquitin ligase activity** accepted although the assay is in vitro: the activity was
  purified 3,600-fold from testis, where histones are degraded during spermatid elongation, and UniProt curates it.
  Whether it is used at those sites in vivo is a `suggested_questions` item.
- **Cytoplasm rows** are split by qualifier, which leaves an "inconsistent actions" warning on GO:0005737. The
  `located_in` rows are TOO_GENERAL because `located_in` cytosol is asserted; the `is_active_in` IBA row is kept as
  non-core, because under the project cytoplasm policy a `located_in` cytosol row does not entail an `is_active_in`
  cytoplasm row. The split is deliberate.
- **GO:0003677 DNA binding (ISS)** and **GO:0035359 negative regulation of PPAR signalling (ISS)** are kept as
  non-core on the strength of UniProt's curated By-similarity statements (preprodynorphin initiator-like sequence;
  PPARA ubiquitination in hepatocytes), with the absence of human evidence stated in each reason.
- **Protein binding (19 rows)** removed as uninformative. Several partners are regulators rather than substrates
  (ARF inhibits the ligase, USP4 deubiquitinates HUWE1, HAPSTR1 both needs and is degraded by it); that is recorded
  in the reasons.

## Not verified

- PAINT losses were not checked (PANTHER API serves release 20, repository pinned to 19.0).
- Full text was not available for PMID:15767685, PMID:15989956, PMID:15989957, PMID:19713937, PMID:20534529,
  PMID:27746020, PMID:24270810, PMID:22658674 and PMID:21522127.
