# Does CG4592 keep the catalytic glutamate of enoyl-CoA delta isomerase 1?

Generated on 2026-12-22 with `analyze.py` (tables pasted from its output). The question matters because
CG4592 is named an isomerase from family membership alone, and human ECI1 has a single catalytic residue,
Glu178 (UniProt P42126 numbering; Glu136 in the mature numbering of PMID:15351645). UniProt records the
E178A mutant of the human enzyme as having lost activity.

## Catalytic position in the PANTHER 19.0 alignment

| Protein | Accession | Residue | Context (5 either side) | Arg+Lys / Asp+Glu in residues 1-30 |
|---|---|---|---|---|
| human ECI1 | P42126 | E178 | CIGLNETQLGI | 5 / 1 |
| rat Eci1 | P23965 | E165 | TIGLNESLLGI | 7 / 1 |
| mouse Eci1 | P42125 | E165 | TIGLNESLLGI | 7 / 2 |
| CG4592 | Q9VL66 | A163 | FIGIHATRFSF | 6 / 1 |
| CG4594 | Q9VL67 | E154 | LIGLNEAQLGI | 4 / 1 |
| CG4598 | Q9VL68 | E154 | TIGLNETQLGI | 5 / 1 |

45 of 48 PTHR11941:SF45 leaves have Glu at this position; the others are A0A9J7NBB5 (A), A7SE54 (Y), Q9VL66 (A).

## Same position in Drosophilidae

75 UniProtKB entries (release 2026_04), each assigned to the most identical D. melanogaster paralog.

| Nearest paralog | Entries | Species | Residue counts |
|---|---|---|---|
| CG4592 | 27 | 23 | A: 26, E: 1 |
| CG4594 | 12 | 10 | E: 11, -: 1 |
| CG4598 | 36 | 25 | E: 36 |

CG4592-assigned entry without Ala: B4N061 (Drosophila willistoni, identity 0.61, E159, TIGLNETQFGY).

Per-entry results are in `drosophilidae_catalytic_site.tsv`.

## Reading

- CG4594 and CG4598 keep the catalytic glutamate (Glu154 in each). CG4592 has alanine there (Ala163), the
  same change that inactivates the human enzyme.
- The alanine is not a sequencing or gene-model error in one genome. It is present in 26 of the 27
  Drosophilidae entries closest to CG4592, in both the Sophophora and Drosophila subgenera, and these
  proteins remain full length at 281-303 residues (one *D. melanogaster* entry, Q95SQ5, is a 188-residue fragment).
- The one exception, *D. willistoni* B4N061, is only 61% identical to CG4592 and has the paralogs' active-site
  motif. *D. willistoni* also has B4N060, which has the alanine.
- All three fly proteins have N-termini rich in basic residues with one acidic residue in the first 30, like
  the mammalian precursors. This is a composition count, not a targeting prediction.

## Limits

No isomerase assay exists for any of the three fly proteins. Losing the only known catalytic residue predicts
that CG4592 is inactive as an isomerase; it does not prove it, and it does not say what the conserved
protein does instead. Entries are assigned to paralogs by pairwise identity, not by a tree.
