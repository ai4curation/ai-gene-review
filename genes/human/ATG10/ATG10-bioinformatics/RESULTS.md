# ATG10 in published CRISPR screens of mitophagy

Script: `mitophagy_screens.py`. It reads the complete gene scores that BioGRID ORCS (release 2.0.19) holds for two knockout screens and prints the two tables below. Run on 2026-12-31.

Question: does losing ATG10 lower mitophagy in animal cells? The text of neither paper names ATG10, only the figures and data tables do, so a literature search misses both.

## Mouse: PMID:31618756

C2C12 cells, one genome-wide library, seven assays. OAR is oligomycin, antimycin A and rotenone.

| ORCS screen | Library | Trigger | Readout | ATG10 | ATG10 rank | ATG10 scores | PINK1 scores (control) | Ranks of other genes |
|---|---|---|---|---|---|---|---|---|
| 1679 | GECKO v2 (mouse), 19971 genes | CCCP | loss of matrix GFP | no hit | 4349 (top 22%) | Z-score 0.79, Z-score -0.175 | Z-score 1.21, Z-score 0.367 | ATG12 9 (hit), ATG5 4964, ATG16L1 15241, ATG7 12939, ATG3 383 (hit), PINK1 980 (hit), PRKN 3368 (hit) |
| 1680 | GECKO v2 (mouse), 19971 genes | OAR | loss of matrix GFP | **hit** | 146 (top 0.73%) | pos Z-score 1.57, neg Z-score 0.584 | pos Z-score 2.64, neg Z-score 1.21 | ATG12 7 (hit), ATG5 2264, ATG16L1 243 (hit), ATG7 1217, ATG3 369 (hit), PINK1 5 (hit), PRKN 3861 |
| 1681 | GECKO v2 (mouse), 19971 genes | - | loss of MitoTracker signal | no hit | 2314 (top 12%) | pos Z-score 0.976, neg Z-score -0.0919 | pos Z-score 2.94, neg Z-score 1.11 | ATG12 7823, ATG5 8901, ATG16L1 8338, ATG7 11352, ATG3 18756, PINK1 7 (hit), PRKN 3257 |
| 1682 | GECKO v2 (mouse), 19971 genes | CCCP | matrix mt-mKeima shift | **hit** | 1 (top 0.005%) | pos Z-score -1.82, neg Z-score -3.08 | pos Z-score 0.0961, neg Z-score -2.08 | ATG12 3 (hit), ATG5 4040, ATG16L1 1726 (hit), ATG7 251 (hit), ATG3 2114 (hit), PINK1 13 (hit), PRKN 3540 |
| 1683 | GECKO v2 (mouse), 19971 genes | OAR | matrix mt-mKeima shift | **hit** | 494 (top 2.5%) | pos Z-score -0.501, neg Z-score -1.34 | pos Z-score 0.00571, neg Z-score -1.97 | ATG12 90 (hit), ATG5 11241, ATG16L1 481 (hit), ATG7 6676, ATG3 6483, PINK1 9 (hit), PRKN 4488 |
| 1684 | GECKO v2 (mouse), 19971 genes | CCCP | loss of outer-membrane GFP | no hit | 2624 (top 13%) | pos Z-score 0.949, neg Z-score -0.18 | pos Z-score 2.31, neg Z-score 1.16 | ATG12 6446, ATG5 9395, ATG16L1 5627, ATG7 15520, ATG3 4816, PINK1 4 (hit), PRKN 2723 |
| 1685 | GECKO v2 (mouse), 19971 genes | OAR | loss of outer-membrane GFP | no hit | 4220 (top 21%) | pos Z-score 0.812, neg Z-score -0.328 | pos Z-score 2.08, neg Z-score 0.828 | ATG12 11208, ATG5 4697, ATG16L1 15477, ATG7 18144, ATG3 7884, PINK1 13 (hit), PRKN 261 (hit) |

ORCS gives two Z-scores per gene. Genes are ranked by the score, and in the direction, in which the positive control Pink1 stands out most.

## Human: PMID:31723608

HeLa cells with Parkin, three focused libraries. Genes are ranked by MAGeCK score, strongest first.

