# Catalytic-site conservation in PTHR43372

The human FAAH2 active sites Lys131, Ser206 and Ser230 map unambiguously to PANTHER 19.0 match columns 122, 197 and 221. Of 53 leaves, 48 retain KSS. The lancelet A0A9J7HVY5 has KSI. Three tick sequences have a gap at the lysine column and one chimpanzee sequence has gaps at both charge-relay columns. Those gaps leave the corresponding positions unresolved. The 2026-08-28 PAINT IBD file contains no assertion on the tree’s 102 persistent nodes.

From the repository root, with the release database prepared by `just fetch-panther-release`, run the following. The script reads the curated anchor positions from the family review, embeds the human alignment row in its full sequence, and emits the match states and persistent node ID for every leaf. The optional `--ibd` argument checks the PAINT count against the specified GAF.

```sh
family=interpro/panther/PTHR43372
uv run python "$family/PTHR43372-bioinformatics/catalytic_site.py" \
  --ibd .cache/panther/paint-19.0-2026-08-28/IBD.gaf \
  > /tmp/PTHR43372-catalytic-site.tsv
cmp /tmp/PTHR43372-catalytic-site.tsv "$family/PTHR43372-catalytic-site.tsv"
```
