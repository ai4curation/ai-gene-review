# ADAM22 ProfAff extraction results

## Result and scope

The pinned ProfAff SQL contains 133 tuples selected by the exact combination `PBM=ADAM22` and `PBM_uniprot=Q9P0K1`. All 133 report the DAPF method and `DAPF_n=1`. Of these tuples, 68 have normalized BI greater than 0.05 and a nonzero composite pKd; 65 have BI below 0.05 and encode composite pKd as zero. No selected BI equals 0.05. These are isolated peptide–PDZ-domain measurements, not demonstrations that all corresponding full-length proteins interact physiologically.

Every selected tuple identifies natural terminal peptide `QSARLWETSI` and assay peptide `biotin-ado-ado-QSARLWETSI`. Every selected tuple uses `DAPF_PEPconv_uM=18.00000000`. The extraction retains all 133 tuples and all 43 source columns in `profaff-adam22.json`, including negative BI values, zero encodings, NULLs, and source INSERT/tuple locators. The parser scanned 70,491 PDZPBM tuples; this count includes the dump's header-like data tuple and is not a count of unique experiments.

The source is the author database accompanying [Gogl et al., Quantitative fragmentomics allow affinity mapping of interactomes (2022), PMID:36115835](https://doi.org/10.1038/s41467-022-33018-0). The full primary Methods were checked in the native publication cache. Relevant locators are Methods, “Principle of the holdup assay and previously published versions” (Eq. 1), “Interaction measurements with holdup experiments” (DAPF threshold), and “Conversion of holdup binding intensities to dissociation constants” (Eq. 2 and composite-affinity policy).

## Source and reproducibility

- Author repository: [ProfAff at the pinned revision](https://github.com/GoglG/ProfAff/tree/b73936d5d91e11a0a06151078879a429f7c1603a).
- Source revision: `b73936d5d91e11a0a06151078879a429f7c1603a`; Git blob: `638595e7c813edf828b62f6ca0cca9ad097b9f18`.
- SQL: 21,329,526 bytes; SHA256 `ae93de569282512f7f5922602aac9ef789c3428c9520c9cd734a78b5cfea477e`.
- Deposited software/data archive: [10.5281/zenodo.6820648](https://doi.org/10.5281/zenodo.6820648).
- Extracted JSON: 77,784 bytes; SHA256 `1a3602000f0ab128c6dc52c0774fbe159e08553ea4e24cfd561ea36db3932791`.
- Primary publication cache checked: `publications/PMID_36115835.md`, SHA256 `a8561380015e9e8bbc463d3e9efd1eff0e88d345d9bfea98e47b2bb94e6f698c`.

`README.md` gives the executable command. The parser verifies source bytes and hash before parsing, reads CREATE TABLE/INSERT column order, parses quoted literals without executing SQL, and filters by both exact peptide name and accession. It preserves raw numeric spelling and calculates derived values separately. It neither reads the earlier curation receipt nor uses that receipt to populate results. Repeated fresh extraction produced identical JSON bytes. No complete SQL file or API payload is retained.

## BI, pKd and Kd calculations

The holdup binding intensity is:

`BI = (I_total - I_depleted) / I_total`.

Using the paper's Eq. 2, with concentrations in µM:

`Kd_uM = ((P - BI*P) * (L - BI*P)) / (BI*P)`

`Kd_uM = (1 - BI) * (L - BI*P) / BI`,

where `P` is total PDZ concentration and `L` is the peptide conversion concentration. The check uses the paper's usual `P=4 µM` and each row's `DAPF_PEPconv_uM`; for these ADAM22 rows `L=18 µM`. BI alone is insufficient without those concentration/calibration parameters. The 68 nonzero DAPF affinities reproduce Eq. 2 to a maximum absolute pKd difference of `2.98366527041e-08`, consistent with the rounded source decimals.

The source defines pKd using Kd in molar units:

`pKd = -log10(Kd_M) = 6 - log10(Kd_uM)`

`Kd_uM = 10**(6 - pKd)`.

The JSON preserves source pKd and reports this unit conversion separately. It does not convert zero-encoded pKd to a measured 1 M affinity. In this ADAM22 selection, every zero-encoded composite pKd coincides with BI below the DAPF threshold. The primary Methods set the DAPF detection threshold at BI=0.05 (2σ). The extraction distinguishes above, below and exact equality; there is no boundary-equality ambiguity in these rows.

`COMP_neglogKd` means the composite affinity selected from the most reliable holdup method; it does not mean that every value came from competitive fluorescence polarization. All selected ADAM22 composite values designate `COMP_method=DAPF`. The quoted eight-decimal source values are provenance, not an assertion of eight-decimal experimental precision. All these ADAM22 DAPF values have n=1; the source does not provide an independent per-row precision estimate from replicate ADAM22 measurements.

## Existing review partner contexts

The following table summarizes the strongest quantified domain among the source-domain records associated with each of the 19 existing PMID:36115835 review contexts. All 63 previously inspected domain records independently matched the new extraction exactly for normalized BI, composite pKd, method and n. The complete 133-row extraction also retains domains outside this table. The table does not propose additional annotations.

Aliases used to interpret source domain names are PDZK1=NHERF3, PATJ=Inadl and WHRN=DFNB31. They do not change native annotation accessions. Distinct domains within a protein must not be conflated.

| Review index (0-based) | Partner (native accession) | Strongest quantified source domain | Normalized BI | Source pKd | Kd (µM, rounded) | Other inspected domains below 0.05 |
|---|---|---|---:|---:|---:|---|
| 10 | GRID2IP (A4D2P6) | GRID2IP_2 | 0.25168842 | 4.29650440 | 50.52 | GRID2IP_1 |
| 11 | MPDZ (O75970) | none quantified | — | — | — | MPDZ_5, MPDZ_10, MPDZ_12 |
| 12 | DLG4 (P78352) | DLG4_3 | 0.22434148 | 4.22817602 | 59.13 | none |
| 13 | APBA1 (Q02410) | none quantified | — | — | — | APBA1_1, APBA1_2 |
| 14 | TJP1 (Q07157) | none quantified | — | — | — | TJP1_3, TJP1_2 |
| 15 | DLG1 (Q12959) | DLG1_3 | 0.42891498 | 4.66390028 | 21.68 | none |
| 16 | SCRIB (Q14160) | SCRIB_3 | 0.75781576 | 5.32023259 | 4.784 | none |
| 17 | PDZK1 (Q5T2W1) | NHERF3_1 | 0.54384841 | 4.87703576 | 13.27 | NHERF3_3, NHERF3_4 |
| 18 | FRMPD2 (Q68DX3) | FRMPD2_2 | 0.13867101 | 3.96513776 | 108.4 | FRMPD2_1, FRMPD2_3 |
| 19 | MAGI2 (Q86UL8) | MAGI2_6 | 0.22056921 | 4.21832132 | 60.49 | MAGI2_3, MAGI2_4 |
| 20 | LNX2 (Q8N448) | none quantified | — | — | — | LNX2_3, LNX2_2 |
| 21 | PATJ (Q8NI35) | Inadl_3 | 0.56829299 | 4.92274206 | 11.95 | Inadl_4, Inadl_2, Inadl_5, Inadl_9 |
| 22 | LNX1 (Q8TBB1) | LNX1_1 | 0.31130236 | 4.43101481 | 37.07 | LNX1_2, LNX1_3 |
| 23 | DLG3 (Q92796) | DLG3_2 | 0.26273356 | 4.32274531 | 47.56 | DLG3_1 |
| 24 | MAGI1 (Q96QZ7) | none quantified | — | — | — | MAGI1_1, MAGI1_2 |
| 25 | APBA2 (Q99767) | none quantified | — | — | — | APBA2_2, APBA2_1 |
| 26 | GRIP2 (Q9C0E4) | GRIP2_6 | 0.10777303 | 3.83729000 | 145.4 | GRIP2_4, GRIP2_5, GRIP2_7, GRIP2_3 |
| 27 | WHRN (Q9P202) | DFNB31_1 | 0.79356167 | 5.41377358 | 3.857 | none |
| 28 | GRIP1 (Q9Y3R0) | none quantified | — | — | — | GRIP1_7, GRIP1_5, GRIP1_3, GRIP1_4, GRIP1_2 |

FRMPD2_2 and GRIP2_6 are weak, single-measurement peptide–domain interactions: approximately 108.4 µM and 145.4 µM, respectively. SCRIB_3 is substantially stronger in the same dataset, approximately 4.784 µM. These records support distinct biochemical capacities and should not be described as equivalent physiological evidence. The stronger PSD-95/ADAM22 synaptic and structural mechanism requires its separate primary literature, not this screen alone.

For partners whose inspected domains all fall below the threshold, this screen does not establish a detectable interaction for those constructs. It also does not prove absence of a full-length interaction in every cellular context. The curation judgment must retain that distinction. Historical IntAct exports were not fetched again or included in this extraction; numerical claims here are directly reproducible from the pinned author source. In particular, a generic database interaction flag or an encoded `kd:1.0x10(molar)` must not replace the author measurements.

## Validation checklist

- [x] The extraction reads source data; no ADAM22 values or curation verdicts are hardcoded in the parser. Source pins and assay parameters are explicit inputs.
- [x] Tested on a second input, `PBM=CBP` and `PBM_uniprot=Q92793`: 265 extracted tuples spanning DAPF, LYSC and NULL method values. This revealed and fixed a NULL-method summary issue.
- [x] Seven focused tests pass: escaped strings/commas/decimal spelling, explicit column order, truncated or executable expressions, zero pKd, exact threshold equality, source-hash rejection, mass-action units, and NULL method handling (some cases share a test).
- [x] The source hash and byte count match the independently retained provenance.
- [x] Fresh extraction repeats byte-for-byte; JSON serialization round-trips.
- [x] All 19 existing partner receipts, covering 63 domain records, agree on BI, pKd, method and n.
- [x] The 68 source-reported nonzero DAPF affinities agree with the primary Eq. 2 calculation within source rounding.
- [x] Direct results, parser, source specification, tests and rerun commands are present.
- [x] Assay, calibration, n=1, construct and physiological limits are stated; the script emits no GO decisions.

The interpretation is limited to the pinned fragment-binding experiment and the documented arithmetic. It does not establish new physiological partners or negate interactions outside the tested constructs.
