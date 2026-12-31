# TRP4 (YDR354W, P07285) notes

Pathway context: TRPSYN-PWY-1 step 2, anthranilate phosphoribosyltransferase (EC 2.4.2.18).

- [source: PMID:2428012 "The TRP4 gene of Saccharomyces cerevisiae, encoding the anthranilate phosphoribosyl transferase, was isolated and subcloned by functional complementation in yeast."]
- Function/EC/cofactor/subunit [UniProt:P07285]: PRPP + anthranilate -> PRA + PPi; Mg2+; homodimer (PMID:33682790 per UniProt, not cached); crystal structures 7DSJ-7DSR.
- trp4 mutants resist 5-FAA [source: PMID:10790693 "trp1, trp3, trp4 or trp5 strains, which lack enzymes required for the conversion of anthranilic acid to tryptophan, are resistant to 5-fluoroanthranilic acid"]
- Curation decisions: GO:0016757 (InterPro2GO generic glycosyltransferase) MODIFY -> GO:0004048. Nucleus HDA kept non-core. chorismate metabolic process (superpathway RCA) MARK_AS_OVER_ANNOTATED.

## 2026-12-15 PANTHER 19.0 IBA Phylogenetic Context Audit
- Generated `TRP4-phylo.yaml` (`PANTHER:PTHR43285`, 124 leaves across 92 species; `TRP4` / `UniProtKB:P07285` at leaf `PTN000230159` in `PTHR43285:SF2`, 10 steps below LUCA family root `PTN000230153` across 0 duplications, path length 2.337).
- Added structured `propagation_review` (`NO_FAILURE_CORE`) and verbatim `TRP4-phylo.yaml` quotes (cross-referencing `interpro/panther/PTHR43285/PTHR43285-review.yaml`) on both GOA `IBA` rows, and updated `GO:0005737` (`cytoplasm`, `HDA`, `PMID:14562095`) to `TOO_GENERAL` under the eukaryotic cytoplasm policy alongside accepted `GO:0005829` (`cytosol`, `is_active_in`):
  - `GO:0000162` (`L-tryptophan biosynthetic process`, `PTN000230153`, 3 eukaryotic `SF2` seeds: self `SGD:S000002762`, 1:1 ascomycete ortholog `PomBase:SPBC16G5.08` `trp4` at 41% identity, and *Arabidopsis* `AGI_LocusCode:AT5G17990` `PAT1` at 33% identity): `ACCEPT` (`NO_FAILURE_CORE`).
  - `GO:0005829` (`cytosol`, `PTN000230153`, single soluble bacterial seed `UniProtKB:P30177` *E. coli* `ybiB` in `PTHR43285:SF4`, 6 steps below LUCA root, 16% identity over 308 aligned columns): `ACCEPT` (`NO_FAILURE_CORE`; `SOUND` in `PTHR43285-review.yaml`).
