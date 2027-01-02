# Curation Notes for Mouse `Bahcc1` (`UniProtKB:Q3UHR0`)

*External deep-research provider note*: Affinage is human-only, and MGI does not provide narrative hand-written MOD gene descriptions (its automated note summarizes mutant phenotypes; see `projects/MOD_DESCRIPTIONS.md`).

## 1. Family Context and Structural Coordinates (`UniProtKB:Q3UHR0`, sv 2, 2643 aa)

Mouse `Bahcc1` (`MGI:2679272`, historical synonym `Kiaa1447`) is the 1:1 murine ortholog of human `BAHCC1` (`UniProtKB:Q9P281`) in `PANTHER:PTHR12505:SF22` (`BAH AND COILED-COIL DOMAIN-CONTAINING PROTEIN 1`). Remarkably, both high-resolution ligand-bound X-ray crystal structures for the mammalian `BAHCC1` subfamily in `UniProtKB` were solved directly using recombinant mouse `Bahcc1` (`Q3UHR0` sv 2):

1. **C-terminal BAH domain (`PDB:6VIL`, residues 2485-2643; `PMID:33139953`)**: `mBAHCC1BAH` recognizes `H3K27me3` through the aromatic/acidic cage `Y2537, W2558, Y2560, E2564` (orthologous to human `Q9P281` `Y2533, W2554, Y2556, E2560`), while `A2530` and `T2591` accommodate `H3A24` and `H2583, P2628, T2629` cradle `H3P30`, conferring selectivity for `H3K27me3` over `H3K9me3` (`interpro/panther/PTHR12505/PTHR12505-bioinformatics/RESULTS.md`).
2. **Central tandem Tudor domain (`PDB:8YE8`, residues 1905-2044; `PMID:40592879`)**: `Bahcc1TTD` selectively binds `H4K20me1` ($K_d = 40.4\,\mu\text{M}$ by ITC, vs $>800\,\mu\text{M}$ for `H4K20me2` and no binding to `H4K20me0` or `H4K20me3`) via the five-residue `Tudor-C` pocket `W1990, Y1998, F2020, D2022, D2024` (orthologous to human `Q9P281` `W1985, Y1993, F2016, D2018, D2020`); point mutations `Y1998A`, `D2022A`, or `D2024A` abolish `H4K20me1` binding.

## 2. Review of Existing MGI/InterPro GOA Rows & Harmonization with Human `BAHCC1`

`Bahcc1-goa.tsv` severely under-annotates mouse `Bahcc1`, carrying only `GO:0003682` (`IEA`) plus three phenotypic `IMP` rows while omitting `PMID:33139953` and `PMID:40592879` entirely:

- **`GO:0003682` `chromatin binding` (`IEA`, `InterPro:IPR001025`) -> `ACCEPT`**: Confirmed by `PDB:6VIL`, `PDB:8YE8`, and murine `Bahcc1` ChIP-seq; retained alongside the specific reader activities because the InterPro2GO rule supports only general chromatin binding.
- **`GO:0006325` `chromatin organization` (`IMP`, `PMID:32969152`) -> `KEEP_AS_NON_CORE`**: ATAC-seq in differentiating `Bahcc1`-depleted mESCs shows global loss of chromatin accessibility at H3K4me3-marked regions (`PMID:32969152`); valid broader chromatin process kept as non-core alongside the specific `NEW` epigenetic silencing and replication-origin annotations.
- **`GO:0030182` `neuron differentiation` (`IMP`, `PMID:32969152`) -> `MARK_AS_OVER_ANNOTATED`**: Most `Bahcc1`-depleted mESCs undergo early apoptosis upon differentiation induction, and surviving cells fail to induce neuronal gene programs (`PMID:32969152`). Per the participation test and consistent with `genes/human/BAHCC1/BAHCC1-ai-review.yaml`, `Bahcc1` is a general dual histone-mark chromatin reader and replication regulator rather than a dedicated neurogenic factor.
- **`GO:0007626` `locomotory behavior` (`IMP`, `PMID:16807365`, abstract-only) -> `MARK_AS_OVER_ANNOTATED`**: `KIAA1447`-targeted mice display hind leg motor dysfunction (`PMID:16807365`), a downstream pleiotropic organismal defect of perturbing an essential developmental chromatin reader.
- **Five `NEW` annotations harmonized with `human/BAHCC1`**:
  1. `GO:0061628` `histone H3K27me3 reader activity` (`IDA`, `PMID:33139953`) — murine `mBAHCC1BAH` structure `PDB:6VIL` and ITC.
  2. `GO:0140117` `histone H4K20me1 reader activity` (`IDA`, `PMID:40592879`) — murine `Bahcc1TTD` structure `PDB:8YE8` and ITC ($K_d = 40.4\,\mu\text{M}$).
  3. `GO:0045814` `negative regulation of gene expression, epigenetic` (`IMP`, `PMID:33139953`) — murine `Bahcc1Y2537A` knock-in impairs `Bahcc1` occupancy and derepresses Polycomb/HDAC-silenced `H3K27me3` target genes (`Hox`, `Cdkn2a/b`).
  4. `GO:0006270` `DNA replication initiation` (`ISS`, `PMID:40592879`, `supporting_entities: [UniProtKB:Q9P281]`) — transferred from human `BAHCC1` (`Y1993A` and KO reduce `MCM2/3` and `PCNA` chromatin loading and origin firing), corroborated in mouse by homozygous `Bahcc1^Y1998A` knock-in MEFs showing reduced `H4K20me1` and delayed S-phase progression after serum starvation release (`PMID:40592879`).
  5. `GO:0000785` `chromatin` (`IDA`, `PMID:33139953`) — ChIP-seq in murine leukemia cells demonstrates direct `Bahcc1` occupancy at `H3K27me3`-marked chromatin, abolished by `Y2537A`.
