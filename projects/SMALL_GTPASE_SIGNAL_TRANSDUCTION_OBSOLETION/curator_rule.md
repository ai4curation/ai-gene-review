# Reviewing small-GTPase biological process annotations

Keep named pathways such as septation initiation signaling (SIN, `GO:0031028`) and their regulation. In gene reviews, retire `GO:0007264`, the generic Ras, Rho, Rac, Cdc42, Rab, Ran, Rap, Ral and Arf signaling classes, and their regulation terms. Check incoming rows, `NEW` proposals, replacements and `core_functions.directly_involved_in`. [Project decision](../SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION.md#decision) · [Term inventory](target_terms.tsv)

1. **Preserve the mechanism.** Keep the switch’s GTPase activity. For a GEF or GAP, pair `has_input` (`RO:0002233`, the demonstrated GTPase) with `part_of` (`BFO:0000050`, the process this activity serves). Annotate the process directly as well. Keep substrate–process pairs separate when their evidence differs. For a GDI, effector or scaffold, record its demonstrated activity or partners and the specific process the evidence supports. [Worked GEF example](../../genes/human/ARHGEF15/ARHGEF15-ai-review.yaml)
2. **Assign the sign from the downstream phenotype.** Loss that reduces the process supports positive regulation. Loss that increases it supports negative regulation. GTP loading alone leaves the sign open. PomBase pairs Gap1 GAP activity on Ras1 with positive regulation of mating projection assembly. For Rga4, the Cdc42 study and a separate PomBase process row support positive regulation of bipolar polarity. The Rho2 activity extension explicitly records negative regulation of the cell integrity MAPK cascade. [PomBase annotations](group_practice_pombase_case_study_terms.tsv) · [Cdc42 study](https://pubmed.ncbi.nlm.nih.gov/18328707/) · [Rho2 study](https://pubmed.ncbi.nlm.nih.gov/20164182/)

| What the incoming BP row supports | Review action |
| --- | --- |
| Its source identifies a specific downstream process. | `MODIFY` and list that process in `proposed_replacement_terms`. |
| A more specific retained process entails this term through GO `is_a` or `part_of`. | `TOO_GENERAL`. Name the retained process. |
| The source establishes only cycle membership, or the switch relationship and its demonstrated outputs are already preserved and the family term adds no process claim. | `MARK_AS_OVER_ANNOTATED`. Say where the review preserves the biology. |
| The paper establishes a switch interaction but leaves its downstream process unresolved. | `UNDECIDED`. Preserve the interaction and record the open question. |

Preserve the incoming row and cite any independent evidence for extensions. For an IBA marked `MARK_AS_OVER_ANNOTATED` or `REMOVE`, run `just phylo ORGANISM GENE`, quote the term’s node summary and explain what transfers. Reserve `REMOVE` for an independently demonstrated error. Withdraw family-level `NEW` proposals and preserve their supported substrates and processes.
