# Nox (MG275, Q49408) versus PdhD/LpdA (MG271, P47513)

Script: `compare_nox_pdhD.py` (Biopython 1.85 PairwiseAligner, BLOSUM62, gap open
-10, extend -0.5), run 2026-12-02 on the committed UniProt flat files:

```
python compare_nox_pdhD.py ../nox-uniprot.txt ../../pdhD/pdhD-uniprot.txt
```

## Question

Karr et al. 2012 (PMID:22817898) proposed that Nox substitutes for the E3 subunit
LpdA in the pyruvate dehydrogenase complex, citing 25% identity over 61% coverage
(BLAST). How similar are the two proteins, and does Nox carry the catalytic
machinery of a dihydrolipoyl dehydrogenase?

## Output (verbatim)

```
Nox length 478; PdhD length 457
global: score 168.0; identical 114/396 aligned columns (28.8%); covers 87% of PdhD and 83% of Nox
local: score 191.0; identical 107/378 aligned columns (28.3%); covers 83% of PdhD and 79% of Nox
PdhD Cys positions: [40, 45, 210, 271, 339, 342, 404, 448]
Nox Cys positions: [43, 118, 139, 148, 189, 230, 306, 364]
PdhD CXXXXC motifs: [(40, 'CLNVGC')]
Nox CXXXXC motifs: none
PdhD ACT_SITE 437 (H437): Proton acceptor
PdhD DISULFID 40..45 (C40, C45): Redox-active
Nox ACT_SITE 11 (H11): Proton acceptor
Nox ACT_SITE 43 (C43): Redox-active
```

## Interpretation

- Pairwise identity is about 28-29% over about 80-87% of each protein: the shared
  two-FAD/NAD(P)-binding-domain plus dimerisation-domain fold of the
  pyridine nucleotide-disulfide oxidoreductase superfamily. This agrees with Karr's
  figure; that level of similarity is expected between members of different PNDR
  classes and does not by itself predict shared substrate specificity.
- PdhD has the class-I redox-active disulfide (Cys40-Cys45, CLNVGC) and a C-terminal
  His437 proton acceptor, the machinery that accepts electrons from a dihydrolipoyl
  dithiol by thiol-disulfide exchange.
- Nox has no CXXXXC motif. Its annotated redox centre is a single Cys43
  (cysteine-sulfenic/sulfinic acid by similarity) with an N-terminal His11 proton
  acceptor, the class-III NADH oxidase/peroxidase arrangement. Nox therefore lacks the
  disulfide that a dihydrolipoyl dehydrogenase uses to oxidise the lipoyl dithiol.
- Position-to-position residue mapping between the two proteins is not reported:
  at this identity the N-terminal FAD/redox-centre region is gapped and misaligned
  in the global alignment, so the argument rests on motif presence or absence,
  read in each protein's own numbering from its UniProt record.

Conclusion: sequence analysis does not support Nox having dihydrolipoyl
dehydrogenase activity. It does not exclude a slow, non-physiological reaction of
the Nox flavin or Cys43 with a free or protein-bound dihydrolipoamide; that would
need a direct assay.

## Nox versus the biochemically characterised M. bovis NOX

Script: `compare_nox_mbovis.py` (fetches RefSeq WP_013954704, the M. bovis NOX
expressed and assayed in PMID:28246386, from NCBI E-utilities; run 2026-12-02):

```
python compare_nox_mbovis.py ../nox-uniprot.txt
```

Output (verbatim):

```
M. bovis sequence: >WP_013954704.1 FAD-dependent oxidoreductase [Mycoplasmopsis bovis] (454 aa)
local: identical 229/447 aligned columns (51.2%); covers 94% of Nox and 98% of M. bovis NOX
Nox C43 aligns to M. bovis C42
```

Interpretation: M. genitalium Nox is 51% identical over nearly its whole length to
the M. bovis NOX that, as recombinant protein, oxidises NADH to NAD+ with O2
(H2O2 detected as product), and the single redox-active cysteine is conserved
(Nox Cys43 = M. bovis Cys42, the catalytic residue named in that paper). This is
a close mollicute homolog with a direct assay, far closer than the UniProt
by-similarity source (Lactococcus NoxE). Orthology was not tested by tree.
