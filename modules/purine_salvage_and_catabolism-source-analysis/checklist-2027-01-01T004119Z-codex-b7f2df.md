# Toxoplasma adenosine kinase at the AMP salvage step

Checked 2027-01-01 00:43 UTC against main `d6c743721a1f`.

- Schumacher et al. compared the unliganded T. gondii enzyme with complexes containing adenosine and a phosphate donor analogue. The structures support the donor-pocket rearrangement described for TgAK. [Primary structural study](https://pubmed.ncbi.nlm.nih.gov/10669608/)
- Table S4 assigns the extracellular tachyzoite protein at TGME49_250880 to cytosol. The two classifier outputs use the same dataset. The species-level 363-residue sequence matches residues 103–465 of the longer ME49 translation. The atlas supports cytosolic AMP salvage by inference and leaves the translation start and site of turnover experimentally unresolved. [Protein atlas](https://pubmed.ncbi.nlm.nih.gov/33053376/) · [Sequence comparison](../../genes/TOXGO/AK/AK-bioinformatics/RESULTS.md)
- The module rendered and passed validation with the same four adenosine deaminase family warnings as main. All 54 quotations verified, including the atlas method, table header and locus row. Strict validation of TOXGO AK and session history validation passed.
- Of 422 open PRs, only #5076 edits this module. The trial merge reproduced the pre-existing conflict outside the TgAK change.
- Module SHA-256 `60e22466f9e32347dabf20556b129f86464c2e4ea949603abe3925a242270035`. Module validator log SHA-256 `e0b60dd6a3e17df95d30bdd5f692ea4585e0e1aec18762c33a1ad1a8eb5b0d15`. [Session history](../../history/modules/purine_salvage_and_catabolism/2027-01-01T004119Z-codex-b7f2df.yaml)
