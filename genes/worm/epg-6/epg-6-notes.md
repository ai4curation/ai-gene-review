# epg-6 (Q86MP3) review notes

Deep research: `just deep-research-falcon worm epg-6` was attempted (2026-10-08) but the
falcon provider timed out and perplexity was unavailable, so no deep-research file was
produced. The review is based on cached publications, the UniProt record and PubMed searches.

## Key facts
- WD40 PROPPIN of the WIPI3/WIPI4 (yeast Hsv2) group [PMID:30871075 "Caenorhabditis elegans EPG-6 belongs to the other PROPPIN group together with yeast HSV2 and human WIPI3 and WIPI4"].
- Binds PI3P and binds ATG-2 directly; with ATG-2 drives omegasome-to-autophagosome progression [PMID:21802374 "EPG-6 directly interacts with ATG-2. epg-6 and atg-2 regulate progression of omegasomes to autophagosomes"].
- In vitro also binds PI5P (strongly), PI4P and PI(3,5)P2 (weakly) [file:worm/epg-6/epg-6-uniprot.txt].
- Human counterpart: WIPI4 binds one tip of ATG2A [PMID:30185561 "WIPI4 binds to one of the tips, enabling the ATG2A-WIPI4 complex to tether a PI3P-containing vesicle to another PI3P-free vesicle"].
- epg-6 mutants are long-lived despite an autophagy block, suggesting an autophagy-independent role [PMID:30871075 "lifespan was significantly increased in epg-6 mutant animals"].

## Decisions
- PI3P binding and adaptor activity are core MFs; other phosphoinositide binding rows kept as non-core.
- GO:0034045 (obsolete) rows modified to GO:7770114 phagophore membrane (matching human ATG2A review).
- protein binding (IPI with ATG-2) modified to protein-macromolecule adaptor activity.
- NEW: GO:0062079 ATG2-ATG18 complex (direct binding, IPI).


## 2026-12-13 Single-organism IBA distance review (Batch K)

- Generated `epg-6-phylo.yaml` (`PANTHER 19.0`, `PTHR11227:SF29`) and added `propagation_review` and verbatim tree summaries across all nine GOA `IBA` rows (`GO:0000422`, `GO:0000425`, `GO:0030674`, `GO:0032266`, `GO:0034045`, `GO:0034497`, `GO:0044804`, `GO:0061723`, `GO:0080025`).
- Reclassified `GO:0044804` (`nucleophagy`, `R2` Tier 5 `IBA` at `PTN000132136` seeded exclusively by *S. cerevisiae* `ATG18`, `HSV2`, and `ATG21`) from `KEEP_AS_NON_CORE` to `MARK_AS_OVER_ANNOTATED` (`PROPAGATION_BAD`: `LINEAGE_OR_TAXON_MISMATCH`, `FUNCTIONAL_DIVERGENCE`), matching `DROME/Atg18a` and fungal non-*Saccharomyces* PROPPIN reviews where yeast NVJ/Atg39 nucleophagy is absent or unestablished.
- Migrated both `GO:0005737` (`cytoplasm`, `IDA` `PMID:21802374` and `IEA` `GO_REF:0000120`) rows from `ACCEPT` to `TOO_GENERAL` (`cytoplasm_policy`, entailed by `GO:0062079` `ATG2-ATG18 complex`) and added `record_section: ["CC:FUNCTION"]` provenance on the remaining UniProt quotes.
