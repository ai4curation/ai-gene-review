# pptr-1 (O18178, W08G11.4) notes

Deep research: the falcon and perplexity-lite run failed (falcon timeout; perplexity unavailable). No deep-research file.
PMID:25535836 is abstract-only in the cache; the PMC full text (PMC4296509) was read through the PubMed MCP for context only.

## Key findings
- B56 PP2A subunit that regulates AKT-1 [source: PMID:19249087 "We show that PPTR-1 functions by regulating worm AKT-1 phosphorylation at Thr 350."].
- Predominantly cytosolic [source: PMID:19249087 "We find that PPTR-1 is predominantly cytosolic with little DAPI overlap"].
- P granule assembly via MEG dephosphorylation [source: PMID:25535836 "Phosphorylation of the MEGs promotes granule disassembly and dephosphorylation promotes granule assembly."].
- pptr-1 mutant P granules are unstable [source: PMID:21127218 "We have identified a mutant (pptr-1) in which P granules become unstable during mitosis and P granule proteins and RNAs are distributed equally to somatic and germline blastomeres."].
- Full PP2A (LET-92/PAA-1/PPTR-1) is needed for UV resistance in older adults [PMID:33315870].

## Curation decisions
- The 4 generic protein binding rows (AKT-1, MEG-1, MEG-3, MEG-4) are removed as uninformative; the interactions are captured elsewhere.
- Lifespan, heat, lipid storage, dauer and signal transduction rows are kept as non-core; nucleus (IBA) is kept as non-core.
- Core functions: GO:0072542 protein phosphatase activator activity in PP2A (GO:0000159), in GO:0046627 and GO:1903863.


## Batch I IBA distance, cytoplasm & WormBase source-defect curation (2026-12)

- Generated `pptr-1-phylo.yaml` (`PTHR10257`, 5 IBA rows across `PTN002567314`, `PTN002567334`, and `PTN000029087`).
- **`GO:0005634` (`nucleus`, `R2` Tier 4 on duplication node `PTN002567314`)**: changed `KEEP_AS_NON_CORE` -> `MARK_AS_OVER_ANNOTATED` (`PROPAGATION_BAD`: `COMPARTMENT_OR_COMPLEX_MISMATCH`, `FUNCTIONAL_DIVERGENCE`). Two of the three human seeds (`PPP2R5C`/`Q13362` and `PPP2R5D`/`Q14738`) are out-paralogs on the opposite duplication branch, human `PPP2R5B` (`Q15173`, the functional counterpart of `PPTR-1` on Akt Thr308) is not a nuclear seed, and although `PMID:19249087` images a multicopy `pptr-1::mCherry-FLAG` transgene with `"little DAPI overlap"` (rather than complete exclusion) and `PPP2R5A`/`Q15172` shares `71%` HEAT-repeat core identity, B56 nuclear targeting resides in divergent N/C-termini and all established worm `PPTR-1` substrates (`AKT-1` and cytoplasmic P-granule `MEG` proteins) are extranuclear.
- **`GO:0005737` (`cytoplasm`)**: changed both `EXP` (`PMID:19249087`) and `IEA` (`GO_REF:0000044`) from `ACCEPT` -> `TOO_GENERAL` per `projects/CYTOPLASM.md` (entailed by the already-present `ACCEPT`ed `IDA` `PMID:19249087` and `IBA` `GO:0005829` `cytosol` rows and `core_functions.locations`).
- **WormBase gene description (`pptr-1-deep-research-wormbase.md`)**: recorded `DISPUTED` with `WRONG_STATEMENT` (`IDENTIFIER_TRANSPOSITION`: `"overlaps with AKT-2  in pharynx, head neurons, nerve ring, spermathecae and vulva"` swaps `AKT-2` for `AKT-1` relative to `PMID:19249087` Figure 3) and `MISSING_STATEMENT` (omits embryonic P-granule assembly / MEG dephosphorylation from `PMID:21127218` and `PMID:25535836`).
