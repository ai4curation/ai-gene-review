# GPX1 notes

- Seeded `GPX1` for the human GPX family split covering `GPX1`, `GPX2`, and `GPX3` in PANTHER:PTHR11592.
- `just deep-research-falcon human GPX1 --fallback perplexity-lite` failed because neither `falcon` nor `perplexity` were available; the wrapper reported only `claude_code`.
- Reviewed the stub from the cached UniProt and GOA records, the existing `interpro/panther/PTHR11592/PTHR11592-review.yaml`, Reactome reactions, and primary PMID evidence cached under `publications/`.
- Core enzyme evidence: PMID:36608588 directly compares purified recombinant human GPX1, GPX2, and GPX4 against a panel of hydroperoxides and supports GPX1/GPX2 soluble peroxide and hydroperoxy fatty-acid reduction; PMID:11115402 supports GPX1 reduction of 12-HpETE in the platelet 12-lipoxygenase branch; PMID:12893824 supports c-Abl/Arg SH3 and tyrosine-kinase binding as non-core GPX1 regulatory interactions.
- Curation cautions: GPX1 perturbation or genotype studies support redox phenotypes, but most do not make GPX1 a direct participant in selenium sensing, proteasome regulation, apoptosis, hormone response, or mammary epithelial proliferation.
