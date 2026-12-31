# cyk-4 review notes

- 2026-10-28: Created review of Q9XUS9 (fetch-gene resolved correctly; 31 GOA rows).
- Literature done manually (see cyk-4-deep-research-manual.md); no deep-research provider run.
- Key decisions:
  - Bare protein binding with ZEN-4 (two rows) -> MODIFY to kinesin binding (GO:0019894)
    [source: PMID:11782313 "The N terminus of CYK-4 binds the central region of ZEN-4, including the neck linker."].
  - Protein binding with ECT-2 -> REMOVE; GEF activator activity (GO:0160124) not justified because
    in vitro stimulation was not detected [PMID:26252513].
  - Diacylglycerol binding IEA -> MARK_AS_OVER_ANNOTATED; the RacGAP1 C1 domain is atypical and binds
    phosphoinositides in human [PMID:23235882].
  - mitotic sister chromatid segregation (LEM-3 paper) -> MARK_AS_OVER_ANNOTATED; indirect via
    LEM-3 midbody recruitment [PMID:29463814].
  - spindle -> MODIFY spindle midzone; spindle midzone assembly -> MODIFY mitotic version;
    signal transduction -> MODIFY Rho protein signal transduction.
- No NEW annotations. Considered microtubule bundle formation (GO:0001578) but centralspindlin
  bundling is already captured by mitotic spindle midzone assembly; not added.
- PMID:17848508 and PMID:11782313 are abstract-only; deferred to curators.

## December 16, 2026. GAP substrates and the cleavage furrow

The experimental output is furrow ingression in the first embryonic division. The October
proposal to refine the InterPro row to Rho protein signal transduction is superseded.
Canman et al. rescued division in GAP-domain mutants by depleting Rac or its effectors.
Zhang and Glotzer found very little ingression in catalytic-arginine mutants lacking the
parallel NOP-1 input. Their experiments support a role for RHO-1 binding and hydrolysis
in ECT-2-dependent furrowing. Zhuravlev et al. found that reducing GAP function in a
temperature-sensitive mutant preserved ring F-actin and myosin-II levels and favored a
Rac inhibition model. The signed process term records the effect on ring contraction
shared by these experiments. The biochemical CDC-42 result does not establish a separate
role for CDC-42 hydrolysis in the ring.
[Canman et al.](https://pubmed.ncbi.nlm.nih.gov/19056985/),
[Zhang and Glotzer](https://pubmed.ncbi.nlm.nih.gov/26252513/), and
[Zhuravlev et al.](https://pubmed.ncbi.nlm.nih.gov/28298491/).
