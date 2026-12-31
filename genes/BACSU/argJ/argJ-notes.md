# BACSU argJ annotation audit

## Scope and source provenance

All 6 normally seeded original annotation rows were reviewed. Original term, reference, evidence, relationship and supporting-entity payloads are retained. No NEW rows were added.

B. subtilis bifunctionality is supported by the curated HAMAP MF_01106 classification and the explicit synthesis of complementation evidence in PMID:17347518. PMID:8025667 abstract infers the cyclical pathway from the argC-F operon and ArgJ homology, not purified two-donor kinetics. Do not describe the Geobacillus stearothermophilus assays in PMID:10931207 as direct B. subtilis experiments, and do not generalize bifunctionality to all ArgJ proteins.

## Evidence and access

- PMID:8025667: Sequence and analysis of the citrulline biosynthetic operon argC-F from Bacillus subtilis. Access: cached abstract or bibliographic record only; detailed claims limited accordingly.
- PMID:17347518: Surprising arginine biosynthesis: a reappraisal of the enzymology and evolution of the pathway in microorganisms. Access: cached full text.

Curated UniProt CC reaction, pathway, localization, cofactor and HAMAP/domain evidence was read independently; no GOA, DE label, keyword or ARBA-only prediction is used as biological support.

## Research tooling

Normal Falcon research with perplexity-lite fallback was attempted alongside publication caching. Falcon authentication failed (403); fallback failed with quota error (401). No synthetic provider report was written. FEBA lookup was attempted; no reachable data source/usable organism dataset was returned, so no fitness result is claimed. Exact tool output is in `.cache/module-audit-logs/arginine-BACSU-argJ-{deep,fitness,pmids}.log`.


## PANTHER 19.0 IBA phylogenetic audit (2026-12-15)

- **Tree placement (`argJ-phylo.yaml`)**: *B. subtilis* `argJ` (`UniProtKB:P36843`, the `reference_protein` of `PTHR23100-review.yaml`) is leaf `PTN000559476` in `PTHR23100:SF0`, 5 speciation steps (`0` duplications, path length `1.439`) below the `LUCA` family root `PTN000559455` (`92` leaves in `80` species).
- **`GO:0004042` (`L-glutamate N-acetyltransferase activity, acting on acetyl-CoA as donor`, `ACCEPT`, `NO_FAILURE_CORE`)**: Single-seed propagation at `PTN000559455` from 1:1 fungal ortholog *S. cerevisiae* `ARG7` (`SGD:S000004666`, `39%` identity over `404` aligned columns, `100%` target coverage). Although `PTHR23100-review.yaml` assesses `PTN000559455` `GO:0004042` as `NEEDS_PRUNING` for monofunctional archaeal/actinobacterial clades (*M. jannaschii*), *B. subtilis* lacks `ArgA` and uses bifunctional ArgJ to initiate N-acetylglutamate synthesis ([source: PMID:17347518 "B. subtilis has a bifunctional ArgJ (like G. stearothermophilus ) but no Arg(A) homologue"]).
- **`GO:0006592` (`L-ornithine biosynthetic process`, `ACCEPT`, `NO_FAILURE_CORE`)**: `PTN000559455` (`SOUND` / `FAMILY_WIDE` in `PTHR23100-review.yaml`) is supported by 1:1 fungal `PTHR23100:SF0` orthologs `UniProtKB:Q5AVF8` (`40%` identity over `405` aligned columns, `100%` coverage) and `SGD:S000004666` (`39%` identity over `404` columns).
