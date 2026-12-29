# ECOLI argH annotation audit

## Scope and source provenance

All 8 normally seeded original annotation rows were reviewed. Original term, reference, evidence, relationship and supporting-entity payloads are retained. No NEW rows were added.

The cell-free argH expression study uses radiolabeled argininosuccinate cleavage as the assay. Arginase and urease are downstream coupling enzymes in that assay, not additional activities of ArgH. Do not import the ArgH(A) acetyltransferase fusion architecture of other bacterial lineages into E. coli ArgH.

## Evidence and access

- PMID:6762207: The determination by radiochemical assay of argininosuccinase produced in an Escherichia coli system in vitro. Access: cached abstract or bibliographic record only; detailed claims limited accordingly.

Curated UniProt CC reaction, pathway, localization, cofactor and HAMAP/domain evidence was read independently; no GOA, DE label, keyword or ARBA-only prediction is used as biological support.

## Research tooling

Normal Falcon research with perplexity-lite fallback was attempted alongside publication caching. Falcon authentication failed (403); fallback failed with quota error (401). No synthetic provider report was written. FEBA lookup was attempted; no reachable data source/usable organism dataset was returned, so no fitness result is claimed. Exact tool output is in `.cache/module-audit-logs/arginine-ECOLI-argH-{deep,fitness,pmids}.log`.


## PANTHER 19.0 IBA phylogenetic audit (2026-12-14)
- Generated `argH-phylo.yaml`: `ECOLI/argH` (`PTN000893695`, `PTHR43814:SF1`, 457 aa) sits 5 speciation steps below family-root `PTN000154674` (`SPECIATION` at `LUCA`, 147 leaves in 123 species across 4 subfamilies) across 0 duplications, path length 1.086.
- `GO:0004056` (`argininosuccinate lyase activity`, `ACCEPT`, `NO_FAILURE_CORE`): 7/7 seeds resolved across 2/2 branches, including `argH` itself (`UniProtKB:P11447`, `SELF` from `PMID:6762207` `IDA`), 1:1 Eubacteria ortholog `UniProtKB:P73257` (`SYNY3`, 46% identity over 454 aligned cols / 99% target coverage), and 5 eukaryotic orthologs across horizontal-transfer nodes (`SGD:S000001060` 45%, `UniProtKB:P04424` 46%, `PomBase:SPBC1773.14` 42%, `CGD:CAL0000190527` 42%, `RGD:619974` 45%). Matches `SOUND` / `FAMILY_WIDE` assessment in `PTHR43814-review.yaml`.
- `GO:0005829` (`cytosol`, `ACCEPT`, `NO_FAILURE_CORE`): single resolved seed `SGD:S000001060` (`YEAST ARG4`, `PTN000154722`, 12 steps below `PTN000154674`), ortholog across a horizontal-transfer node (45% identity over 453 aligned cols, 99% target coverage); `PTN000154674` is `SOUND` in `PTHR43814-review.yaml`.
- `GO:0006526` (`L-arginine biosynthetic process`, `ACCEPT`, `NO_FAILURE_CORE`): 8/8 seeds resolved, all in Opisthokont branch `PTN000154677` (4 steps below `PTN000154674`, `argH` outside that clade), orthologs across horizontal-transfer nodes (`PomBase:SPBC1539.03c` 42% identity, `SGD:S000001060` 45%, `UniProtKB:P04424` 46% over 451–453 aligned cols / 99% target coverage); `PTN000154674` is `SOUND` / `FAMILY_WIDE` in `PTHR43814-review.yaml`.
