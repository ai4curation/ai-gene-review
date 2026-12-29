# LHFPL family alignment

From the repository root, run the following commands with the project's Python environment and the pinned PANTHER 19.0 release database.

```sh
python interpro/panther/PTHR12489/alignment.py
python interpro/panther/PTHR12489/sources.py
```

The first command maps the four 21-residue UniProt transmembrane intervals of human LHFPL5 (Q8TAF8, sequence version 1) to the PANTHER alignment. It checks the full anchor sequence and requires unambiguous alignment of every reference position. The per-member table gives the corresponding residues, gaps and coverage for each interval. The second command retrieves UniProt cross-references for the representatives, including both zebrafish Lhfpl5 paralogs.

Of 180 tree sequences, 172 align at least 15 positions in each of the four intervals. The choanoflagellate root daughter A9V8T9 aligns at 83 of the 84 positions. Eight models have lower coverage in at least one interval. Gaps in a model do not establish loss of a membrane helix. The coverage threshold describes the alignment and does not predict membrane insertion or subcellular location.

All 19 SF18 sequences and both SF21 sequences carry tyrosine at the position of human LHFPL5 Tyr127. All 23 SF13 and all 20 SF14 sequences do too. The human deafness-associated position therefore cannot distinguish the hearing and synaptic paralogs. The 21-member common ancestor of SF18 includes both SF21 sequences. SF1 members span the root, so assigning the fly auditory phenotype to the whole of SF1 would also reach a choanoflagellate.
