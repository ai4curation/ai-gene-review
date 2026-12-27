# PTHR13232 site correspondences

The PANTHER 19.0 multiple alignment maps the potassium-site residues N120, D185 and S221 of human NAXE to N129, D194 and S231 of human YJEFN3. At two positions within homology-assigned NADPHX-binding regions, D123 and K193 of NAXE align to V132 and E202 of YJEFN3. This comparison identifies differences in the aligned sequences. Establishing substrate specificity requires an activity assay.

| Human NAXE | Human YJEFN3 | Mouse Naxe | Zebrafish Yjefn3 |
|---|---|---|---|
| N120 | N129 | N114 | N79 |
| D123 | V132 | D117 | I82 |
| D185 | D194 | D179 | D144 |
| K193 | E202 | K187 | D152 |
| S221 | S231 | S215 | S181 |

Run the following from the repository root with the release-19 SQLite database in the standard cache. The script also accepts its location via `--db`. It maps aligned columns to full-length native positions and checks that the mapping is unambiguous for every listed residue.

```sh
uv run python genes/human/YJEFN3/YJEFN3-bioinformatics/compare_sites.py
```
