# ADK review notes

## 2026-11-29

- Seed: human ADK, UniProtKB:P55263, the only human reviewed member of PTHR45769:SF3.
- `just paint-losses human ADK` reported no IRD or IKR on the ADK lineage.
- Deep research was attempted with `just deep-research-falcon human ADK --fallback perplexity-lite`; Falcon failed because the `templates/gene_research_go_focused.md` template was unavailable to the `deep-research-client` invocation, and the Perplexity fallback had no configured provider credentials. This file records manual synthesis instead of creating a provider-named deep-research file.
- Two production human GO-CAMs contain ADK activities for the 2025 modified-adenosine toxic-metabolite-repair work:
  - `gocams/68b0f0d000003631/68b0f0d000003631-src.yaml` models ADK phosphorylation of N(6)-methyladenosine upstream of MAPDA/ADAL deamination.
  - `gocams/68b0f0d000003705/68b0f0d000003705-src.yaml` reuses the same ADK activity and links the N(6)-methyl-AMP product to PRKAA1 inhibition.
- The ADK family does not need a module in this PR: the multi-enzyme toxic-metabolite-repair unit is ADK plus MAPDA/ADAL, whose family is outside this A-F lane, and the two production GO-CAMs already cover the concrete human process.
