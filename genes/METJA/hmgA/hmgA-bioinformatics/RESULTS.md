# MJ0705 (Q58116) compared with characterised class I and class II HMG-CoA reductases

## Method

`compare_hmgr.py` fetches the UniProt sequences of MJ0705 and six characterised HMG-CoA
reductases, makes global pairwise alignments (Biopython PairwiseAligner, BLOSUM62, gap open
-10, gap extend -0.5, free end gaps) and reports identity over aligned columns, coverage of
MJ0705, and the MJ0705 residue aligned to each active-site and NADP(+)-binding residue of
human HMGCR (P04035) annotated in UniProt. Run with
`python compare_hmgr.py` (run on 2026-12-19; its output is reproduced verbatim below).

## Output

# Query Q58116 M. jannaschii MJ0705 (target): 405 aa

| Comparator | Class | Length | Identity (aligned cols) | Query coverage |
|---|---|---|---|---|
| A0A4V8GZY0 M. thermolithotrophicus HMGR (crystal structure with NADPH, PMID:30702149) | I | 407 | 79.3% (405) | 100.0% |
| Q59468 H. volcanii HmgA (NADPH, PMID:8550415) | I | 403 | 48.2% (398) | 98.3% |
| O08424 S. solfataricus HmgA (NADPH not NADH, PMID:9171410) | I | 409 | 49.6% (399) | 98.5% |
| P04035 Human HMGCR (class I canonical) | I | 888 | 46.3% (391) | 96.5% |
| P13702 P. mevalonii MvaA (class II, NAD-dependent, EC 1.1.1.88) | II | 428 | 29.0% (331) | 81.7% |
| O28538 A. fulgidus HmgA (class II, dual NAD(H)/NADP(H), PMID:10892815) | II | 436 | 30.3% (346) | 85.4% |

## Human HMGCR (P04035) annotated sites and the aligned MJ0705 residue

| Human position | Human residue | Feature | MJ0705 position | MJ0705 residue |
|---|---|---|---|---|
| 559 | E | ACT_SITE charge relay (Glu) | 100 | E |
| 691 | K | ACT_SITE charge relay (Lys) | 235 | K |
| 767 | D | ACT_SITE charge relay (Asp) | 310 | D |
| 866 | H | ACT_SITE proton donor (His) | 400 | H |
| 626 | S | BINDING NADP(+) 626..628 | 165 | T |
| 627 | R | BINDING NADP(+) 626..628 | 166 | R |
| 628 | F | BINDING NADP(+) 626..628 | 167 | H |
| 653 | D | BINDING NADP(+) 653..661 | 193 | D |
| 654 | A | BINDING NADP(+) 653..661 | 194 | A |
| 655 | M | BINDING NADP(+) 653..661 | 195 | M |
| 656 | G | BINDING NADP(+) 653..661 | 196 | G |
| 657 | M | BINDING NADP(+) 653..661 | 197 | M |
| 658 | N | BINDING NADP(+) 653..661 | 198 | N |
| 659 | M | BINDING NADP(+) 653..661 | 199 | M |
| 660 | I | BINDING NADP(+) 653..661 | 200 | V |
| 661 | S | BINDING NADP(+) 653..661 | 201 | T |
| 870 | N | BINDING NADP(+) 870..871 | 404 | G |
| 871 | R | BINDING NADP(+) 870..871 | 405 | R |

## Interpretation

- MJ0705 is a class I HMG-CoA reductase. It is 46-50% identical over 96-99% of its length to
  the class I enzymes of human, H. volcanii and S. solfataricus, and only 29-30% identical,
  over 82-85% of its length, to the class II enzymes of P. mevalonii and A. fulgidus.
- Its closest characterised relative is the HMG-CoA reductase of the methanogen
  Methanothermococcus thermolithotrophicus (79% identity over the full length), whose apo
  and NADPH-bound crystal structures were reported (PMID:30702149).
- The four catalytic residues of class I HMG-CoA reductase (human Glu559, Lys691, Asp767,
  His866) align with Glu100, Lys235, Asp310 and His400 of MJ0705, and the human NADP(+)
  binding segment 653-661 (DAMGMNMIS) aligns with DAMGMNMVT (193-201) in MJ0705.
- Limits: pairwise alignments only; residue conservation shows the active site is intact but
  does not by itself establish cofactor preference. NADPH use by MJ0705 is inferred from
  class I membership and from the NADPH complex of the 79%-identical M. thermolithotrophicus
  enzyme, not measured.
