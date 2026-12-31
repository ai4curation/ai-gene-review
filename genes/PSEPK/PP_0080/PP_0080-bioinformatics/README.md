# Reproducing the PP_0080 pocket comparison

Use Python with Biopython 1.85 and NumPy 2.3.2. Download the four coordinate files linked in [RESULTS.md](RESULTS.md) into a working directory outside the repository. From this directory, pass their paths to the recipe, for example:

```sh
just compare /path/to/AF-Q88RP9-F1-model_v6.pdb /path/to/3H2S.pdb NDP
```

For a self-alignment control, supply the same 1HDO file twice with ligand code NAP. The output reports the fit, total ligand-contact counts, and the residue correspondences around the adenosine phosphate. The coordinates themselves are available from their source archives.
