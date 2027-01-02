# mec-9 (worm, UniProtKB:Q18761) — Research & Curation Notes

## Core picture
- Long isoform MEC-9L expressed in touch cells/PVD; 5 Kunitz domains, 6 EGF-like repeats (2 Ca-binding type) [source: PMID:8562083 "This transcript encodes a protein with 5 Kunitz-type protease inhibitor domains, 6 EGF-like repeats (2 of the Ca(2+)-binding type), and a glutamic acid-rich region."]; touch-insensitive missense affects EGF and Kunitz domains [source: PMID:8562083 "Missense mutations causing touch insensitivity affect both the EGF-like and Kunitz domains."].
- Genetically interacts with mec-5; proposed extracellular attachment point with MEC-5 [source: PMID:8562083 "We propose that these proteins provide an extracellular attachment point for the mechanosensory channels of the touch cells."].

## Key curation calls
- Core MF GO:0005201 extracellular matrix structural constituent (IBA ACCEPT on worm evidence; fibrillin-like seeds are distant, stated in reason) and GO:0031012 extracellular matrix (IBA ACCEPT). Extracellular region rows TOO_GENERAL.
- Kunitz endopeptidase/serine-endopeptidase inhibitor IEA rows MARK_AS_OVER_ANNOTATED: domains present, no inhibition assay/target; capability untested not disproven (cf. mec-6 esterase). Calcium ion binding KEEP_AS_NON_CORE (Ca-binding EGF repeats by sequence, no assay).
- Positive-regulation IGI rows MODIFY to detection/behavior with UniProt REPOINT defects. No IBA overrule, so no phylo run. WormBase verified with inhibitor-activity caveat. No provider deep-research run; WormBase MOD description + notes instead.
