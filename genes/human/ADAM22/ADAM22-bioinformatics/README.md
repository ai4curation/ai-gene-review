# Reproduce ADAM22 peptide–PDZ measurements from ProfAff

This analysis extracts the human ADAM22 peptide measurements underlying numerical claims from PMID:36115835. It uses Python's standard library and does not require a new environment, SQL server, or installed package. It parses SQL literals as data; it never executes SQL. Downloaded source text remains in RAM.

The source is pinned in `profaff-source.json` to author repository commit `b73936d5d91e11a0a06151078879a429f7c1603a`, Git blob `638595e7c813edf828b62f6ca0cca9ad097b9f18`, 21,329,526 bytes, SHA256 `ae93de569282512f7f5922602aac9ef789c3428c9520c9cd734a78b5cfea477e`. The associated archive is [Zenodo 10.5281/zenodo.6820648](https://doi.org/10.5281/zenodo.6820648). A changed source hash stops extraction; there is no silent update or repinning.

Run from this directory with an existing Python 3.10+ interpreter. In the campaign, use the retained interpreter directly and set `PYTHONDONTWRITEBYTECODE=1`; do not create or sync an environment.

```sh
python3 -m unittest -v test_extract_profaff.py
python3 extract_profaff.py \
  --source-spec profaff-source.json \
  --pbm ADAM22 --uniprot Q9P0K1 \
  --dapf-threshold 0.05 --pdz-total-um 4 --expected-count 133 \
  --output profaff-adam22.json --check-output
```

`--check-output` fetches the pinned source into RAM, recomputes the extraction and checks exact output bytes without writing. For first-time generation, omit that flag and supply a new output path. Existing outputs are never overwritten. `--input-sql PATH` can instead use an independently retained local SQL file, with the same size/hash checks; this workflow does not create such a file. The optional `justfile` runs the same commands and accepts an existing interpreter through `AIGR_PYTHON`.

The parser discovers the `PDZPBM` CREATE TABLE column order, honors explicit INSERT column order, handles escaped strings and embedded commas, and rejects expressions rather than evaluating them. Selection is exactly `PBM='ADAM22'` and `PBM_uniprot='Q9P0K1'`. Every selected tuple retains all 43 source fields, including NULLs and numeric decimal spelling. `source_columns` describes each row's `source_values` array; INSERT and tuple ordinals provide a locator within the pinned dump. Records are sorted deterministically. There is no source primary-key column to invent.

`--pbm` and `--uniprot` are generic inputs, not hardcoded ADAM22 results. The same parser was tested on `CBP` / `Q92793`, returning 265 tuples, including different assay methods and NULLs. Expected row count is an optional independent reproducibility assertion, not a substitute for parsing.

`RESULTS.md` explains the assay, calculations and biological limits. The JSON contains source measurements and arithmetic, not annotation actions. It does not infer physiological interactions from peptide/domain binding. No complete SQL dump, web response, or external API snapshot is retained here.
