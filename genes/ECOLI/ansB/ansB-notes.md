# ansB evidence audit

PMID:1821783 directly recovers active recombinant AnsB by osmotic shock from the periplasm; PMID:2407723 confirms the 22-residue signal peptide and cAMP/FNR regulation. PMID:25309524 demonstrates refolding into active tetramers, independently supporting the assembly/binding claims also annotated from complexomics and mutant structures. Periplasm is bounded by the bacterial outer membrane, not a fungal cell wall. No native anticancer BP is inferred from clinical use.

All original annotation payloads retained; only review objects were curated. Falcon and perplexity-lite fallback were attempted concurrently with publication caching and failed (403/401 provider errors); no provider report was fabricated. FEBA fetch attempted: no reachable local or remote data source; no fitness artifact created.

All annotations were assessed as biological claims. Specific true functions were retained across evidence codes; broad terms were refined; unresolved compartment/affinity-screen claims were not converted into negative evidence. No NEW annotations were added solely to fill module coverage.


## PR #5568 follow-up, 2026-10-26

Repaired authored citation spacing and fused numeric prose while preserving original annotation payloads, every action, raw UniProt/GOA records and all existing supporting quotations. Source-cited passages in notes were protected from rewriting. Removed the generic localization experiment because cytosolic AnsA versus periplasmic AnsB is already supported. The existing physiological substrate-availability/flux question is retained.


## PANTHER 19.0 IBA phylogenetic audit (2026-12-15)
- Generated `ansB-phylo.yaml`: `ECOLI/ansB` (`PTN000917538`, `PTHR43828:SF13`, 348 aa) sits 5 speciation steps below family-root `PTN000194668` (`SPECIATION` at `LUCA`, 79 leaves in 26 species; derived fungal APSES/ankyrin regulators blocked by IRD at `PTN000917496` per `PTHR43828-review.yaml`) and 4 speciation steps below `PTN000194687` (`SPECIATION` at `Eubacteria`, 7 leaves) across 0 duplications.
- `GO:0004067` (`asparaginase activity`, `ACCEPT`, `NO_FAILURE_CORE` at `PTN000194668`): 6/6 seeds resolved across 2/2 branches, including `ansB` itself (`UniProtKB:P00805`, `SELF` from `PMID:1821783` `IDA`) and 5 yeast orthologs across horizontal-transfer nodes and 2 duplications (`SGD:S000002729` `ASP1` at 41% identity over 117 cols / 34% target coverage, plus `ASP3-1..4` at 42% identity over 115 cols).
- `GO:0006530` (`L-asparagine catabolic process`, `ACCEPT`, `NO_FAILURE_CORE` at `PTN000194668`): 5/5 yeast seeds resolved in duplication clade `PTN008121762` (8 steps below `PTN000194668`, `ansB` outside that clade), orthologs across horizontal-transfer nodes (41–42% identity).
- `GO:0030288` (`outer membrane-bounded periplasmic space`, `ACCEPT`, `NO_FAILURE_CORE` at `PTN000194687`): sole seed is `ansB` itself (`UniProtKB:P00805`, `SELF`), scoping Gram-negative periplasmic localization to the bacterial branch.