| ORCS screen | Library | Trigger | Readout | ATG10 | ATG10 rank | ATG10 scores | PINK1 scores (control) | Ranks of other genes |
|---|---|---|---|---|---|---|---|---|
| 2202 | Ub pathway, 859 genes | antimycin A/oligomycin A | high mt-mKeima flux (knockout raises mitophagy) | no hit | 437 (top 51%) | MaGeCK Score 0.334, p-Value 0.591, FDR 1, Log2FC -0.732 | not in library | ATG12 348, ATG5 826, ATG16L1 336, ATG7 726, ATG3 693, PRKN 309 |
| 2203 | Resident mitochondrial, 1094 genes | antimycin A/oligomycin A | high mt-mKeima flux (knockout raises mitophagy) | not in library |  |  | MaGeCK Score 1, p-Value 1, FDR 1, Log2FC -0.628 |  |
| 2204 | Ub pathway, 859 genes | antimycin A/oligomycin A | low mt-mKeima flux (knockout lowers mitophagy) | **hit** | 13 (top 1.5%) | MaGeCK Score 9.64e-09, p-Value 5.76e-06, FDR 0.000198, Log2FC 1.56 | not in library | ATG12 21 (hit), ATG5 19 (hit), ATG16L1 7 (hit), ATG7 2 (hit), ATG3 9 (hit), PRKN 1 (hit) |
| 2205 | Resident mitochondrial, 1094 genes | antimycin A/oligomycin A | low mt-mKeima flux (knockout lowers mitophagy) | not in library |  |  | MaGeCK Score 1.29e-20, p-Value 4.53e-06, FDR 0.000177, Log2FC 2.43 |  |
| 2206 | Autophagy and vesicle trafficking, 696 genes | antimycin A/oligomycin A | low mt-mKeima flux (knockout lowers mitophagy) | no hit | 323 (top 46%) | MaGeCK Score 0.409, p-Value 0.675, FDR 1, Log2FC -0.3 | MaGeCK Score 1.53e-17, p-Value 7.11e-06, FDR 0.000183, Log2FC 2.69 | ATG12 44 (hit), ATG5 49, ATG16L1 30 (hit), ATG7 60, ATG3 85, PINK1 2 (hit), PRKN 3 (hit) |

## Reading

- **Mouse: losing Atg10 lowers mitophagy.** Atg10 is a hit in three of the seven assays, all among the four that follow the mitochondrial matrix. In one of them (ORCS 1682) it has the strongest score of all 19,971 genes. Its partner Atg12 is a hit in all four of these. The authors draw both in red in Extended Data Fig. 2i, the colour the legend gives to genes whose loss slows mitophagy. They also report that autophagy genes scored only in the inner-membrane and matrix assays, which fits the misses in the two outer-membrane assays.
- **Human: losing ATG10 lowers mitophagy too, but in one library of two.** ATG10 is a clear hit in the ubiquitin-pathway library (ORCS 2204) and not in the autophagy library (ORCS 2206). ATG3, ATG5 and ATG7 also miss the cut-off in the autophagy library, so the miss is not specific to ATG10.
- **The human paper's figures disagree about ATG10.** Fig. 3D labels it among the red dots, which the legend defines as log2 FE > 0.5 and FDR < 0.05, in line with the scores above. Fig. 3F shows it too. The summary diagram in Fig. 3E leaves it unfilled, which the key gives as "Not identified". That key is in the image only, not in the legend text.

## Limits

- These are pooled screens. No follow-up experiment on ATG10 alone was found.
- The ORCS hit cut-off for the mouse study is loose, at about 3,000 hits per assay, so the ranks say more than the word "hit". The authors' own cut-off is a Z-score above 1.5 in at least one assay. Atg10 passes it in ORCS 1680 (1.57) and ORCS 1682 (-3.08). In ORCS 1682 the scores of true hits are negative, as the control Pink1 shows (neg Z-score -2.08), so the cut-off is read here as the size of the score, whatever its sign.
- Atg5 is not a hit in any mouse assay, although the job of Atg10 is to join Atg12 to it. The mouse screen alone is therefore weak evidence for Atg10. The human screen carries more weight, because in ORCS 2204 the whole conjugation system scores together.
- The assays show that mitophagy is reduced, not which step fails.

## Quoted by

The gene reviews of human `ATG10`, mouse `Atg10` and zebrafish `atg10` and the family review `PTHR14957` quote rows of the tables above. The gene reviews also quote sentences from "Reading" and "Limits". After any change to this file, run `just validate-quotes`.
