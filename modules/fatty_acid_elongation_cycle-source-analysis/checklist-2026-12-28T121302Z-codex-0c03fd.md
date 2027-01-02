# TgECR review checks

Checked 2026-12-28 12:15:21 UTC.

The scoped module validator passed. The plant KCS PAINT seed-overlap warning also occurs on the preceding revision. All 33 module quotes verified, and the rendered module contains TGME49_285240. The [session history](../../history/modules/fatty_acid_elongation_cycle/2026-12-28T121302Z-codex-0c03fd.yaml) passed validation.

| File or output | SHA-256 |
| --- | --- |
| Module | `123304e218fa4c7b3180319e77cce5a8383cdfd16c42d9c66d88280b0d0207ff` |
| Accession notes | `dd75031e93730be915d13facc25e4a915e9b59e2a040811fc6d86e33a158a05b` |
| Scoped module validator output | `6f48c382bea3d721c44924102569b3cc9124200034aa342b44a5a7f47000a17d` |

### Signed-excerpt sync

The store path is a local symlink to the corresponding claim store. The reference selector scopes the check to this module in the sparse worktree. Both selected bundles also matched their store copies byte for byte.

```console
$ just sync-signed-excerpts .cache/ecr-review-store/signed_excerpts --check --referenced-in modules/fatty_acid_elongation_cycle.yaml
.cache/ecr-review-store/signed_excerpts -> signed_excerpts: 0 would be added, 0 would be updated, 0 would be removed, 2 unchanged
```

### Accession comparison

The [alignment script](align_tgecr.py) was run against the versioned records. The table reports the ungapped blocks of the first optimal protein alignment. Ordered exact nucleotide matches in the same ME49 locus independently support retaining the representative. The N-terminal protein model is suspect. The RH data cannot establish the precise ME49 protein sequence.

```text
RH interval	ME49 interval	paired	identical	mismatched
1-12	1-12	12	3	9
13-21	16-24	9	2	7
22-45	44-67	24	5	19
46-67	74-95	22	5	17
75-82	96-103	8	2	6
83-91	107-115	9	3	6
92-95	118-121	4	1	3
104-119	122-137	16	4	12
120-298	169-347	179	177	2
Total: 202/283 identical paired residues
Unpaired: 15 RH residues and 64 ME49 residues
RH bases in ordered exact blocks of >=31 nt against ME49 locus: 864/894 in 6 blocks
RH bases in ordered exact blocks of >=31 nt against ME49 predicted mRNA: 761/894 in 2 blocks
```
