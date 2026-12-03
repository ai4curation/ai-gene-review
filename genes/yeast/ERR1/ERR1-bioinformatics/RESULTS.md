# ERR1 (P0CX10) — computed sequence evidence

All numbers below are produced by `analyze_err1.py` and stored in `results.json`. Re-run with:

```bash
uv run python analyze_err1.py              # full run (needs network)
uv run python analyze_err1.py --self-test  # break-test the guards
```

Sequences: UniProt REST (rest.uniprot.org, .fasta). The fetched P0CX10 sequence is compared against the `SQ` block of the local `ERR1-uniprot.txt` and the run aborts if they differ. Alignment: Biopython PairwiseAligner, global, BLOSUM62, open -11 / extend -1, free end gaps. Identity: identical positions / alignment columns (also reported over ungapped columns only). Functional positions: ACT_SITE and BINDING features parsed from ERR1-uniprot.txt.

Query: **P0CX10** (ERR1 (and ERR2 locus; identical protein)), 437 aa, with 12 annotated functional positions (160, 169, 212, 247, 296, 321, 346, 373, 374, 375, 376, 397).

---

## A. Pairwise identity to the ERR paralogs and to ENO1/ENO2

| comparison | accession | length (aa) | identity over alignment | identity over ungapped columns | gap columns |
|---|---|---|---|---|---|
| P0CX10 vs ERR2 | P0CX11 | 437 | **100.0%** (437/437) | 100.0% (437/437) | 0 |
| P0CX10 vs ERR3 | P42222 | 437 | **99.5%** (435/437) | 99.5% (435/437) | 0 |
| P0CX10 vs ENO1 | P00924 | 437 | **68.0%** (297/437) | 68.0% (297/437) | 0 |
| P0CX10 vs ENO2 | P00925 | 437 | **67.3%** (294/437) | 67.3% (294/437) | 0 |

## B. Conservation of the annotated functional residues

Positions are UniProt `ACT_SITE`/`BINDING` features of P0CX10, mapped through each pairwise alignment.

### vs ERR2 (P0CX11): 12/12 conserved

| P0CX10 position | residue | annotation | ERR2 position | residue | identical |
|---|---|---|---|---|---|
| 160 | H | binds substrate | 160 | H | yes |
| 169 | E | binds substrate | 169 | E | yes |
| 212 | E | active site (Proton donor) | 212 | E | yes |
| 247 | D | binds Mg(2+) | 247 | D | yes |
| 296 | E | binds Mg(2+); binds substrate | 296 | E | yes |
| 321 | D | binds Mg(2+); binds substrate | 321 | D | yes |
| 346 | K | active site (Proton acceptor) | 346 | K | yes |
| 373 | S | binds substrate | 373 | S | yes |
| 374 | H | binds substrate | 374 | H | yes |
| 375 | R | binds substrate | 375 | R | yes |
| 376 | S | binds substrate | 376 | S | yes |
| 397 | K | binds substrate | 397 | K | yes |

### vs ERR3 (P42222): 12/12 conserved

| P0CX10 position | residue | annotation | ERR3 position | residue | identical |
|---|---|---|---|---|---|
| 160 | H | binds substrate | 160 | H | yes |
| 169 | E | binds substrate | 169 | E | yes |
| 212 | E | active site (Proton donor) | 212 | E | yes |
| 247 | D | binds Mg(2+) | 247 | D | yes |
| 296 | E | binds Mg(2+); binds substrate | 296 | E | yes |
| 321 | D | binds Mg(2+); binds substrate | 321 | D | yes |
| 346 | K | active site (Proton acceptor) | 346 | K | yes |
| 373 | S | binds substrate | 373 | S | yes |
| 374 | H | binds substrate | 374 | H | yes |
| 375 | R | binds substrate | 375 | R | yes |
| 376 | S | binds substrate | 376 | S | yes |
| 397 | K | binds substrate | 397 | K | yes |

### vs ENO1 (P00924): 12/12 conserved

| P0CX10 position | residue | annotation | ENO1 position | residue | identical |
|---|---|---|---|---|---|
| 160 | H | binds substrate | 160 | H | yes |
| 169 | E | binds substrate | 169 | E | yes |
| 212 | E | active site (Proton donor) | 212 | E | yes |
| 247 | D | binds Mg(2+) | 247 | D | yes |
| 296 | E | binds Mg(2+); binds substrate | 296 | E | yes |
| 321 | D | binds Mg(2+); binds substrate | 321 | D | yes |
| 346 | K | active site (Proton acceptor) | 346 | K | yes |
| 373 | S | binds substrate | 373 | S | yes |
| 374 | H | binds substrate | 374 | H | yes |
| 375 | R | binds substrate | 375 | R | yes |
| 376 | S | binds substrate | 376 | S | yes |
| 397 | K | binds substrate | 397 | K | yes |

### vs ENO2 (P00925): 12/12 conserved

| P0CX10 position | residue | annotation | ENO2 position | residue | identical |
|---|---|---|---|---|---|
| 160 | H | binds substrate | 160 | H | yes |
| 169 | E | binds substrate | 169 | E | yes |
| 212 | E | active site (Proton donor) | 212 | E | yes |
| 247 | D | binds Mg(2+) | 247 | D | yes |
| 296 | E | binds Mg(2+); binds substrate | 296 | E | yes |
| 321 | D | binds Mg(2+); binds substrate | 321 | D | yes |
| 346 | K | active site (Proton acceptor) | 346 | K | yes |
| 373 | S | binds substrate | 373 | S | yes |
| 374 | H | binds substrate | 374 | H | yes |
| 375 | R | binds substrate | 375 | R | yes |
| 376 | S | binds substrate | 376 | S | yes |
| 397 | K | binds substrate | 397 | K | yes |

