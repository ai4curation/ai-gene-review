# cysC curation notes

## 2026-10-26 — complete E. coli annotation review

Reviewed all 9 original GOA-seeded rows; payload comparison against the pre-edit snapshot passed. No NEW annotations were added. Actions: {'ACCEPT': 9}.

PMID:1332767 and PMID:2549047 explicitly characterize E. coli CysC APS kinase, ATP-dependent PAPS production and identical-subunit oligomers. The historical phosphorylated-enzyme model is not required to accept the kinase activity; no general protein-kinase activity is inferred. The phosphorylation process is as specific as supported without inventing a new BP term.

CysC acts in the E. coli PAPS-dependent sulfate-assimilation route. This does not imply that APS kinase in every species necessarily supplies assimilatory PAPS reductase, because plants use PAPS in sulfation while reducing APS directly. Homooligomerization is specifically supported by the purified enzyme and is retained. Both original publication caches are abstract-only; the retained conclusions are stated explicitly.

## Research provenance and access limitations

Normal Falcon deep research was attempted for this exact accession, then the configured Perplexity-lite fallback. Falcon authentication failed; the fallback returned HTTP401 insufficient quota. No provider-named research artifact was fabricated. Logs: `.cache/module-audit-logs/sulfate-ECOLI-cysC-research.log`.

Normal `just fetch-fitness ECOLI cysC` was also attempted. No local FEBA database/BarSeqR data or reachable remote data source was available; no fitness artifact was written. This is missing evidence, not a negative phenotype. Log: `.cache/module-audit-logs/sulfate-ECOLI-cysC-fitness.log`.

Sources were obtained using normal publication fetches. Abstract-only results are used only when explicit; original reference IDs and titles are preserved. GOA rows are assertions under review and are never cited as evidence. Independent annotation-reviewer consultation agreed with retaining real complex-level activities while separating subunit contributions and correcting CysI nucleotide-binding conflation. Targeted schema/evidence validation, automatic UniProt record-section backfill, HTML rendering and helper-generated provenance are run after editing.

## Validation outcome

Automatic record-section backfill completed. `just validate ECOLI cysC` passed with no warnings or errors. The complete pre-edit annotation payload comparison passed for every row. The rendered review and helper-generated history accompany this curation.


## 2026-12-13 — High-Phylogenetic-Distance IBA Audit (Batch N)

- Generated `cysC-phylo.yaml` (`PTHR11055`, 357 leaves across 22 subfamilies).
- In PANTHER 19.0, *E. coli* `cysC` (`P0A6J1`, `PTN000868649`, `PTHR11055:SF63`) nests inside the `Tracheophyta` plastid APK clade via horizontal-transfer node `PTN008959897` (57.1% identity to *Arabidopsis* `APK4` `AT5G67520`), placing it 16 steps below Eubacteria root `PTN000114732` (path length 3.356) and 12 steps below Eukaryota node `PTN000114642` (path length 2.045); this bacterial nesting inside `Tracheophyta` is almost certainly a PANTHER gene-tree reconciliation artifact on the short (~170-aa) conserved APS kinase domain rather than a genuine vascular-plant-to-gammaproteobacterial transfer.
- Added `propagation_review` (`NO_FAILURE_CORE`) on both `IBA` rows:
  - `GO:0000103` (`sulfate assimilation` at `PTN000114642`): 6 opisthokont seeds on sister branch `PTN000114643` (51.2–56.1% identity over 170–171 columns); fungal `MET14`/`met14`/`sD` seeds share PAPS-reductase reductive sulfate assimilation with *E. coli* CysC (`PMID:1332767`).
  - `GO:0004020` (`adenylylsulfate kinase activity` at `PTN000114732`): `P0A6J1` is a self-seed (`SUPPORTS_TRANSFER` — expected self-seed grounding from its `IDA` in `PMID:1332767`, not circular evidence), while 9 independent plant, fungal, animal, and mycobacterial APS kinase seeds also sustain the root IBD for monofunctional CysC (distinct from the `SF46`/`SF37`/`SF77`/`SF39` plant ATP sulfurylase clades flagged in `PTHR11055-review.yaml`).
