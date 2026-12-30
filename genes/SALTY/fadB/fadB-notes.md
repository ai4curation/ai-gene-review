# SALTY fadB review notes

## 2026-11-06 comparative enterobacterial review

All seeded non-review annotation fields and inherited authored NEW rows are preserved. Default Falcon was attempted for this target and returned an authentication HTTP403; no provider report was fabricated. Manual evidence review used the frozen UniProt record, the cached primary abstracts, full PMC full texts of PMID12057976/16385050 captures, and comparative review35892328. Existing shared publications were not refreshed.

LT2 identity is verified from authoritative UniProt and the 2006 genomic construct methods: Q9L6L5; gene fadB. The paper uses sequence-verified LT2 amplicons but gives no separate accession for each insert. WT utilization, fadR derepression, intracellular acyl-CoA chemistry and full fatty-acid consumption are distinct claims. LT2 paired fadBA exchange does not separate FadA and FadB efficiencies. No PA14/Pa10348 purified-enzyme kinetics are transferred. The 2006 CoA pools demonstrate condition-specific comparative outcomes, not universal complete oxidation by any protein alone.

Hydratase, NAD-dependent dehydrogenase and isomerase are distinct catalytic activities of the alpha subunit, not autonomous complete-pathway activity. E. coli mutant-complex assays support site assignments. LT2 individual reaction/oligomer claims remain explicit ortholog inference. Hydroxybutyryl-CoA epimerase is retained as auxiliary/non-core; no process is added from knockout necessity alone.

All six PAINT lineage checks found no IRD/IKR losses. Broad true terms are refined rather than rejected. No new biological-process annotations were manufactured, and no additional annotation rows were needed for this audit. Specific core complex/location roles can be inferred without claiming new target-specific localization measurements. Full acquisition files remain ignored; scoped quotations and source hashes are in ECOLI/fadE/fadE-source-analysis/enterobacterial-evidence.md.

## 2026-11-06 — PR6136 description scope

Moved source-assessment wording out of the standalone description. Prior source-qualified summary retained here:

FadB is the multifunctional alpha subunit of the cytoplasmic FadBA fatty acid oxidation complex in Salmonella Typhimurium LT2. Its hydratase and NAD-dependent (3S)-3-hydroxyacyl-CoA dehydrogenase domains perform consecutive beta-oxidation reactions; cis-3/trans-2 enoyl-CoA isomerization and hydroxyacyl-CoA epimerization provide additional substrate-processing activities. These individual reactions are supported by conserved FadB architecture and curated ortholog inference; LT2 fadBA gene-exchange experiments establish pathway contribution without assigning the efficiency difference to an individual FadB active site.


## 2026-12-14 PANTHER 19.0 IBA phylogenetic audit

- Generated `fadB-phylo.yaml` against PANTHER 19.0 (`PTHR43612`, 67 leaves; LT2 `Q9L6L5` leaf `PTN001911948` in `PTHR43612:SF3` lies 4 steps below LUCA root `PTN000592895` across `HORIZONTAL_TRANSFER` node `PTN005172903` and joins 1:1 Enterobacteriaceae ortholog *E. coli* `P21177` at `PTN001911947`, tree distance `0.056`, `95.5%` identity over `705` aligned columns / `96.7%` coverage).
- Audited all 3 GOA `IBA` rows (`GO:0004300`, `GO:0006635`, `GO:0016509`), recording `propagation_review` (`NO_FAILURE_CORE`, aligned with `PTHR43612-review.yaml` `SOUND` root assessments), replaced `DR:PANTHER`-only UniProt quotes with verbatim `fadB-phylo.yaml` quotes, and added an explicit `NEW` `ISS` `GO:0005737` (`cytoplasm`, `with: UniProtKB:P21177`, [PMID:334745]) row to ground the cytoplasmic locations asserted in `core_functions` without claiming a target-specific LT2 fractionation measurement.
