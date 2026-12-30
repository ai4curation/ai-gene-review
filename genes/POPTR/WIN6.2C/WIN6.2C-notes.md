# WIN6.2C notes

Re-review, December 2026 (second look; the earlier review had no history record).

## What the entry actually contains

P29032 is a **121-residue fragment**, flagged `Flags: Precursor; Fragment;` with a
`NON_TER` at residue 121, because the genomic clone X59995 ends inside the gene
(`CDS 6943..>7305`). The fragment covers the signal peptide, the complete hevein-type
chitin-binding domain, and about twelve residues of the catalytic domain. None of the six
GH19 residues of maize chitinase A exists in it.

So the activity annotations on this entry are claims about the *gene*, reached through
the curated reaction, the family assignment and the full-length models of the locus. The
review now says so explicitly on each row rather than citing the domain architecture as
if the catalytic domain were present. The one function the entry's own sequence fully
supports is chitin binding.

The whole fragment is an exact 121-residue prefix of **both** reference-genome models of
POPTR_009G141800 (B9HQY4, 333 aa and B9HQZ1, 334 aa), which retain all six catalytic
residues. That is recorded as an `alternative_records` candidate, not an equivalence: the
exact match cannot choose between the two models, and the chromosome-9 chitinase cluster
holds several near-identical paralogs, so a short prefix does not fix the locus. Mapping
X59995 with its flanks to the assembly would settle it.

## GOA changes since the previous review

Five rows the previous review assessed are gone from the current release: the four
keyword-mapped rows (`GO:0006952`, `GO:0000272`, `GO:0016787`, `GO:0016798`) and the ARBA
`GO:0098542`. All are kept as retired rows with reviews, following the convention used in
the maize CHIB review. Two rows changed reference from `GO_REF:0000120` to
`GO_REF:0000002` with no change of claim.

Unlike its two sibling genes, WIN6.2C gained **no** IBA rows — and the PANTHER tree
explains why: WIN6.2C (like WIN6) descends from neither of the family's two PAINT nodes,
while CHIB, WIN8 and WIN6.2B do. The GOA files and the tree agree.

## Judgement calls

- `GO:0098542` → MODIFY to `GO:0050832`. UniProt curates the function as defence against
  chitin-containing fungal pathogens, and GO does not place `GO:0050832` under
  `GO:0098542`, so this is a lateral correction to the fitting term rather than a
  refinement. Checked four ways with positive controls after a reviewer challenged it
  (the local GO snapshot used by this repo's validators, its parent and child lists,
  EBI OLS4, and QuickGO from both directions): `GO:0050832`'s only parents are
  `GO:0006952` and `GO:0009620`, and `GO:0098542`'s only children are `GO:0002242`,
  `GO:0042832` and `GO:0140546`. `GO:0042742` defense response to bacterium is likewise
  not under `GO:0098542`, so the pattern is general and not a quirk of the fungal term.
- `GO:0016787` and `GO:0016798` → TOO_GENERAL (were KEEP_AS_NON_CORE). Both are ancestors
  of the accepted `GO:0008843`.
- `GO:0000272` stays KEEP_AS_NON_CORE rather than TOO_GENERAL: GO does not place chitin
  catabolic process under it, so the specific row does not formally entail it. It is itself
  under `GO:0005975`, which is why the sibling reviews keep that term as non-core too.
- `GO:0004568` stays ACCEPT. A draft of this re-review modified it to endochitinase
  activity; InterPro2GO maps IPR000726 to `GO:0004568` and not to the child, so the endo
  claim belongs on the EC row, which this review accepts.

## Not touched

`WIN6.2C-pathway.md` predates this review and is speculative in places (a "two-step
mechanism", PAMP amplification, an evolutionary arms race), all sourced to the UniProt
record alone. It is left as it stands; nothing in the review cites it.
