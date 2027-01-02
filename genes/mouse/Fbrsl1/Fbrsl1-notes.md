# Fbrsl1 curation notes (mouse, UniProtKB:E9Q9T0, PANTHER:PTHR14429:SF20)

## Identity and domain conservation

- **UniProtKB**: `E9Q9T0` (`E9Q9T0_MOUSE`, unreviewed TrEMBL canonical entry in PANTHER 19.0, 1,031 aa, sequence version 1; MGI `MGI:1920907`), gene symbol `Fbrsl1` (`NCBITaxon:10090`).
- **PANTHER 19.0 classification**: `PANTHER:PTHR14429:SF20` (*FIBROSIN-1-LIKE PROTEIN*, clade `PTN002683517`).
- **Sequence features from `PTHR14429-bioinformatics/RESULTS.md`**:
  - Preserves the N-terminal `ncPRC1.3/1.5` interaction helix (`aa 71-104`) and the C-terminal `AUTS2` homology domain containing the invariant vertebrate `Trp568-Cys569` dyad (`auts2_exon14_wc_dyad`).
  - Like human `FBRSL1` (`Q9HCM7` `Gln451/Gln455`), mouse `Fbrsl1` carries glutamine substitutions (`Gln485` and `Gln489` in `HQHQHQHQHQHSHPNHPA`) at the aligned `AUTS2` `HX`-repeat `EP300`-binding threonine positions (`negative_controls` for `hx_ht_p300_motif` in `PTHR14429-review.yaml`).

## Literature search record for mouse `Fbrsl1` (`ND` verification)

- **Targeted literature search executed (2026-12-30)**: Queried PubMed and local caches for `"Fbrsl1" AND (mouse OR murine OR "Mus musculus")`, `"E9Q9T0"`, `"1920907"`, `"BC052028"`, and `"Kiaa1545" AND mouse`, and inspected all primary `FBRSL1` family papers ([PMID:22325352], [PMID:27294783], [PMID:28626003], [PMID:32424618], [PMID:34805182], [PMID:38501224], [PMID:40658195], [PMID:41283296]).
- **Search result**: Targeted PubMed and primary-literature searches for mouse Fbrsl1 (MGI:1920907 / UniProtKB:E9Q9T0) found zero published direct experimental molecular-function, biological-process, or cellular-component assays performed on the Mus musculus Fbrsl1 gene or protein itself; all experimental characterization to date uses human cells/patient samples (PMID:22325352, PMID:32424618, PMID:40658195, PMID:41283296), Xenopus laevis morphants (PMID:32424618, PMID:38501224, PMID:41283296), or Danio rerio embryos (PMID:28626003). Note: although [PMID:27294783] performed Polycomb interactomics in mouse ESCs, quantitative stoichiometry focused on canonical/variant PRC1 subunits and existing GOA records no experimental mouse `Fbrsl1` annotation from that study.
- **ND adjudication (`nd_case: INFERABLE`)**: Because no direct experimental publication characterizes *Mus musculus* `Fbrsl1` in any GO aspect, MGI's three `ND` root annotations (`GO:0003674`, `GO:0005575`, `GO:0008150` under `GO_REF:0000015`) strictly follow the GO `ND` evidence-code guideline (`ACCEPT` with `nd_case: INFERABLE`), while orthologous functions established in human `FBRSL1` (`UniProtKB:Q9HCM7`) are inferable by sequence orthology (`ISS`): nuclear localization (`GO:0005634`), `ncPRC1.3/1.5` membership (`GO:0035102`), `YY1` transcription factor binding (`GO:0140297`), and positive regulation of RNA polymerase II transcription (`GO:0045944`).
