# MED23 family, interaction and localization records

Run these commands from the repository root with the project runtime and its PANTHER 19.0 SQLite cache. The tables record the responses available on 2026-12-28. The UniProt, IntAct, HPA, GO mapping and Reactome services can change between runs.

```sh
dir=interpro/panther/PTHR12691/bioinformatics
python "$dir/representatives.py" > "$dir/representatives.tsv"
python "$dir/interactions.py" > "$dir/interactions.tsv"
python "$dir/sources.py" > "$dir/sources.tsv"
```

The PANTHER release tree places two Brassica copies in SF11. Their UniProt subfamily assignments agree. Both proteins carry IPR021629, as do the SF10 copies from the same species. This comparison identifies the duplicates. It cannot determine their transcriptional targets or the direction of a target's response.

The interaction table joins the MED23 accession, partner and publication from each imported physical-association row to IntAct records. It lists separate experiments for repeated matches. A missing match means that the query returned no record for that combination. A spoke-expanded co-immunoprecipitation records association with a purified complex.

HPA070341 stains both the nucleoplasm and vesicles in three cell lines. These observations come from one antibody. The five Reactome records assign the nucleoplasm to the corresponding event. The gene review weighs these records alongside independent recovery of endogenous MED23 from HeLa nuclear extract.
