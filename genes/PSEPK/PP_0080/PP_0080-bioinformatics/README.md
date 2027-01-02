# Reproducing the PP_0080 pocket comparison

Use Biopython 1.85 and NumPy 2.3.2. Download the six coordinate files linked in [RESULTS.md](RESULTS.md) outside the repository. From the directory containing this justfile, set `coords` to the download directory and run:

```sh
for mobile in AF-Q88RP9-F1-model_v6 1VID; do
    just compare "$coords/$mobile.pdb" "$coords/3H2S.pdb" NDP A
    just compare "$coords/$mobile.pdb" "$coords/3E8X.pdb" NAP A
    just compare "$coords/$mobile.pdb" "$coords/1HDO.pdb" NAP A
done
just compare "$coords/1HDO.pdb" "$coords/1HDO.pdb" NAP A
just compare "$coords/AF-Q88RP9-F1-model_v6.pdb" "$coords/4MDH.pdb" NAD A
```

The optional final argument selects the chain in both files (default A). The reference supplies the ligand. For NDP or NAP the script lists the adenosine 2′-phosphate contacts; for NAD it lists residues contacting the adenosine ribose O2B or O3B.
