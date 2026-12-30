# A4ZZ93 / DHSL20 notes

## 2026-12-07

- `just fetch-gene LEIDO A4ZZ93` seeded three GOA rows under
  `genes/LEIDO/A4ZZ93/`. The Swiss-Prot record has no `GN` gene-name line, so
  this review uses the UniProt accession as its repo symbol and describes the
  named protein as chromosome-20 DHSL20.
- `just deep-research-falcon LEIDO A4ZZ93 --fallback perplexity-lite` failed in
  this checkout: the local deep-research tool reported only `claude_code` as an
  available provider and then failed because `agentapi` was not installed. I
  recorded a fallback synthesis in `A4ZZ93-deep-research-manual.md`.
- `just fetch-gene-pmids LEIDO A4ZZ93` found no PMIDs in the seed review.
  PMID:19880510 was already cached from the B5APK2/DHS34 review and was not
  re-fetched. PMID:23525104, which reports the T. brucei DHSp prozyme
  mechanism, was already cached from the PTHR11703 family review and was not
  re-fetched.
- `just phylo LEIDO A4ZZ93 && just paint-losses LEIDO A4ZZ93` could not run
  because `.cache/panther_release/PANTHER19.0.sqlite` is absent in this child
  checkout. The A4ZZ93 GOA snapshot has PANTHER/ARBA/InterPro IEA rows but no
  GO-Central IBA rows, and the existing `interpro/panther/PTHR11703/` snapshots
  were sufficient for the PAINT root context.
- A4ZZ93 is experimentally inactive as a standalone DHS-like paralog, not merely
  a weak sequence match. PMID:19880510 reports that DHSL20 lacks a critical
  lysine and recombinant DHSL20 had no DHS activity in vitro, while
  DHS34/B5APK2 is the active L. donovani DHS enzyme. PMID:23525104 changes the
  interpretation of that inactivity: the inactive T. brucei DHSp ortholog forms
  an activating heterotetramer with the catalytic DHSc subunit, so DHSL20 is
  likely an L. donovani DHS prozyme rather than a branch that should lose
  peptidyl-hypusine biosynthetic process outright.
- Candidate PAINT request: PTHR11703 already has a family-level request to move
  the root deoxyhypusine synthase activity and spermidine-process IBDs below
  the eubacterial outgroup. The A4ZZ93/DHSL20 row shows that a later PAINT
  pass also needs a loss or member exception for the `enables` deoxyhypusine
  synthase activity transfer to inactive DHSL20-like prozyme paralogs if the
  moved IBD would still reach A4ZZ93.

## 2026-12-26 · DHSL20 and the first step of eIF5A hypusination

The earlier note missed the direct test of DHSL20 as an activator. Chawla et al. distinguished the two *L. donovani* constructs in the abstract (“However, DHS34 contains the critical lysine residue, and the recombinant DHS34 effectively catalyzed deoxyhypusine synthesis.”). Their Discussion reports the outcome of combining them: “DHS enzyme assays were performed in the presence of both DHSL20 and DHS34 at varying ratios; however, no significant increase in DHS34 enzyme activity was observed (data not shown).” The authors measured turnover without reporting whether the two proteins had assembled. [PMID:19880510, Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC2804193/)

There is closer ortholog evidence for pathway participation. “In this context, separate epigenetic expression of LmDHSc or LmDHSp in dys1Δ mutants did not produce viable cells.” The authors report the joint result in the abstract: “Nevertheless, we showed that ectopic expression of both LmDHS paralogs can rescue yeast cells lacking the endogenous DHS-encoding gene (dys1).” This places the *L. major* chromosome-20 gene in the pathway without identifying the native molecular activity of *L. donovani* DHSL20. The *L. donovani* hypusine module accordingly treats activation of DHS34 as an open question. [PMID:33044977, Figure 6B](https://pmc.ncbi.nlm.nih.gov/articles/PMC7581365/)

The physical stoichiometry comes from *T. brucei*. “Velocity sedimentation and analytical ultracentrifugation (Fig. 3C) revealed a single species of 175 kDa consistent with a 2:2 TbDHSc-TbDHSp heterotetramer.” The coexpressed *T. brucei* enzyme supports an orthology hypothesis. The mixed-protein result above is the direct test in *L. donovani*. [PMID:23525104, Figure 3 and Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3663545/)

The cytoplasm transfer traces through *L. major* Q4QD19 to the *T. brucei* DHSp ortholog. “We used the SmOxP9 line, which expresses T7 polymerase and Tet repressor74.” Supplementary Data 2, TableS3 identifies Tb927.1.870 in A5956. Its C-terminal call in N5956 is “cytoplasm[weak],endocytic” (P5956, faint flag, “n”). Its N-terminal call in Y5956 is “cytoplasm,flagellar cytoplasm[weak]” (AA5956, faint flag, “y”). These are localization observations in a different species. [PMID:36804636, Supplementary Data 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9981465/)

In PANTHER v20 the L. major graft leaf PTN000194055 and the T. brucei DHSp leaf PTN002270149 share ancestor PTN000917140. QuickGO returns all three affected IBAs on Q4QD19 and zero on A4ZZ93. The candidate export check should distinguish cellular location, pathway participation and independent synthase activity. The dated source records are in A4ZZ93-source-evidence.yaml.
