# PTHR46857 domain comparison

The release 19 tree rooted at PTN005323708 contains 19 SF1 leaves below PTN000749512 and 31 SF2 leaves distributed across five maximal SF2-only branches. The human ECT2L leaf is PTN002489338, and the human FBXO16 leaf is PTN002549189. Of the SF2 leaves, 26 lie below PTN000520609.

Human FBXO16 occupies all 47 aligned ECT2L F-box positions and none of the 188 unambiguously mapped DH positions. Three more distant SF2 leaves retain extensive alignment across the DH region: A7RWR2 (188 of 188 positions), B3RX43 (151 of 188) and A0A2K3DR30 (184 of 188). SF1 proteins occupy 161–188 of these positions. Alignment coverage detects an extended sequence in several SF2 proteins. It does not demonstrate a folded DH domain or catalysis.

Run from the repository root with the pinned PANTHER 19 release installed.

```sh
uv run python interpro/panther/PTHR46857/compare_domains.py
```

The script projects UniProtKB Q008S8 positions 75–121 (F-box) and 566–754 (DH) onto the 805-column family alignment, omits ambiguous coordinates and counts nongap positions for each leaf.
