# ABAT variant placement on sequence and structure

Reproducible pipeline that places ABAT (UniProtKB:P80404) variants on the protein and
reports structural, conservation and population metrics. It supports both the ABAT gene
review and the GABA-transaminase deficiency (MONDO:0013166) disease entry.

- `config.yaml`: all inputs (target, structure, orthologs). `literature_variants.yaml` and
  `genomic_variants.yaml`: variants reported in patients, as printed in the papers.
- `fetch_data.py`: downloads UniProt, RCSB (pig GABA-AT 1OHV/1OHW/4Y0H), PDBe SIFTS, AlphaFold DB
  model and AlphaMissense table, ClinVar (E-utilities), gnomAD v4 (GraphQL), Ensembl MANE
  transcript and CDS, InterPro. Raw downloads go to `data/` (git-ignored).
- `analyze.py`: sequence checks, residue mapping (PDB author numbering to pig UniProt to human
  by pairwise alignment), distances to PLP, the [2Fe-2S] cluster and the partner subunit,
  relative solvent accessibility (Shrake-Rupley), ortholog conservation, AlphaMissense,
  premature-stop position and the 50-nt NMD rule on the MANE CDS.
- `vep_genomic.py`: Ensembl VEP on GRCh37 and GRCh38 for variants given only as coordinates.
- `config-control-OAT.yaml`: the same scripts on human OAT (PDB 1OAT) as a control input.

Run `just all`. Conclusions are in `RESULTS.md` only; scripts contain none.
