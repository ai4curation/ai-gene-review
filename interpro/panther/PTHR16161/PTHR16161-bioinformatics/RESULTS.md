# Conservation of the four SWT1 PIN-domain active-site columns

All 40 PTHR16161 alignment leaves retain D, E, D and D at the four positions marked in Figure S2. The human, budding-yeast and green-algal leaves all retain the same four residues. This supports conservation of catalytic capacity. It cannot identify the RNA substrate, cellular compartment or recruiting partners of any member.

The input is the PANTHER 19.0 family alignment in the repository's release database. The script matches the sequence around each asterisk in the budding-yeast row of Figure S2 to the full-length Q12104 sequence and the ungapped PANTHER alignment. Two printed figure labels differ from the positions of the visibly marked residues in Q12104. Using the flanking sequence recovers the marked columns independently of those labels. Only Asp135 was mutated in the activity assay.

Run from the repository root with `python3 interpro/panther/PTHR16161/PTHR16161-bioinformatics/check_pin.py .cache/panther_release/PANTHER19.0.sqlite`. [Primary source, Figure S2](https://doi.org/10.1371/journal.pbio.1000008.sg002)

```text
Alignment SHA256 105de34bd78b913612f633b53defe046ed106ae5d6b27be1d37b4d2d162fdf2b
Yeast Q12104 AFVVDTNFI 135
Yeast Q12104 TVIQELDGL 169
Yeast Q12104 GSLKDDSIL 233
Yeast Q12104 LLSNDKNLC 257
AN15 Q5T5J6 DEDD
AN20 Q9DBQ9 DEDD
AN61 Q12104 DEDD
AN66 Q9P7J1 DEDD
Aligned leaves: 40
Aligned states: {'DEDD': 40}
```
