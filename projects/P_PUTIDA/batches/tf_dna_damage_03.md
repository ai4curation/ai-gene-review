# TF batch 3: DNA-damage regulation

Date: 2026-12-13. Ada re-reviewed; the existing COMPLETE LexA2 ImuABC review reused
and validated, with its two direct promoter relationships added to the TF pilot.

| Gene | Review | Regulatory evidence | Outcome |
| --- | --- | --- | --- |
| Ada / Q88PZ2 | [review](../../../genes/PSEPK/ada/ada-ai-review.yaml) | [one relationship](../../../genes/PSEPK/ada/ada-regulatory-evidence.yaml) | Separates conserved repair chemistry from measured positive regulation in PaW85; corrects the methylation interpretation and overstatement of promoter binding. |
| LexA2 / P59479 | [review](../../../genes/PSEPK/lexA2/lexA2-ai-review.yaml) | [two relationships](../../../genes/PSEPK/lexA2/lexA2-regulatory-evidence.yaml) | Preserves the narrow SOS/ImuABC scope and captures repression of the shared cassette promoter and PP_3901. |

Ada's 13 original GOA annotation payloads are preserved. The redundant NEW
alkylation-repair row is withdrawn; the DNA-repair refinement already supplies it.
DNA dealkylation is explicitly inferred from the repair reaction. Positive
transcriptional regulation is supported by the ada mutant phenotype. No extra
activator molecular-function term is manufactured from promoter dependence alone.
The existing LexA2 review is unchanged.

The Ada experiment uses PaW85, described as isogenic to KT2440. Its multicopy
reporter supports activation but not physical occupancy. The neighboring alkA-ada
transcriptional unit is proposed. The B-box deletion abolishes induction, whereas
A-box perturbations have different effects. gcdH remains motif-only; alkB is not
asserted as a target. MMS/MNNG are exposures, not demonstrated reversible ligands.

LexA2 binding and expression evidence supports two direct promoter edges. LexA1
also controls PP_3901; downstream prophage genes are not additional direct LexA2
targets. Damage-tolerance execution belongs to ImuA/ImuB/DnaE2, while LexA2
regulates their expression. No complete-regulon claim follows from these subsets.

Primary sources: [PMID:24098441](https://doi.org/10.1371/journal.pone.0076198),
[PMID:15458417](https://doi.org/10.1111/j.1365-2958.2004.04260.x), and
[PMID:17933893](https://doi.org/10.1128/JB.01213-07). The missing Ada paper was
fetched through the publication helper. Existing provider research, UniProt,
GOA and publication caches were preserved. Full-text access limitations for
LexA2 and the previously completed source audit are recorded in its notes.

## Validation

Both `just validate PSEPK ada` and `just validate PSEPK lexA2` pass, including
LinkML sidecar structure, identity, declared references and supporting quotations.
The explicit quote gate verifies all 23 quotations across the changed review and
two sidecars. All four history records validate. A read-only annotation-reviewer
consultation found no further material biological corrections.

All 13 original Ada annotation payloads, the LexA2 review, existing UniProt/GOA,
provider research and artifacts, and existing primary caches were checked against
the base commit and remain unchanged except for authored review decisions. The
runtime and lockfile were preserved; no local environment was created.

The census was regenerated from current repository inputs: all 1,035 input and
seven output hashes verify. Its review-file inventory incorporates changes already
on main; candidate counts are unchanged. Allocated campaign storage measured
26.66 GiB (28.62 GB), counting the shared Git store once.

The required `just validate-all` run passed schema validation for all 14,063 gene
reviews. Its remaining corpus-wide stages were still running when this report
was prepared; the PR records the final outcome separately. Scoped checks above
are complete.

The calibration now has ten validated full-review cases of twenty scoped cases,
with 25 relationships across the three batches. This is not the whole-proteome
completion fraction: the provisional census contains 422 main TF candidates.
