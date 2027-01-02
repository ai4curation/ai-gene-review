# C1S (human, UniProt P09871) — review notes

Reviewed 2026-12-22. Status DRAFT. All 57 GOA rows reviewed; rows sharing a term share a verdict.

## What the gene is

Complement C1s, the serine protease of C1 that cleaves C4 and C2 (EC 3.4.21.42; triad
His475/Asp529/Ser632). Activated by C1r cleavage at an Arg-Ile bond; inhibited by SERPING1.
[source: PMID:9422791 "C1s is the modular serine protease responsible for cleavage of C4 and C2, the protein substrates of the first component of complement."]
[source: PMID:6906228 "The enzyme is assembled from C2 and C4 on cleavage of these proteins by C1s."]
[source: PMID:9422791 "It is concluded that C4 cleavage involves substrate recognition sites located in both CCP modules of C1s, whereas C2 cleavage is affected mainly by the serine protease domain."]

## Sources and limits

- `C1S-uniprot.txt` (FUNCTION for the whole protein and light chain, CATALYTIC ACTIVITY, kinetics,
  ACTIVITY REGULATION, SUBUNIT, SUBCELLULAR LOCATION, disease entries).
- All 28 GOA PMIDs cached in the working tree. Full text for PMID:25910212, 28514442, 28742139,
  31749804, 32296183, 33961781, 34155115, 40205054 (interactome papers read at abstract level only).
  PMID:467643, 6249812, 6282646 are title-only (accepted on the curator's reading).
- Reactome: all eight cited entries materialized from HEAD and read; titles filled from `display_name`.
- UniProt REST for the IPI partners: O43889 CREB3, Q16204 CCDC6, Q9H6H4 REEP4, P06681 C2.
- PubMed: no further search beyond the C1r search recorded for C1R (the cached set covers the
  biochemistry); nothing additional quoted.
- No PANTHER/phylo extract (PANTHER data unreachable); IBA rows not overruled. No provider deep research.

## Decisions

- Core: serine-type endopeptidase activity (C4 and C2 cleavage) in the classical pathway, in the C1
  complex, extracellular region and cell surface.
- 14 bare `GO:0005515` rows REMOVE: partners C1r (6), SERPING1 (2), CCDC6 (3), C2 (1), CREB3 isoform 2
  (1), REEP4 (1). The CCDC6/CREB3/REEP4 hits are proteome-scale screens with intracellular partners.
- PMID:25359215 (TFPI/MASP-2) is the reference for a C1s-SERPING1 row; the abstract does not describe
  it, but the full text was not read, so no wrong-reference claim is made.
- Proteolysis (IEA) ACCEPT: no descendant of proteolysis is asserted (C1s has no zymogen activation row).
- Complement activation TOO_GENERAL; calcium ion binding and identical protein binding KEEP_AS_NON_CORE.
- Blood microparticle (HDA only, no IBA here) MARK_AS_OVER_ANNOTATED.
