# PP_2597: literature search and evidence boundaries

## Family inference and the older census

The current Q88JQ2 record has IPR050109 (HTH-type TetR-like transcriptional-regulator family), IPR015893 (TetR-like C-terminal domain), IPR036271 (C-terminal superfamily) and IPR009057 (homeodomain-like fold). It lacks a TetR_N Pfam hit and a PROSITE DNA-binding feature, so the inference is less specific than for PP_4754. Nonetheless, the whole-family and C-terminal signatures supply support beyond the ProtNLM-generated name. PANTHER's broad family label containing RutR does not identify this protein as a pyrimidine regulator. Two generic computational proposals are made: GO:0003700 and GO:0006355. No target, sign or ligand is proposed.

The retained census metadata recorded only broad-fold signatures and even older membrane/transmembrane keywords. The freshly fetched record does not carry those keywords or a TM feature. This review uses its current domain classification; the immutable census source snapshot is not silently rewritten. No localization annotation is inferred from either set of keywords.

## Primary literature lead

[PMID:20050871, Identification and characterization of the PhhR regulon in Pseudomonas putida](https://doi.org/10.1111/j.1462-2920.2009.02124.x) discusses PP2597 in its Results. The read-only literature review found a 1.6-fold expression change below the paper's inclusion threshold and a speculative relationship to neighboring ABC-transport genes. The repository cache is abstract-only; the locus-specific passage was checked via publisher full text during the consultation. This is an expression/adjacency lead, not evidence that PP_2597 transports a substrate, senses phenylalanine or directly regulates the neighboring genes. It supplies no regulatory edge or pathway annotation here.

## Scope and source handling

This review separates an inferred generic DNA-binding transcriptional-regulator role from experimentally established targets, regulatory sign, effectors and pathways. Family membership does not identify a regulon. No regulatory-evidence sidecar is created because no target-specific experimental relationship was verified. This is not evidence that the protein lacks targets.

The UniProt record and GOA seed were fetched with `just fetch-gene PSEPK PP_2597 --uniprot-id Q88JQ2` on 2026-12-13 and preserved verbatim. Every seeded annotation was reviewed. Domain/family matches are computational evidence; protein names, electronic GO lines, ARBA-only statements and keywords are not used as support.

## Research availability and bounded search, 2026-12-13

The default Falcon wrapper initially could not resolve its pinned client offline. The retained client (0.2.7rc1) was then used without changing the shared environment. After restoring the tracked research template omitted by the sparse checkout, Falcon failed authentication. The perplexity-lite fallback reported exhausted quota. No provider research artifact was produced or manually substituted. Publication caching completed; FEBA retrieval failed because neither a local dataset nor the remote data source was reachable. Absence of a fitness artifact is not a negative fitness result.

Manual searches used the exact locus with and without its underscore, the UniProt accession, and Pseudomonas putida/KT2440/transcription/regulator combinations. UniProt domain architecture and the existing PRECISE321 source summaries were also checked. These bounded searches do not establish that relevant literature does not exist.

## Remaining questions

Direct target promoters, regulatory sign and physiological effector remain unresolved in the evidence inspected. A clean deletion/complementation series with transcriptomics, native-level occupancy measurements, promoter mutation and purified-protein binding can distinguish direct regulation from indirect expression effects. Ligand screening should follow a validated target assay. Do not assign antibiotic resistance, nutrient catabolism or a named pathway from a family label or genomic adjacency.

## InterPro inspection follow-up

The sequence-checked [domain report](PP_2597-source-analysis/domain-evidence.md) records actual match spans, including a partial IPR050109 family match. The broad family includes SlmA as a non-transcriptional DNA-associated protein; this exception is why the generic TF assignment remains explicitly computational. The supporting analysis does not count the database GO mapping as independent evidence.
