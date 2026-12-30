# Can *Pseudomonas putida* KT2440 synthesise tetrahydrobiopterin?

**Question.** The `GO:0006729` *tetrahydrobiopterin biosynthetic process* row on
`phhB` (Q88EH2, PP_4491) arrives by InterPro2GO mapping of the PCD signatures. That
term claims the organism makes BH4. Unlike the identity of the pterin pool, which
needs LC-MS, this is a gene-content question answerable from the annotated genome
today, so it was asked before defending the row.

**Method.** `pterin_pathway_scan.py` queries the UniProt REST API for the KT2440
reference proteome `UP000000556`, probing by EC number, by gene name, and by the
Pfam signature of the PTPS fold. Re-run with `python3 pterin_pathway_scan.py`
(stdlib only, no dependencies); it writes `results.tsv`. Run 2026-12-19.

## Result

| Step | Probe | Found in KT2440 |
|---|---|---|
| GTP → dihydroneopterin-P3 (`folE`, EC 3.5.4.16) | shared first step | **yes**, 3 copies: Q88LV4 `folE1` PP_1823, Q88JY1 PP_2512, Q88HM9 PP_3324 |
| dihydroneopterin-P3 → 6-pyruvoyl-tetrahydropterin (**PTPS**, EC 4.2.3.12) | committed de novo BH4 step | **absent** |
| 6-pyruvoyl-tetrahydropterin → BH4 (**sepiapterin reductase**, EC 1.1.1.153) | committed de novo BH4 step | **absent** (also absent on a free-text "sepiapterin" probe) |
| PTPS-fold proteins (Pfam PF01242) | does *any* protein carry the fold? | one only: Q88KE9 `queD` PP_2341, **6-carboxy-5,6,7,8-tetrahydropterin synthase** — the queuosine-pathway enzyme, not PTPS |
| dihydroneopterin-P3 → dihydromonapterin-P3 (`folX`, EC 5.1.99.8) | first step of the **MH4** branch | no dedicated `folX`; the only EC 5.1.99.8 hit is Q88QU4 `folB` PP_0392, whose epimerase activity is annotated **only** as `ECO:0000256\|ARBA:ARBA00000693` |
| dihydromonapterin → MH4 (`folM`) | MH4 branch reductase | **yes**, Q88E36 PP_4632, `PTHR43639:SF6 DIHYDROMONAPTERIN REDUCTASE` |

**Both committed steps of de novo BH4 synthesis are missing**, and the single
PTPS-fold protein in the genome is dedicated to queuosine rather than biopterin.
KT2440 retains the shared GTP cyclohydrolase I entry point, so it makes
dihydroneopterin triphosphate, but has no annotated route from there to
biopterin. The tetrahydromonapterin branch, by contrast, has its reductase
(`folM`, PP_4632); its first step is covered only by a predicted side activity of
FolB, so the MH4 route is supported but not proven by gene content alone.

## What this does and does not settle

- **Settled, and enough to act on:** the BH4-specific GO term names a pathway this
  organism is not annotated to possess. `GO:0006729` on `phhB` is an InterPro2GO
  mapping of a mammalian pathway term onto a bacterium — `PATHWAY_CONTEXT_IGNORED`
  in this repo's prediction-error vocabulary. The pterin-generic reading of the row
  (PhhB regenerates *a* reduced tetrahydropterin) survives; the biopterin-specific
  one does not.
- **Not settled:** which pterin PhhB actually recycles. Gene content makes MH4 the
  better candidate — the reductase is there and the BH4 route is not — but
  identifying the physiological cofactor still needs the LC-MS measurement recorded
  as the review's open knowledge gap. Nothing here measures a metabolite.
- **Method limit:** this is an annotation-based query, so it shows what UniProt has
  called, not what the DNA contains. An unannotated or diverged PTPS/sepiapterin
  reductase would be invisible to it. Two independently committed steps absent, plus
  no PTPS-fold protein other than QueD, is why the negative is reported as a result
  rather than as a non-finding — but it is an annotation negative, and a
  profile-HMM search over the translated genome would be the stronger test.
- **Correction to the review's earlier framing:** `suggested_experiments` proposed
  "`folX`/`folM` deletions" without checking that KT2440 has either. `folM` exists
  (PP_4632); a dedicated `folX` does not, so an epimerase-step knockout would have to
  target `folB` (PP_0392), which is also the folate pathway's aldolase and therefore
  not a clean single-branch lesion.
