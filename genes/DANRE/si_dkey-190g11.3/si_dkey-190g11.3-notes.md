# Curation Notes: Danio rerio si:dkey-190g11.3 (UniProtKB:A8WHV4)

## Identity & Evolutionary Significance
- **ZFIN Symbol**: `si:dkey-190g11.3` (`ZDB-GENE-081104-341`; directory slug `si_dkey-190g11.3`; TrEMBL `UniProtKB:A8WHV4`, sequence version 1, 215 aa).
- **PANTHER 19.0 Subfamily**: `PANTHER:PTHR13610:SF18` (`PTN009011033`, leaf `PTN000341034`).
- **Three-Paralog Anamniote Retention**: Zebrafish retains three distinct `PTN000341010`-derived mitochondrial `PTHR13610` paralogs:
  1. `atpsckmt` (`UniProtKB:A3KPA0`, `SF8` — canonical `ATPSCKMT_N` + `VVIFGVP` Complex V subunit c methyltransferase),
  2. `fam173a` (`UniProtKB:Q5BLD9`, `SF5` — `ANTKMT` ortholog), and
  3. `si:dkey-190g11.3` (`UniProtKB:A8WHV4`, `SF18` — third vertebrate paralog conserved across Lepisosteiformes, Teleostei, and Amphibia [*Xenopus tropicalis* `A0A8J0QPG4`], lost in Amniota).

## Sequence & Structural Motif Evidence (`PTHR13610-bioinformatics`)
- **N-terminal TM + `ANTKMT_N` `preMT` Cassette**: Retains a 19-aa hydrophobic transmembrane segment (`28-AASGAFLAGVYGLWTLFAL-46`, KD `1.53`) immediately followed by the 4-residue-inserted `Pfam:PF28400` `ANTKMT_N` cassette (`47-PGFRKVPICLKVPYLPSS-64`).
- **Intact 7BS Catalytic Core**: Retains Motif I `83-ADLGSGDGRLVF-94` (`Asp84`, `Gly86`), Motif Post-I `104-TGFEINSIL-112` (`Glu107`), and C-terminal `β7` di-aromatic cage `Trp198`/`Tyr200`.
- **Remodeled `β4` Pocket**: Carries `148-VTVFLAP-154` (`Leu152` at the position of human `ATPSCKMT` `Gly161`), grouping `SF18` architecturally with `SF5` (`ANTKMT`) rather than `SF8`/`SF9` (`ATPSCKMT`).

## Annotation Decisions
- `GO:0005739` (`mitochondrion`, `IBA`) -> `ACCEPT`.
- `GO:0016279` (`protein-lysine N-methyltransferase activity`, `IBA` and `IEA`) -> `ACCEPT`.
- `GO:1905706` (`regulation of mitochondrial ATP synthesis coupled proton transport`, `IBA` from `PTN001784178`) -> `REMOVE` (`PROPAGATION_BAD`, `[WRONG_ORTHOLOG_OR_PARALOG, FUNCTIONAL_DIVERGENCE]`, `SUBSTITUTED` on `Q6P4H8:G161` -> `A8WHV4:L152`, `GO_CENTRAL` `OVER_PROPAGATION` defect).
- Recorded `BIOLOGY` / `BP_DARK` `knowledge_gaps` entry for the uncharacterized physiological substrate of `SF18`.
