# PP_0500 curation notes

## Annotation-reviewer pass (2026-09-01)

Reviewed all 4 selected annotation rows against `PP_0500-goa.tsv`, the local
UniProt record, existing OpenScientist gene research, and the combined module
report. Cytosol remains accepted, while the downstream O-antigen assignment is
marked over-annotated. GO:0008831 and GO:0019305 are both UNDECIDED: PP_0500 is
a divergent, orphan RmlD-family paralog outside the complete PP_1782-PP_1785
cluster, and no direct substrate or genetic evidence establishes its in-vivo
reaction or route. Final actions: 1 ACCEPT, 1 MARK_AS_OVER_ANNOTATED, 2
UNDECIDED; no PENDING row.

Provenance: [source: file:PSEPK/PP_0500/PP_0500-uniprot.txt "Catalyzes the reduction of dTDP-6-deoxy-L-lyxo-4-hexulose to yield dTDP-L-rhamnose"] (UniProt Q88QJ2) and `projects/P_PUTIDA/deep-research/PSEPK__dtdp_l_rhamnose_biosynthesis__ppu00523-deep-research-openscientist.md`.
