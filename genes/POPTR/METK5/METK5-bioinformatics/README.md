# METK locus mapping

Two analyses of the five Populus trichocarpa METK entries, both interpreted in
`RESULTS.md`:

- `map_metk_loci.py` maps the five cDNAs onto the Nisqually-1 chromosomes and asks
  whether METK3 and METK5 are one gene (raw table: `results.tsv`).
- `pairwise_identity.py` measures identity of each protein to the ISS donor
  Q96551 and to the others, which is the provenance for the identity figures the
  five reviews quote (raw table: `identity.tsv`).

Both use only the Python standard library:

```bash
python3 map_metk_loci.py --cache /tmp/poptr-genome --jobs 4 > results.tsv
```

```bash
python3 pairwise_identity.py > identity.tsv
```

The first downloads the five cDNAs and the nineteen chromosomes from ENA into the
cache directory (about 400 MB, roughly five minutes on four cores); the cache is
not committed. The second fetches ten protein sequences from UniProt and takes
about a minute.

It lives under METK5 because that is where the question was answered; the METK3
review cites the same file.
