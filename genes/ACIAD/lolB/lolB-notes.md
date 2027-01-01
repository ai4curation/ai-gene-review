# ADP1 LolB review notes

Q6F8J1/ACIAD2902 has the LolB-specific NCBIfam TIGR00548 and InterPro IPR004565 signatures, plus a predicted signal peptide and lipidated mature cysteine. [source: file:ACIAD/lolB/lolB-uniprot.txt "NCBIfam; TIGR00548; lolB; 1."] These features support LolB orthology and the outer-membrane delivery role independently of ARBA-only free text; this unreviewed target record does not supply an experimental localization.

The positive mechanistic comparator is E. coli LolB, not an ADP1 LolB assay. [source: PMID:9384574 "When the Lpp-LolA complex was incubated with a water-soluble LolB derivative, Lpp was transferred from LolA to LolB."] Its protected cache is abstract-only; the positive transfer, antibody-inhibition and membrane-incorporation findings are explicit. No experimental negative or target essentiality is inferred. PMID:42736309 directly studies ADP1 LolDF/LolA, not terminal LolB insertion; it is deliberately not cited as direct support for this gene.

The two original rows are preserved. Outer membrane is retained as a family/sequence-based inference. Generic protein transport is refined to lipoprotein transport, without a new BP row. The same insertion NTR used for characterized LolB orthologs supplies an honest core descriptor; it does not assert the distinct soluble-carrier or inner-membrane-release MF.

## Assay limits, research and lineage checks

The primary's charge substitutions were made in BamE; their binding/extraction results do not establish universal rules for all +3-charged lipoproteins. Lnt-silencing viability and structural accommodation suggest acyl-state tolerance but are not a chemically defined assay proving efficient transport of every diacylated substrate. The observed single LolA, unknown endogenous cargo and detergent single-cycle handover are retained as separate facts.

A genuine Falcon research attempt on 2026-11-07 returned HTTP 403 authentication failure (exit 1). The exact log is preserved under the aciad-consultation audit directory; no provider-named report was fabricated. Existing raw sources and publication caches were not rewritten.

PAINT loss inspection could not resolve the target lineage: no PANTHER family is recorded for LolB, while the other target accessions are absent from the available family trees. The tool's concluding no-loss sentence is not evidence of an absence. The seeded rows are IEA; no unsupported IBA-node judgment is made.


## PR6188 follow-up (2026-11-07)

Unify insertion proposal definition and parent; distinguish membrane insertase client chemistry without imposing a separate donor on bifunctional carriers. Refine outer-membrane annotation and core location to periplasmic side using target architecture and conserved cargo acceptance. Original annotation payloads, qualifiers and proposal lifecycle are unchanged. See analysis/module_audits/bacterial_lol_lipoprotein_trafficking/review-followup/decisions.md for source and ontology adjudication.
