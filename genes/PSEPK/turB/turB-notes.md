# TurB identity, regulatory scope and evidence limits

## 2026-12-13: identity

UniProt Q88GF9 anchors PP_3765 in KT2440. [PMID:28851281](https://doi.org/10.1186/s12866-017-1091-6) explicitly identifies PP_3765 as TurB, distinct from TurA/PP_1366. MvaT is a family label here, not a reason to merge paralogs. The 119-residue source record was fetched with the explicit accession; it has no GOA rows. It remains unchanged.

## Regulatory function and physical association

[PMID:19788653](https://doi.org/10.1111/j.1462-2920.2009.02064.x) reports deletion-dependent transcriptional effects in KT2440, with both signs and a profile distinct from TurA. The abstract is available; detailed target-level assertions are not extracted from its inaccessible full text.

[PMID:26590283](https://doi.org/10.1128/AEM.03071-15), full Results and methods, measures His-tagged TurB-associated DNA and deletion-responsive transcription in KT2440(pCAR1). ChAP cross-linking captures heteromeric as well as homomeric assemblies. It establishes DNA association, not intrinsic base contacts by each TurB subunit. The regulatory review retains generic DNA binding and transcription regulation, without asserting canonical motif-specific TF activity.

The car-cluster relationship records a positive functional effect in early stationary phase: transcript levels fall after turB deletion. Directness is unresolved. The target is on pCAR1 and receives no reference-chromosome PP locus. This is pathway regulation, not carbazole degradation by TurB. The study's perturbation-defined regulon is not copied into a direct-target list; growth phase and plasmid carriage are conditions, not ligands.

[PMID:28851281](https://doi.org/10.1186/s12866-017-1091-6) quantifies growth-phase-dependent protein abundance and provides a separate reason to retain temporal context. The DNA-association study used logarithmic-phase occupancy mapping, so its peaks cannot automatically explain stationary-phase effects.

## Research and unresolved work

Bounded searches covered TurB, PP_3765, Q88GF9, the 2010 regulon paper and the 2016/2017 studies. Missing Falcon research was attempted through the retained client; authentication failed. The fallback's quota had already failed in this session. No provider artifact was invented. FEBA retrieval also failed; no phenotype absence is inferred. Notes hold this manual synthesis.

A matched occupancy/transcription experiment with clean complementation and promoter perturbation is needed to distinguish local from indirect effects. Purified TurB and defined partner mixtures would resolve intrinsic DNA contacts. No complete direct regulon or universal activating/repressing role is claimed.
