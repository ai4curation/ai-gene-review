# MGAT2 annotation sources

The EC, Rhea and InterPro mappings identify the specific GnT-II reaction. Human Protein Atlas antibody HPA056824 labels the Golgi in A-431, U-251MG and U2OS cells. These are observations with one antibody. The Supported reliability grade applies to the gene. [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000168282-MGAT2/subcellular)

Reactome uses the same wild-type MGAT2 catalyst (975825) for the physiological reaction and a cargo-specific event. Its disease counterpart explicitly describes a failed reaction involving mutant proteins. The source records retain the event and catalyst identifiers so the three annotation contexts can be distinguished. [Human branching reaction](https://reactome.org/content/detail/R-HSA-975829) · [Failed reaction](https://reactome.org/content/detail/R-HSA-4793955)

Run `uv run python genes/human/MGAT2/MGAT2-bioinformatics/records.py` from the repository root to regenerate [records.tsv](records.tsv) from the GO mappings, HPA, Reactome and QuickGO.
