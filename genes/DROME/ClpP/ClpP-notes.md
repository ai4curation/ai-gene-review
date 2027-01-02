# ClpP (CG5045, Q9VKY3) notes

## 2026-10-09 review session (module dmel_mitochondrial_clpxp)

- Deep research: ClpP-deep-research-falcon.md (first run completed after wrapper timeout).
- Matsushima et al. 2017 (S2 cells, full text):
  - [source: PMID:28814717 "ClpXP is composed of a proteolytic subunit, ClpP, and a chaperone-like subunit, ClpX, which carries an ATPase associated with diverse cellular activities (AAA+) domain6, 7."]
  - catalytic mutant: [source: PMID:28814717 "we established a copper-inducible cell line expressing a catalytically inactive ClpP mutant (S124A) in which the conserved serine in the proteolytic active site was replaced with alanine."]
  - substrate: [source: PMID:28814717 "Collectively, our results strongly suggest that DmLRPPRC1 is a specific substrate of ClpXP in Drosophila cells."]
  - complex: [source: PMID:28814717 "FLAG-tagged ClpX is co-immunoprecipitated with ClpP and DmLRPPRC1 but not DmSLIRP1."]
- Pareek et al. 2018: [source: PMID:30374414 "overexpression of another matrix protease, ClpP, partially rescued the defects associated with Lon inactivation, possibly by reducing the burden of unfolded mitochondrial proteins."]
- Per deep research (not cached): ClpP knockout is lethal; tissue loss gives cristae defects and
  photoreceptor degeneration [source: file:DROME/ClpP/ClpP-deep-research-falcon.md "whole-animal ClpP knockout is **lethal**"].

## Decisions
- Core MF: serine-type endopeptidase activity in mitochondrial endopeptidase Clp complex.
- ATP-dependent peptidase activity (IBA/IEA): KEEP_AS_NON_CORE; ATP dependence is supplied by ClpX
  (holoenzyme-level activity). ClpX core function uses contributes_to GO:0004176.
- serine hydrolase activity (HDA) and ATPase binding (IBA): KEEP_AS_NON_CORE.


## 2026-12-13 IBA propagation audit (Batch L)
- Generated `ClpP-phylo.yaml` (PANTHER 19.0, `PTHR10381`, LUCA root `PTN000043558`, 672 leaves) and added `reference_review` for `ClpP-deep-research-falcon.md`.
- Reclassified `GO:0006515` (`protein quality control`, `IBA`) and `GO:0009368` (`endopeptidase Clp complex`, `IBA`) from `MODIFY` to `ACCEPT` (`NO_FAILURE_CORE`), aligning with `human/CLPP`, `worm/clpp-1`, and the 2026-11-14 maintainer ruling: `PTN000043558` is the LUCA root spanning bacterial cytosolic (`P0A6G7`), *Arabidopsis* plastid, and metazoan mitochondrial ClpPs, so those rows' own evidence supports the compartment-neutral family terms while fly mitochondrial specificity is already asserted on `GO:0141164` (`IGI`, `TAS`) and `GO:0009841` (`IDA`). Removed the unvetted ARBA `CC:SUBUNIT` UniProt quote on `GO:0009368`.
- Added `propagation_review` across all five `IBA` rows (`GO:0004252`, `GO:0006515`, `GO:0009368` `NO_FAILURE_CORE`; `GO:0004176`, `GO:0051117` `NO_FAILURE_NON_CORE`).
