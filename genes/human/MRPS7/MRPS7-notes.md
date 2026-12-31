# MRPS7 review notes

## Deep research

Automated deep research could not be generated: `just deep-research-falcon` failed
(Edison API 402 Payment Required; perplexity-lite fallback unavailable) and
`just deep-research-openai` failed with 401. The review uses the cached literature and
the UniProt record directly.

## Literature used

- Menezes et al. 2015, COXPD34 [source: PMID:25556185 "MRPS7 is a 12S ribosomal RNA-binding subunit of the small mitochondrial ribosomal subunit, and is required for the assembly of the small ribosomal subunit"]; rescue in patient fibroblasts [source: PMID:25556185 "Exogenous expression of wild-type MRPS7 in patient fibroblasts rescued complexes I and IV activities"].
- Amunts et al. 2015, human mitoribosome cryo-EM [source: PMID:25838379 "The head domain of the small subunit, particularly the messenger (mRNA) channel, is highly remodeled"] (abstract only).
- Greber and Ban 2016 review [PMID:27023846] (abstract only).

## Curation decisions

- Structural constituent of ribosome, rRNA binding, mitochondrial small ribosomal
  subunit and mitochondrial translation are the core annotations.
- mRNA binding (IBA) and generic RNA binding (HDA) kept as non-core: plausible/true but
  not the demonstrated function of the human protein.
- Mitochondrial inner membrane (Reactome TAS, NAS, ARBA) kept as non-core: reflects the
  peripheral membrane association of the whole mitoribosome; uS7m sits in the
  small-subunit head in the matrix.

## Disease context (dismech)

dismech `Combined_Oxidative_Phosphorylation_Deficiency_34` used only as a literature lead.


## PANTHER 19.0 IBA Phylogenetic Context Audit (2026-12-23)

- Generated `MRPS7-phylo.yaml` (`PTHR11205:SF19`, leaf `PTN002477095`, 242 aa) and added structured `propagation_review` + verbatim `MRPS7-phylo.yaml` quotes across all 6 GOA `IBA` rows:
  - `GO:0003729` (`KEEP_AS_NON_CORE`, `NO_FAILURE_NON_CORE`), `GO:0003735` (`ACCEPT`, `NO_FAILURE_CORE`), and `GO:0005840` (`ACCEPT`, `NO_FAILURE_CORE`) at LUCA speciation node `PTN000128889` (`target_in_seed_clade: true`).
  - `GO:0005763` (`ACCEPT`, `NO_FAILURE_CORE`) at Unikonts speciation node `PTN008962817` (`0` duplications, `self_seed: true`, `target_in_seed_clade: true`, bovine `Q3T040` at 87% identity).
  - `GO:0006412` (`ACCEPT`, `NO_FAILURE_CORE`) and `GO:0019843` (`ACCEPT`, `NO_FAILURE_CORE`) at `PTN000128889`: single-leaf seeds (`P46782` cytosolic RPS5 paralog and `P02359` *E. coli* uS7 ortholog; `target_in_seed_clade: false`), justified by universal uS7 conservation in small-subunit rRNA binding and translation plus human *MRPS7* disease/cryo-EM evidence (`PMID:25556185`, `PMID:25838379`).
- Reviewed and cited `MRPS7-deep-research-claude-code.md` (`HIGH` / `VERIFIED`).
