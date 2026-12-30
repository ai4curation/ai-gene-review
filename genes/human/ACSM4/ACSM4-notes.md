# ACSM4 (human, P0C7M7) curation notes

## Session 2026-11-02

### Sources and deep research
- Perplexity deep research was not run: the provider is not available in this environment (available: openscientist, claude_code). No `-deep-research-<provider>.md` file was created.
- No study has assayed human ACSM4 enzymatically. UniProt function, EC and catalytic activities are "By similarity" to rat Acsm4 (Q7TN78), which was characterised in PMID:12709059 [source: PMID:12709059 "Recombinant O-MACS protein tagged with c-Myc and His6 demonstrated an acyl-CoA synthetase activity for fatty acid activation"].
- Family context:
  - [source: PMID:17762044 "Acyl-coenzyme A synthetases (ACSs) catalyze the fundamental, initial reaction in fatty acid metabolism."]
  - [source: PMID:27351777 "Kinetic data on the substrate specificity of the human ACSM ligases are non-existent"]
- Mitochondrion HTP comes from MitoCoP [source: PMID:34800366 "defined a mitochondrial high-confidence proteome of >1,100 proteins (MitoCoP)"].

### Decisions
These are kept consistent with the rat and mouse Acsm4 reviews.
- GO:0004321 IBA: REMOVE. This is the synthase/synthetase confusion, with a GO_CENTRAL source defect on PTN001944787.
- GO:0006633 IBA: MARK_AS_OVER_ANNOTATED. The seeds are mouse Acsm1/Acsm3, whose products are [source: PMID:11470804 "utilized mainly for oxidation"].
- GO:0006637 IBA: MODIFY to GO:0046949.
- GO:0015645 IBA and ISS: MODIFY to GO:0031956.
- Other rows: ACCEPT.

## 2026-11-14: correction on the high-throughput mitochondrion row

The cited proteome paper does not name this gene; its per-protein results are
in supplementary data not held here. The GOA row is therefore the only record
that the gene was called mitochondrial in that study, and it cannot be cited as
its own support. The review now accepts the mitochondrion location on the
predicted transit peptide and on the rat ortholog's experimental localization
[source: PMID:12709059 "protein localization to mitochondria like other MACS family proteins"],
and no longer quotes the proteome paper as evidence for this gene.
