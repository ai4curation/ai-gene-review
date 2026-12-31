# TgDEH review checks

Checked 2026-12-28 12:17:05 UTC.

The scoped module validator passed. The plant KCS PAINT seed-overlap warning also occurs on the preceding revision. All 29 module quotes verified, and the rendered module contains TGME49_311290. The [session history](../../history/modules/fatty_acid_elongation_cycle/2026-12-28T121302Z-codex-59bbcc.yaml) passed validation.

| File or output | SHA-256 |
| --- | --- |
| Module | `b63dcf0a892f0f080b2f7989f53ef0445df69ab99a42db3dcd5930e1501e55d1` |
| Accession notes | `3b4d900f55dde2509d7d1e183f402433c4cb02c88e706137946aa5ece5c4de2d` |
| Scoped module validator output | `996d1ba12761c5cf0bade7cdc90ba688eae71a044da02b748d0b3de87cb3863c` |

### Signed-excerpt sync

The store path is a local symlink to the corresponding claim store. The reference selector scopes the check to this module in the sparse worktree. Both selected bundles also matched their store copies byte for byte.

```console
$ just sync-signed-excerpts .cache/deh-review-store/signed_excerpts --check --referenced-in modules/fatty_acid_elongation_cycle.yaml
.cache/deh-review-store/signed_excerpts -> signed_excerpts: 0 would be added, 0 would be updated, 0 would be removed, 2 unchanged
```

### Source recheck

The revised store source consists of the previous Markdown plus the DEH identifier row from supplemental Table S1. The text and accession were read from the original supplement. Both source hashes and non-whitespace body counts were recomputed. Each distinct quotation was checked against the revised cached full text with the store's SupportingTextValidator, an exact whitespace-normalized substring check, and a recomputed excerpt digest.

The DEH branch base has nine older excerpts. The sibling KCR bundle supplies the tenth. All ten were checked against the revised source along with the two DEH additions. The DEH bundle contains the original nine and its two additions. The original signing times are preserved.

```text
2026-12-28 12:10:41 UTC
Table S1, supplement page 1: DEH | XP_002364371 | TGME49_111290
Supplement PDF SHA-256: ab96dbeef6851292f96d5b1d433164dbc9ee338c697afba137eb64a1e588094b
previous source: 69689 non-whitespace body characters; bf48fad443fcd780ef5b84f9b6ff3e998d0b92fba09466da1ada419a72384dc7
revised source: 69719 non-whitespace body characters; 4e3424440a18147e6b1d04eee583e834f1920b127874fa41aacdd1aed0545967
9/9 base excerpts verified; 10/10 older excerpts including the KCR sibling verified.
2/2 DEH additions verified; 12/12 distinct excerpts matched the revised source and their stored SHA-256.
```
