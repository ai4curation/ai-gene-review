# PTHR44755 tree, member and conservation notes

Supporting analysis for `PTHR44755-review.yaml`, made on 2026-12-25 from the PANTHER 19.0
release tree and family alignment cached by `just fetch-panther-release`, UniProt REST records
and QuickGO annotations of the 63 tree leaves. Positions are in each protein's own numbering.

## Clade composition

Root PTN002894002 (SPECIATION, Eumetazoa) has three children:

1. PTN008689565 (DUPLICATION, 59 leaves) with four Bilateria speciation children:
   - PTN008689567 (8 leaves; SF10 + nested SF9): STRPU A0A7M7N164, A0A7M7HJE4; Protostomia PTN008689570:
     CAEBR A8XKV3 (SF9), A8XLD2, A8XLD3; PRIPA A0A2A6BUE0 (SF9), A0A2A6BUN1 (1254 aa, DUF1759); HELRO T1EXR8.
   - PTN002894015 (35 leaves; SF11 with SF1 and SF5 nested):
     - Deuterostomia PTN002551690 (25): STRPU A0A7M7PUV3; Craniata-Tunicata PTN008455719 (24): CIOIN H2XYY9;
       Euteleostomi PTN002894016 (23, below).
     - Protostomia PTN008455727 (10): DROME Q9VF16 (CG14877), ANOGA A0A1S4GHH1; IXOSC B7PC38, B7PBX4, B7QN28,
       B7PC33; HELRO T1FEW1, T1EXY1, T1EXY0, T1FBW1.
   - PTN009176322 (2; SF12): STRPU A0A7M7PW49, IXOSC B7P8R6.
   - PTN008689576 (14; SF8) - "the other duplicate": Deuterostomia PTN009176323: BRAFL A0A9J7M1T1, A0A9J7M3B8;
     STRPU A0A7M7NVW6. Protostomia PTN008689578: IXOSC B7QBE1; HELRO T1F3X2, T1F3Y7, T1F3X7, T1F3Y0, T1F3X9,
     T1F3W9, T1F3X0, T1EUJ6, T1F3X3, T1F433.
2. PTN008455729 (DUPLICATION, SF8): NEMVE A7SPT2 (382 aa), A8DUX2 (610 aa; ANF_receptor + TM + PK_Tyr_Ser-Thr).
3. PTN008455730 (DUPLICATION, SF8): TRIAD B3SAV9 (326 aa), B3S5A8 (240 aa).

Vertebrate clade PTN002894016 (Euteleostomi, 23 leaves, 20 species):
- Tetrapoda PTN002551693 (20):
  - DUPLICATION PTN002894017 (17):
    - SF5, Amniota PTN002894019: MONDO F6VZR7 (904 aa), ANOCA A0A803TPK1 (694 aa).
    - SF1, Amniota PTN002551694 (15): HUMAN P17342, PANTR A0A2I3RV92, GORGO G3REY1, MACMU G7MV21, MOUSE P70180,
      RAT P41740, BOVIN P10730 and B0JYL2, PIG A0A287ALM6, HORSE F7DBN8, FELCA M3W032, CANLF A0A8I3RQ58,
      MONDO F7BZD7, ORNAN F7CRI6, CHICK A0A8V0YF36.
  - Xenopus PTN009176318 (SF11): XENLA A0A8J0UDP3, A0A8J0U8Q0; XENTR A0A6I8SB87.
- Neopterygii PTN002894033 (SF11): ORYLA H2MS28, DANRE A0A2R8RSJ1, LEPOC W5MI50.

No protostome/deuterostome split exists at the family level in one place: each of the three larger Bilateria
children of PTN008689565 has its own Protostomia/Deuterostomia split.

## Member checks

- Experimental GO annotation: only HUMAN P17342, RAT P41740, MOUSE P70180 and DANRE A0A2R8RSJ1 (one ZFIN IMP,
  GO:0060038 cardiac muscle cell proliferation, PMID:24353062, not cached here and not used). BOVIN P10730 has
  ISS only. No non-vertebrate member has any experimental annotation; none has peptide-hormone binding data.
  The QuickGO query was confirmed able to return positives (it returns the human, rat and mouse rows).
- DROME Q9VF16 (CG14877; UniProt also gives the submitter name "Gyc89A") carries GO:0016941 by
  ISS from FlyBase (GO_REF:0000024) plus two ND rows. That is sequence similarity, not an assay.
- Non-vertebrate leaves: 40; length 167-1254, median 336; 26 are under 400 aa. Of the 34 still-active UniProt
  entries, 6 have an annotated TM helix (HELRO T1EXR8, T1F3Y7, T1F3W9, T1F3X0, T1F3X3; NEMVE A8DUX2). Two
  have a kinase-like domain (A8DUX2, T1F3X0). None has a Pfam guanylate cyclase domain.
- SF5 "GUANYLATE CYCLASE": F6VZR7 (opossum) has ANF_receptor + PK_Tyr_Ser-Thr + Guanylate_cyc; A0A803TPK1 (anole)
  has ANF_receptor + TM + PK_Tyr_Ser-Thr (looks C-terminally truncated). These are cyclase-linked-receptor
  architectures, not NPR-D-like short receptors and not fish. Surprise: UniProt cross-references F6VZR7 to
  PTHR11920:SF300 (ATRIAL NATRIURETIC PEPTIDE RECEPTOR 1), not to PTHR44755, so it is not listed as a
  representative member (only A0A803TPK1). Not a problem for GO:0016941 (the term also fits cyclase-linked NP
  receptors) but clearance/Gi properties should not be assumed; flagged `diverged_from_family: true`.
- Seven tree leaves are now inactive UniProt entries: IXOSC B7PC38, B7PBX4, B7QN28, B7PC33, B7P8R6, B7QBE1 and
  FELCA M3W032. Their sequences are still in the PANTHER release, so they are in the conservation tables.

## Residue conservation and the cytoplasmic tail

Computed with the repository's `embed_row`/`column_of_position` helpers on the release alignment. The alignment has 398 columns and covers the ligand-binding domain only: human
C473 (interchain disulfide) and the cytoplasmic tail are outside the aligned columns, so C473 conservation was
not assessed and the tail was located by direct pattern search on the full-length sequences.

- Under PTN002894016: Ser106 equivalent 23/23; Cys136 22/23 (medaka H2MS28 has Arg); Cys108 22/23 (medaka
  unaligned); Cys213 and Cys261 23/23. Position 135 is Val in all 21 NPR3 orthologs and Gly in both SF5 leaves.
- Outside it, the first cysteine pair is common but the second pair (213/261) is often missing, and the
  serine is S or T in many but not all.
- Medaka H2MS28 (480 aa) lacks the first cysteine pair and the cytoplasmic tail; probably a gene-model problem.
  It is described as such in prose only.

The 17-residue Gi-activating segment of the NPR-C tail (pattern RR...KHR[EQ]LR with the upstream
RITIERR) was searched in the full-length sequences: it is present in 20 of the 23 leaves below
PTN002894016 and in none of the 40 leaves outside it.
