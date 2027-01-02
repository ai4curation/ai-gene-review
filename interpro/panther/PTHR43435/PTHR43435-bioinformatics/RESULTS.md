# Yeast leaves in PTHR43435

PANTHER 19.0 assigns the following nodes to the two budding yeast paralogs.

- Mpa43 (P53583) maps to AN67, PTN000023373, in PTHR43435:SF1.
- Ydr109c (Q04585) maps to AN71, PTN000023374, in PTHR43435:SF4.

The lookup joins the release leaf and node tables on family and AN identifier.
From this directory, run `python3 yeast_leaves.py > RESULTS.md`
after preparing the PANTHER 19.0 database with `just fetch-panther-release`.
