# C4A (human, UniProt P0C0L4) — review notes

Reviewed 2026-12-22. Status DRAFT. All 54 GOA rows reviewed (55 stub rows: one Reactome
row appears twice under different terms), plus one NEW row; rows sharing a term share a verdict.

## What the gene is

The acidic (Rodgers) isotype of complement C4, a thioester protein of the alpha-2-macroglobulin
family. Cleaved by C1s, MASP-2 or GZMK into C4a and C4b; C4b attaches covalently to targets and is
the non-catalytic subunit of the C4b2a C3 convertase and C4b2a3b C5 convertase.
[source: PMID:8538770 "We report here that the binding of the human C4A isotype involves a direct reaction between amino-nucleophiles and the thioester."]
[source: PMID:6906228 "Using high concentrations of C1s at lower temperatures (22 degrees C) in the presence of excess substrate we have demonstrated kinetically that the enzyme comprises an equimolar complex of C4b and cleaved C2."]
[source: PMID:39914456 "By cleaving C4 and C2 into C4b and C2b, GZMK triggers formation of C3 and C5 convertases that cleave C3 and C5."]
In brain, C4 is at neuronal synapses and processes and promotes synapse elimination
[source: PMID:26814963 "Human C4 protein localized to neuronal synapses, dendrites, axons, and cell bodies."].

## Sources and limits

- `C4A-uniprot.txt` (chain-specific FUNCTION, SUBUNIT, SUBCELLULAR LOCATION, PTM, POLYMORPHISM, DISEASE).
- All 12 GOA PMIDs cached. Full text for PMID:23533145, 26814963 (read), 28514442, 33961781, 39914456
  (read). PMID:6906228 (C1S set) added for the NEW convertase row.
- Reactome: 19 of 22 entries materialized from HEAD and read; R-HSA-166795, 2855047 and 981713 are not
  cached (reactome.org blocked) and keep the placeholder title.
- QuickGO: annotation search for GO:0006958, GO:0001867 and GO:0006956 on C4A, C4B, C2, C3, C5.
  The query returned 15 GO:0006956 hits (positive control) and only one classical-pathway row (C2 TAS),
  none for the lectin pathway: shared components carry the general complement activation term by
  convention, so no NEW pathway-specific process rows were proposed. GO:0160257 (GZMK pathway) is a
  child of GO:0006956. QuickGO term search found no "complement component C2 binding" term;
  GO:0005601 classical-complement-pathway C3/C5 convertase complex exists.
- Other reviews in the corpus (C3, C5 at HEAD) REMOVE the alpha-2-macroglobulin endopeptidase
  inhibitor IEA and refine Reactome plasma membrane rows; followed here.
- No PANTHER/phylo extract; IBA rows not overruled. No provider deep research.

## Decisions

- Core: complement binding (C4b binds C2, and C3b in the C5 convertase) in complement activation and
  the GZMK pathway, extracellular and on target cell surfaces, in the classical C3/C5 convertase.
- NEW: GO:0005601 classical-complement-pathway C3/C5 convertase complex (IDA, PMID:6906228).
- Complement activation (IBA, IEA, IGI) ACCEPT: C4 acts in three pathways and does part of the work
  (thioester chemistry, convertase scaffold).
- C1q complex binding (IDA, PMID:2395880) UNDECIDED: abstract shows covalent binding to C1-bearing IgG
  aggregates, not to C1q; full text not cached.
- Endopeptidase inhibitor activity (IEA) REMOVE; inflammatory response (IEA, anaphylatoxin domain)
  MARK_AS_OVER_ANNOTATED (UniProt: C4a effects probably contamination).
- Two Reactome plasma membrane rows MODIFY → GO:0009986 cell surface (lateral).
- ER lumen (FAM20C Reactome row) MARK_AS_OVER_ANNOTATED: transit, not residence.
- Axon, dendrite, neuronal cell body, synapse: KEEP_AS_NON_CORE (genuine, tissue context).
- Exosome and blood microparticle (HDA): MARK_AS_OVER_ANNOTATED. TMEM89 protein binding (2): REMOVE.
