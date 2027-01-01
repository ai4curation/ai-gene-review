# Residue conservation between X29 (Q6TEC1) and its mammalian orthologs

## Question

Several GOA rows on *Xenopus laevis* nudt16 (Q6TEC1) assert (deoxy)inosine
diphosphate phosphatase activity by ISS from human NUDT16 (Q96DE0) and mouse
Nudt16 (Q6P3D0). No frog experiment has tested a nucleotide substrate: the frog
protein was characterised as a U8 snoRNA decapping enzyme. The ISS transfer
therefore rests on sequence, so this analysis asks what the sequence actually
supports.

Reproduce with:

```bash
uv run python genes/XENLA/nudt16/nudt16-bioinformatics/check_substrate_residues.py
```

Sequences are in `data/` (UniProt REST). Full per-residue output, including the
alignment positions, is in `residue-check.json`. Pairwise global alignment,
Biopython `PairwiseAligner`, BLASTP scoring.

Human TIRR/Syndesmos (Q9BRJ7, NUDT16L1) is the control. It is the tetrapod
paralog of Nudt16 and is inactive for decapping
[source: PMID:18820299 "The Syndesmos protein sequences lacked the amino acids critical for catalysis, so they were not expected to have decapping activity"].
A panel that cannot tell it apart from the frog protein cannot be used as
evidence that the frog protein is catalytically competent.

## Result 1: the inosine-recognition panel does not discriminate

The eight positions that Tresaugues et al. identify in the human NUDT16-IMP
structure map onto the frog protein with 7 of 8 retained (H24→H37, R50→R63,
D52→D65, F57→F70, G59→G72, E136→E150, Q170→Q184; S166→N180 is the exception).
Mouse Nudt16 also retains 7 of 8, with the same exception (S166→A166), which
fits the report that the ribose is held only loosely and by water
[source: PMID:26121039 "No direct protein interaction involving the ribose moiety is seen in NUDT16-IMP structure"].

**But the inactive control retains 7 of 8 as well** (H24→H29, R50→R55, D52→D57,
F57→F62, G59→G64, E136→E138, Q170→Q172; S166→T168). So conservation of this
panel is not evidence that the frog protein hydrolyses inosine nucleotides. It
says only that the inosine-binding pocket is an ancestral feature of the family,
retained in a paralog that cannot catalyse the reaction.

This is a negative methodological result and it limits what the ISS rows can
claim from sequence alone.

## Result 2: the catalytic panel does discriminate, and the frog passes it

The five positions in the frog's own record whose mutation was measured — R88,
E89, E92, E93 in the Nudix box and E150 — are retained in both mammalian
orthologs (5/5 each). The control retains only 2 of 5: E89 and E92 have no
aligned counterpart at all, and E93 aligns to Val81. That is the expected
signature of the inactive paralog, so the alignment is behaving correctly at
these columns.

| Q6TEC1 | human NUDT16 | mouse Nudt16 | TIRR control |
|---|---|---|---|
| R88 | R75 | R75 | R80 |
| E89 | E76 | E76 | — |
| E92 | E79 | E79 | — |
| E93 | E80 | E80 | V81 |
| E150 | E136 | E136 | E138 |

## What this supports, and what it does not

- The frog protein has an intact Nudix catalytic centre, confirmed against a
  paralog that has lost it. Combined with the measured decapping activity of the
  frog protein itself, nothing here suggests catalytic decay.
- It does **not** establish that X29 hydrolyses (d)IDP. The pocket residues that
  would have been the sequence argument for inosine selectivity are present in a
  protein that hydrolyses nothing, so they carry no weight on their own. The
  ISS-transferred (d)IDP/(d)ITP phosphatase rows remain untested in this species
  and are treated as non-core in the review.
- Residue numbering is in each protein's own sequence. The script asserts the
  expected residue at every reference position before mapping, so a numbering
  mismatch stops the run instead of producing a wrong table.

## Limitation

Pairwise alignment of four sequences, not a family alignment or a structural
superposition. Single-residue conservation does not measure catalytic efficiency,
and the frog protein's substrate preference among nucleotides is a wet-lab
question (see `suggested_experiments` in the review).
