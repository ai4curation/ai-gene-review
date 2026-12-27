# ADGRG1 PDZ supplement evidence

Recovered from [Supplementary Data 1](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-022-33018-0/MediaObjects/41467_2022_33018_MOESM4_ESM.xlsx) of PMID:36115835. The full workbook is processed in memory and not retained.

- Workbook: 12233560 bytes; SHA256 `ada912921164f0a79630c6a714b9ff264a7217ad3e646153ef498eb456206795`.
- Canonical Q9Y653 tail: `SSGSTSSSRI` (693 aa protein).
- 133 target domain rows; 66 domain rows map to the 20 native partners.
- 9 partners have quantified domain values; 11 have only zero-coded, subthreshold domain cells.
- Assayed peptide: `biotin-ado-ado-SSGSTSSSRI`.

The `Legend` defines DAPF as double-affinity-purified holdup with fluorescent readout and COMP as the affinity from the most reliable holdup method. It does not explicitly define zero coding. The cached primary methods set the DAPF BI detection threshold at 0.05; the zero-coded matched rows have normalized BI below that threshold. The authors explicitly caution against treating below-threshold pairs as non-interactions.

Composite pKd is −log10(Kd in molar units); higher values indicate tighter binding.

| Native row | Partner | Workbook domain: composite pKd (cell) |
| --- | --- | --- |
| 11 | GRID2IP / A4D2P6 | GRID2IP_2: 4.01759531 (`AG9223`) |
| 12 | MPDZ / O75970 | Only zero-coded/subthreshold values (3 tested domains); see JSON coordinates |
| 13 | DLG4 / P78352 | DLG4_2: 3.60224244 (`AG15580`) |
| 14 | APBA1 / Q02410 | Only zero-coded/subthreshold values (2 tested domains); see JSON coordinates |
| 15 | TJP1 / Q07157 | Only zero-coded/subthreshold values (2 tested domains); see JSON coordinates |
| 16 | DLG1 / Q12959 | DLG1_3: 3.87451201 (`AG11144`) |
| 17 | IL16 / Q14005 | IL16_4: 3.63067503 (`AG15037`) |
| 18 | SCRIB / Q14160 | Only zero-coded/subthreshold values (3 tested domains); see JSON coordinates |
| 19 | PDZK1 / Q5T2W1 | NHERF3_1: 4.48382777 (`AG4520`) |
| 20 | FRMPD2 / Q68DX3 | Only zero-coded/subthreshold values (3 tested domains); see JSON coordinates |
| 21 | MAGI2 / Q86UL8 | MAGI2_4: 3.76595162 (`AG12745`) |
| 22 | NHERF4 / Q86UT5 | Only zero-coded/subthreshold values (3 tested domains); see JSON coordinates |
| 23 | LNX2 / Q8N448 | Only zero-coded/subthreshold values (2 tested domains); see JSON coordinates |
| 24 | PATJ / Q8NI35 | Inadl_8: 3.70328244 (`AG13799`) |
| 25 | LNX1 / Q8TBB1 | LNX1_1: 3.66357159 (`AG14453`) |
| 26 | MAGI1 / Q96QZ7 | Only zero-coded/subthreshold values (2 tested domains); see JSON coordinates |
| 27 | APBA2 / Q99767 | Only zero-coded/subthreshold values (2 tested domains); see JSON coordinates |
| 28 | GRIP2 / Q9C0E4 | Only zero-coded/subthreshold values (5 tested domains); see JSON coordinates |
| 29 | WHRN / Q9P202 | DFNB31_1: 4.26532229 (`AG6398`); DFNB31_3: 3.95775531 (`AG10002`) |
| 30 | GRIP1 / Q9Y3R0 | Only zero-coded/subthreshold values (5 tested domains); see JSON coordinates |

Each matched row uses the biotinylated canonical-tail peptide and DAPF, with one experiment recorded. The values are converted single-point holdup estimates, not replicated direct FP measurements. Domain/peptide binding does not establish full-length physiological complexes, universal isoform behavior, or a core receptor function.

The JSON preserves exact raw cell coordinates, all target rows, partner mappings from the pinned UniProt record and same-workbook human reference mappings, the relevant Legend cells and verbatim primary-method caveats. All-zero partners remain scientifically unresolved from this evidence alone. This extraction does not edit the review.

## Reproduction

Use the existing project environment; no installation or database import is needed. Run this script with `--review`, `--uniprot`, `--primary-cache`, and a fresh `--output-dir`. Supply `--workbook` for an existing authorized local copy, or omit it for a bounded public HTTPS download. The workbook, UniProt and primary-cache hashes are checked before extraction. Output files are never overwritten.
