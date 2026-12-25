# ICOSLG bioinformatics

Two reproducible analyses for the human ICOSLG review (UniProtKB:O75144).

## Feature map

`feature_map.py` builds a residue-level map of the canonical isoform for placing variants:
topology, domains, glycosylation sites and sequons, disulfides, isoform differences,
UniProt natural variants, InterPro matches, coverage and contact residues in the two
crystal structures (PDB 6X4G with ICOS, 6X4T with prezalumab), AlphaFold pLDDT, and the
local environment of each UniProt variant site.

```bash
uv run --no-project feature_map.py            # dependencies are declared inline (PEP 723)
uv run --no-project feature_map.py --contact-cutoff 4.5
```

It fetches UniProt, InterPro, RCSB, PDBe SIFTS and AlphaFold DB at run time into `.cache/`
(git-ignored) and writes:

- `feature_map.yaml`: features and per-structure summaries
- `per_residue.tsv`: one row per residue (pipeline output)
- `RESULTS.md`: summary generated from the two files above; do not edit by hand

All positions are UniProt O75144-1 precursor numbering. PDB positions are mapped through
SIFTS and every mapped residue is checked against the UniProt sequence.

## Family branches

`family_branches.py` reads the PANTHER 19.0 release cache and the PTHR24100 PAINT slice and
writes `family_branches.yaml`: the five branches below PAINT node PTN008605761, their human
and mouse members, and which PAINT seeds of each term fall in each branch. It needs the
repository environment and the release cache:

```bash
just fetch-panther-release     # once per machine, from the repository root
uv run python genes/human/ICOSLG/ICOSLG-bioinformatics/family_branches.py
```

## Limits

Contacts are heavy-atom distances in 3.2-3.5 A crystal structures. Nothing here predicts
the effect of a substitution; the variant-site section describes wild-type structures.
Partners without a deposited complex (osteopontin, integrin alpha-v/beta-3, CD28, CTLA-4)
are not mapped.
