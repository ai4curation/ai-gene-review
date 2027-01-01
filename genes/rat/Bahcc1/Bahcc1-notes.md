# Curation Notes for Rat `Bahcc1` (`UniProtKB:D3ZX10`)

*External deep-research provider note*: Affinage is human-only, and RGD does not provide hand-written narrative MOD gene descriptions (see `projects/MOD_DESCRIPTIONS.md`).

## 1. Family Context and Structural Coordinates (`UniProtKB:D3ZX10`, sv 4, 2651 aa)

Rat `Bahcc1` (`RGD:1306500`) is the unreviewed (`PE   4: Predicted;`) 1:1 ortholog of human `BAHCC1` (`UniProtKB:Q9P281`) and mouse `Bahcc1` (`UniProtKB:Q3UHR0`) in `PANTHER:PTHR12505:SF22` (`BAH AND COILED-COIL DOMAIN-CONTAINING PROTEIN 1`). Cross-family alignment in `interpro/panther/PTHR12505/PTHR12505-bioinformatics/RESULTS.md` confirms complete conservation of all dual histone-mark reader motifs on `D3ZX10` (sv 4):

1. **C-terminal BAH domain (`IPR001025`, residues 2525-2645)**: Intact four-residue aromatic/acidic H3K27me3-binding cage at `Y2545, W2566, Y2568, E2572` (orthologous to human `Q9P281` `Y2533, W2554, Y2556, E2560` and mouse `Q3UHR0` `Y2537, W2558, Y2560, E2564`), `-3` pocket alanine `A2538`, and compact 18-residue `SF22` inter-strand segment.
2. **Central tandem Tudor domain (`IPR048924` / `IPR047411`)**: Intact five-residue `Tudor-C` mono-methyllysine pocket at `W2000, Y2008, F2030, D2032, D2034` (orthologous to mouse `Q3UHR0` `W1990, Y1998, F2020, D2022, D2024`).
3. **Subfamily-diagnostic N-terminal site**: Carries `F788` (`DLVEFARI`), matching `SF22` (`Q9P281` `F783`, `Q3UHR0` `F787`) rather than the mammalian `TNRC18` (`SF21`) Sin3-PAH-binding leucine (`O15417` `L760`).

## 2. Annotation Review Summary

- **`GO:0003682` `chromatin binding` (`IEA`, `InterPro:IPR001025`) -> `ACCEPT`**: `D3ZX10` carries both `IPR001025` (`BAH_dom`) and `IPR048924` (`BAHCC1-like_Tudor`) with 100% conservation of the structurally validated murine `Bahcc1` H3K27me3-binding (`PMID:33139953`) and H4K20me1-binding (`PMID:40592879`) active-site cages, anchored via `propagation_review.residue_claims` to `PANTHER:PTHR12505#bah_methyllysine_cage` and `PANTHER:PTHR12505#ttd_h4k20me1_cage`.
- Because `D3ZX10` is a predicted TrEMBL entry (`PE   4: Predicted;`) with zero species-specific experimental publications in *Rattus norvegicus*, no speculative `NEW` annotations are minted; the absence of direct rat functional characterization is recorded in `knowledge_gaps`.
