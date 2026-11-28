# GPX3 notes

- Seeded `GPX3` for the human GPX family split covering `GPX1`, `GPX2`, and `GPX3` in PANTHER:PTHR11592.
- Deep research was unavailable in this environment: the GPX1 attempt failed for `falcon` and `perplexity-lite`, with only `claude_code` reported by the wrapper.
- Reviewed GPX3 from the cached UniProt and GOA records, the existing PTHR11592 family review, Reactome, and primary publications on purified human plasma GPX3.
- PMID:1897960 and PMID:3693360 support GPX3 as the secreted, tetrameric plasma glutathione peroxidase. PMID:3693360 directly measured activity on H2O2 and 13-hydroperoxy-9,11-octadecadienoic acid, which warrants an ontology request for a glutathione-dependent hydroperoxy-PUFA term rather than a `NEW` assertion on the historically phospholipid-labeled `GO:0047066`.
- The selenium-binding rows were marked over-annotated because human GPX3 contains selenocysteine as part of the mature polypeptide; that is not a ligand-binding molecular function.
