# Human uL23m and its plant and fungal relatives

Run these commands from this directory with the repository Python environment. Each command writes a tab-separated result. The coordinate analysis uses model 1, author chain IDs and non-hydrogen atoms. Each pair counted represents two distinct residues with at least one qualifying atom contact. The PANTHER analysis uses the repository's release 19.0 tree, member sequences and alignment.

```sh
python chains.py > chains.tsv
python structure.py > structure.tsv
python family.py > family.tsv
python records.py > records.tsv
python interactions.py > interactions.tsv
python participants.py > participants.tsv
curl -fL https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx -o /tmp/mrpl23-mitocop.xlsx
python mitocop.py /tmp/mrpl23-mitocop.xlsx > mitocop.tsv
```

| Human structure | uL23m–16S residue pairs within 4 Å | Closest modeled pair |
| --- | ---: | --- |
| 3J7Y | 48 | Gln73 NE2–A2370 N7, 2.48 Å |
| 7QI4 | 50 | Lys78 NZ–C2364 OP2, 2.38 Å |
| 6ZM5 | 42 | Lys78 NZ–C2364 OP2, 2.46 Å |

The nearest modeled uL23m–OXA1L atoms in 6ZM5 are 20.56 Å apart. Chain U residues 114–132 are unresolved in that particle and modeled in 6ZM6. The coordinate file hashes are in structure.tsv. The chain and citation lookups also distinguish cauliflower particle 6XYW from its Arabidopsis uL23m modeling sequence.

The release alignment maps human positions 73 and 78 to columns 71 and 76. The three short SF8 legume proteins retain the uL23-like InterPro signature. The two soybean proteins retain Lys at the second aligned position. The Medicago copy has Ser. These comparisons identify a shared core, with native organelle assignment open for those copies.

The remaining tables trace the four tested human interaction pairs to IntAct experiments, the 13 Reactome events to their MRPL23 participant, and MitoCoP Table S1 to the five-accession protein group represented by Q16540. The deposited sequence records distinguish the six RefSeq products, which all share the local RNA-contact sequence.
