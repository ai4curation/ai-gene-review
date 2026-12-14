# ASPFU pptA notes

## 2026-11-06 PTHR12215 audit

- Family context: `pptA`/Q4X1W0 is in `PANTHER:PTHR12215:SF10`, the Sfp-type phosphopantetheinyl transferase subfamily that also contains budding-yeast `LYS5`, fission-yeast `lys7`, and *Emericella nidulans* `npgA`.
- PAINT context: `PTN000259224` asserts cytosol, holo-[acyl-carrier-protein] synthase activity, and protein maturation at the broad root; `PTN000954835` asserts L-lysine biosynthesis at a fungal node and is seeded by `UniProtKB:Q4X1W0` plus SGD/PomBase descendants.
- The core PptA reaction is protein phosphopantetheinylation. It modifies AarA, the lysine-biosynthesis alpha-aminoadipate reductase, and multiple NRPS/PKS carrier-domain enzymes. The individual PHI-base annotations to DHN-melanin, TAFC, fumiquinazoline C, fumigaclavine C, fumagillin, and gliotoxin biosynthesis are direct carrier-domain natural-product pathway assertions rather than distant phenotypes, and only the older broad pigment row needs refinement to DHN-melanin biosynthesis.
- Deep research using `falcon` with `perplexity-lite` fallback was attempted but failed because this checkout only exposed the `claude_code` provider.
- Literature search found no newer direct PptA biochemical paper that supersedes Neville 2005 or Johns 2017. Song et al. 2026 (PMID:41498629) is relevant to fumiquinazoline C biology and virulence, but it studies CsdA-LaeB regulation rather than PptA function directly.


## 2026-12-13 Single-organism IBA distance review (Batch J)

- Generated `pptA-phylo.yaml` (`PANTHER 19.0`, `PTHR12215:SF10`) and added `propagation_review` and verbatim tree-summary citations across all four GOA `IBA` rows (`GO:0005829`, `GO:0008897`, `GO:0009085`, `GO:0051604`).
- Retained `GO:0051604` (`protein maturation`, single-seed `R1` Tier 5 `IBA` at root `PTN000259224` from human `AASDHPPT`/`UniProtKB:Q9NRN7`, 27% identity over 214 aligned columns across Opisthokonts `PTN000259227`) as `ACCEPT` (`NO_FAILURE_CORE`), confirming the prior `2026-11-06` curation resolution (`2026-11-06T022435Z-claude-code-9d6f6b`) because `GO:0018215` (`protein phosphopantetheinylation`) sits under `GO:0036211` (`protein modification process`) and excludes both `GO:0051604` and `GO:0018065` (`protein-cofactor linkage`) in its `is_a`/`part_of` ancestor closure (`sqlite:obo:go`), and is already asserted on `pptA` as a separate `NEW` `IDA` row (`PMID:15719355`, `PMID:28720735`); recorded the ontology parentage question in `suggested_questions` (note: `yeast/LYS5` still carries `MODIFY GO:0051604 -> GO:0018215` alongside its `NEW GO:0018215` row and should be aligned in a follow-up pass).
- Removed the uninformative `DR:PANTHER`-only UniProt quote from the `GO:0008897` `IEA` (`GO_REF:0000120`) row (`uniprot_quote_dr_family_only`).
