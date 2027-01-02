# PIN2 (EIR1/AGR1/WAV6; At5g57090; UniProt Q9LU77) notes

Deep research: `just deep-research-falcon ARATH PIN2` failed (Edison API 429 rate limit, 2026-10-05); review based on cached publications and UniProt/GOA.

## Identity
- Auxin efflux carrier component 2, long PIN, 10 TM helices with central hydrophilic loop [source: PMID:9843496 "encodes a 69 kDa protein with 10 putative transmembrane domains interrupted by a central hydrophilic loop"].

## Molecular function
- Exports IAA: yeast expressing AGR1 shows increased IAA efflux [source: PMID:9844024 "AGR1 promotes an increased efflux of radiolabeled IAA from the cells"].
- PINs catalyse rate-limiting auxin efflux in heterologous systems [source: PMID:16601150 "PINs mediate auxin efflux from mammalian and yeast cells without needing additional plant-specific factors"].

## Localization / polarity
- Polar PM in root cortex and epidermis [source: PMID:9843496 "The AtPIN2 protein was localized in membranes of root cortical and epidermal cells in the meristematic and elongation zones revealing a polar localization."].
- Apical (shootward) in epidermis [source: PMID:33705718 "we thus replaced the apical PIN2 with a predominantly basally localized PIN1-GFP2"]; basal in young cortex (BFA-induced basal-to-apical transcytosis in cortex) [source: PMID:33705718 "following the rapid BFA-induced basal-to-apical transcytosis of PIN2 in these cells"].
- GOA has basal PM (cortex) only; added NEW apical plasma membrane (IDA PMID:33705718).
- Vacuolar degradation via retromer [source: PMID:19004783 "In vivo visualization of PIN2 vacuolar targeting revealed its differential degradation in response to environmental signals, such as gravity."].

## Process
- Root gravitropism: pin2 null agravitropic [source: PMID:9843496 "Roots of the Atpin2::En701 null-mutant were agravitropic and showed altered auxin sensitivity"]; eir1 ethylene-insensitive roots [source: PMID:9679062 "are agravitropic and have a reduced sensitivity to ethylene"].

## Regulators (interactions; GO:0005515 rows removed as uninformative)
- PID/WAG pull-down with PIN2 loop, MAB4/MEL1 interaction [PMID:33705718]; PP6 (FyPP1/3) [PMID:22715043]; SAV4 [PMID:35274300].

## Decisions
- IBA ER: MARK_AS_OVER_ANNOTATED (short-PIN property). ISM chloroplast: REMOVE.
- Expression responses (glucose, hypoxia), ethylene/auxin response: KEEP_AS_NON_CORE.


## Polar auxin transport source audit — 2026-10-26

This dated audit supersedes conflicting earlier shorthand. All 34 original annotation payloads, including qualifiers and inherited NEW rows, were retained exactly. Every row was reconsidered against the target biology and cited sources. Actual Falcon and fallback provider attempts failed; the orchestration logs are preserved in `.cache/module-audit-logs/auxin-polar-fetch/provider-publication-results.json`. Existing provider reports, where present, served only as discovery aids. Manual primary-source inspection and normally fetched caches support the decisions below. No provider report was fabricated.

Native transport includes apical epidermal/lateral-root-cap and basal young-cortical membrane pools; both are core locations rather than calling the less familiar cortical orientation peripheral. Tissue direction must not be confused with the molecular export direction. The inherited NEW apical-location payload is preserved. The PIN1 structure supports a stated homodimerization inference for PIN2, not a direct PIN2 oligomeric measurement.

Full PMID:28698356 was recovered at publications/url_https___pmc.ncbi.nlm.nih.gov_articles_PMC5580755__report_xml.md. The source does more than measure PIN abundance: “neither hypoxia nor hypoxia in the presence of α-NAA further increased the angle at which pin2-1 roots grew”. This supports the contextual hypoxic growth response, not oxygen-sensing activity.

The actual PTHR31752 PAINT table contains ER and PM assertions at PTN001589272, including PIN5/6/8 as ER experimental seeds. PIN2 ER remains UNDECIDED rather than rejected from long-PIN/PM predominance alone; no target-resolved negative or demonstrated loss of every ER pool was found. The chloroplast prediction also remains UNDECIDED: root expression and plasma-membrane targeting do not exclude plastids or a minor additional pool. No new root-organelle narrowing is applied.

Final actions: 16 ACCEPT, 5 KEEP_AS_NON_CORE, 4 MODIFY, 1 NEW, 6 REMOVE, 2 UNDECIDED. This panel contains no negated source rows; there are no manufactured NOT assertions. Exact-row payload proof and focused validation are recorded in `.cache/module-audit-logs/auxin-polar-six-*`. Reciprocal scientific consultation with the parallel annotation reviewer confirmed source-specific localization, integral binding and substrate-assay distinctions.


## PR5579 follow-up: prediction scope and BR regulation (2026-10-26)

The AtSubP GO_REF:0000122 ISM location prediction is now MARK_AS_OVER_ANNOTATED. It was assessed as a computational compartment assignment against positive target localization and carrier architecture, rather than deferred under the rule for inaccessible experimental papers. PMID:9843496 supports native polar root-cell membrane localization; curated UniProt localization is experimentally tied to PMID:20439545/33705718. The predicted first helix at residues 8–28 is consistent with an N-terminal membrane anchor, not positive evidence for chloroplast import. Neither a missing TRANSIT feature nor this helix proves that all plastid-envelope targeting is impossible; no blanket transit-peptide requirement is asserted. This revises the earlier unresolved judgment without inventing an exclusion assay or asserting loss of a phylogenetically inherited location. All original row payloads, flags, evidence codes and raw source files are preserved; no new annotation is proposed.
