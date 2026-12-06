# MG315 (HolA, Q49416): is it the clamp-loader delta subunit?

Run 2026-12-06 with `align_delta.py` (Biopython local alignment, BLOSUM62, gap
open -11 / extend -1; z-score against 200 shuffles of the comparator). Domain
matches were read from the InterPro API (`/interpro/api/entry/all/protein/uniprot/<acc>/`)
the same day.

## Pairwise alignments (script output)

| Query | Comparator | Identity | Query span | z |
|---|---|---|---|---|
| MG315 | M. pneumoniae MPN450 HolA (Q50362) | 140/295 (47%) | 1-295 | 122.1 |
| MG315 | B. subtilis HolA (P54459), characterized delta | 62/267 (23%) | 4-277 | 5.7 |
| MG315 | E. coli HolA (P28630), characterized delta | 24/98 (24%) | 103-215 | 2.5 |
| MG315 | M. genitalium MG007 (P47253), delta-prime candidate | 19/78 (24%) | 2-86 | -0.7 |
| B. subtilis HolA | E. coli HolA (reference pair) | 43/241 (18%) | 18-266 | 6.0 |

Reading: MG315 aligns over nearly its full length with B. subtilis HolA, at a
similarity (z 5.7) comparable to that between the two experimentally characterized
delta subunits of B. subtilis and E. coli (z 6.0). Against E. coli HolA only a
short central segment aligns pairwise; the PANTHER family alignment (holA-phylo.yaml)
gives 15% identity over 290 columns. Low pairwise identity is therefore typical of
this subunit family and not by itself evidence against the assignment. MG315 shows
no similarity to the delta-prime candidate MG007 above shuffled background.

## Domain and family matches (InterPro API)

MG315 (Q49416):
- NCBIfam TIGR01128 (DNA polymerase III subunit delta), residues 2-281
- InterPro IPR005790 (DNA polymerase III, delta subunit) and PANTHER PTHR34388, residues 2-295
- IPR008921 / SSF48019 (clamp loader complex gamma/delta/delta' C-terminal, post-AAA+ oligomerization domain), residues 180-292

MG007 (P47253):
- NCBIfam NF004488 (DNA polymerase III subunit delta'), residues 1-254
- Pfam PF13177 (DNA polymerase III delta subunit-like AAA+ domain) and P-loop NTPase superfamily

## Clamp-loader gene set in M. genitalium (UniProt REST, organism 243273)

- dnaX MG419 (P47658), gamma/tau
- MG007 (P47253), uncharacterized; delta-prime by NCBIfam NF004488
- holA MG315 (Q49416), delta
- dnaN MG001 (P47247), beta clamp
- polC MG031 (P47277) and dnaE MG261 (Q49405), the two C-family polymerases

MG315 is the only protein in the proteome that matches a delta-family signature, so
no paralog could stand in for it.

## Caveats

Pairwise statistics are indicative only; the family HMM matches carry the
assignment. No residue-level claim about the beta-binding "wrench" is made here:
the E. coli hydrophobic-plug region does not align pairwise with MG315.
