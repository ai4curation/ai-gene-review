# MINPP1 enzyme and family records

Run the following from the repository root with the project environment active. The family calculation uses the pinned PANTHER 19.0 release database and the committed PAINT slice. The database queries use the public URLs recorded in the output.

```sh
python genes/human/MINPP1/MINPP1-bioinformatics/records.py
python genes/human/MINPP1/MINPP1-bioinformatics/family.py
```

`records.tsv` records the Rhea, EC, InterPro and UniProt location mappings, the ARBA conditions matched by Q9UNW1, and the mouse orthology and HuRI interaction records. The BRENDA entries identify the human construct and the substrate/product pair from PMID:9923613. The signed HPLC excerpt and the primary paper give the experimental result.

`family.tsv` gives the subfamily composition of the root and every PAINT gain node. It maps human His89 to the release alignment using the full Q9UNW1 sequence. It also searches each full release sequence for the RHGxRxP motif independently of the alignment. Of 161 leaves, 155 have histidine in the aligned column. One of the six rows with a gap (Tribolium A0A139WD61) has the motif at His71 elsewhere in the full sequence. The other five lack an exact motif match. These five records merit a gene-model check before interpreting the gap as loss of enzyme activity.

The counts describe the release tree. Position-specific substrate assays establish the reaction chemistry, and localization experiments establish the cellular compartment.
