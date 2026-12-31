# Evidence for human LEO1 and its PANTHER family

Run these commands at the repository root with the project environment. The PANTHER lookup uses the release 19.0 database in `.cache/panther_release/`. The other lookups query their respective providers.

```sh
d=genes/human/LEO1/LEO1-bioinformatics
python "$d/family.py" > "$d/family.tsv"
python "$d/records.py" > "$d/records.tsv"
python "$d/intact.py" > genes/human/LEO1/LEO1-intact-records.tsv
python "$d/reactome.py" > genes/human/LEO1/LEO1-reactome-locations.tsv
```

The tree contains 108 SF0 sequences, three grass sequences in SF2 and three Brassica sequences in SF5. The seven seeds for complex membership belong to SF0. The gene-level PAINT placements identify the yeast seed for phosphoserine recognition.

The Human Protein Atlas gives LEO1 an enhanced ICC/IF rating. HPA040741 labels the nucleoplasm in A-431, U-251MG and U2OS cells, and the nucleolar fibrillar center in the latter two. The source table also reports HPA’s tagged-protein validation, the official InterPro and UniProt location mappings, and the curated Arabidopsis VIP4 complex-membership attribution.

Each IntAct row matches the experimental publication and the partner accession, retaining intact interaction identifiers, detection methods, taxa and complex expansions. The Reactome table counts distinct participants containing the human Q8WVC0 reference in each reaction and compartment.
