# Curation Notes for Zebrafish `tnrc18` (`UniProtKB:X1WHA2`)

*External deep-research provider note*: Affinage is human-only, and ZFIN does not provide hand-written narrative MOD gene descriptions (see `projects/MOD_DESCRIPTIONS.md`).

## 1. Family Context and Structural Coordinates (`UniProtKB:X1WHA2`, sv 1, 2936 aa)

Zebrafish `tnrc18` (`ZFIN:ZDB-GENE-100326-1`) is an unreviewed (`PE   4: Predicted;`) teleost member of `PANTHER:PTHR12505:SF21` (`TRINUCLEOTIDE REPEAT-CONTAINING GENE 18 PROTEIN`), orthologous to human `TNRC18` (`UniProtKB:O15417`) and mouse `Tnrc18` (`UniProtKB:Q80WC3`). Cross-family alignment in `interpro/panther/PTHR12505/PTHR12505-bioinformatics/RESULTS.md` identifies both conserved reader pockets and notable non-mammalian divergence on `X1WHA2` (sv 1):

1. **C-terminal BAH domain (`IPR001025`, residues 2785-2930)**: Retains an intact aromatic/acidic `[YF]/W/Y/E` methyl-lysine cage at `F2805, W2826, Y2828, E2832` (exhibiting a conservative teleost `Tyr->Phe` substitution at the first aromatic wall relative to human `O15417` `Y2837, W2858, Y2860, E2864`), along with `-3` pocket `A2798`, `ARKS`-contacting triad `H2872, D2874, N2876`, and the `SF21`-diagnostic 43-residue inter-strand insertion (`E2832` to `H2876` span).
2. **Central tandem Tudor domain (`IPR048924`)**: Completely conserves the five-residue `W/Y/F/D/D` mono-methyllysine pocket at `W2229, Y2237, F2259, D2261, D2263`.
3. **Divergence at the mammalian Sin3-PAH-interacting motif**: Whereas 13/13 mammalian `SF21` orthologs carry a central leucine (`O15417` `L760` in `ELADLARL`) essential for binding the Sin3A PAH domain (`PMID:37938770`), all 7 non-mammalian `SF21` orthologs lack Leu at this column; zebrafish `X1WHA2` carries `Y779` (`ELADYTQL`).

## 2. Annotation Review Summary

- **`GO:0003682` `chromatin binding` (`IEA`, `InterPro:IPR001025`) -> `ACCEPT`**: `X1WHA2` carries `IPR001025` (`BAH_dom`) and `IPR048924` (`BAHCC1-like_Tudor`) with an intact `F2805/W2826/Y2828/E2832` BAH methyl-lysine cage and an intact `W2229/Y2237/F2259/D2261/D2263` TTD pocket, verified via `propagation_review.residue_claims` (`RETAINED` at `W2826` and conservative aromatic `SUBSTITUTED` `Y->F` at `F2805` on `PANTHER:PTHR12505#bah_methyllysine_cage`).
- Because `X1WHA2` is uncharacterized in *Danio rerio* (`PE   4: Predicted;`) and diverges at the mammalian `L760` Sin3-interaction residue (`Y779`), no speculative `NEW` annotations are added; the biochemical consequences of `F2805` and `Y779` and the untested TTD pocket are documented in `knowledge_gaps`.
