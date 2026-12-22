# METK locus mapping

`map_metk_loci.py` maps the five Populus trichocarpa METK cDNAs onto the
Nisqually-1 chromosomes and asks whether METK3 and METK5 are one gene. Results
and their interpretation: `RESULTS.md`, with the raw table in `results.tsv`.

The script uses only the Python standard library:

```bash
python3 map_metk_loci.py --cache /tmp/poptr-genome --jobs 4 > results.tsv
```

It downloads the five cDNAs and the nineteen chromosomes from ENA into the cache
directory (about 400 MB, roughly five minutes on four cores) and prints the
tables in `results.tsv`. The cache is not committed.

It lives under METK5 because that is where the question was answered; the METK3
review cites the same file.
