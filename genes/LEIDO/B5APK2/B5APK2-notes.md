# B5APK2 / DHS notes

## 2026-12-06 Review

- `just fetch-gene LEIDO DHS` did not resolve because the reviewed
  *L. donovani* DHS34 UniProt entry has no `GN` gene-name line; fetching by
  accession `B5APK2` seeded seven GOA rows under `genes/LEIDO/B5APK2/`.
- `just deep-research-falcon LEIDO B5APK2 --fallback perplexity-lite` failed
  because neither Falcon nor Perplexity was available through
  `deep-research-client`, so the literature synthesis lives in
  `B5APK2-deep-research-manual.md`.
- `just mod-description-deep-research LEIDO B5APK2` skipped as expected because
  LEIDO has no configured MOD description provider.
- The only seeded PMID was PMID:19880510, which was newly cached as
  `publications/PMID_19880510.md`; PMC XML was unavailable and the cache is
  abstract-only.
- Candidate IBA scope query, not an asserted PAINT placement defect: B5APK2 is
  in PANTHER `PTHR11703:SF1`, PTHR11703 has PAINT IBD rows for
  `GO:0034038` deoxyhypusine synthase activity, `GO:0008216` polyamine
  metabolic process, and `GO:0005737` cytoplasm, and this zero-IBA *L. donovani*
  GOA snapshot receives TreeGrafter/combined automated GO_REF rows but no
  GO-Central IBA rows.
- The first AI review round asked for the weak cytoplasm-row support to be
  replaced with the cached PTHR11703 PAINT IBD row, for the description to avoid
  adding the unobserved promastigote life-stage detail to the genetic
  essentiality result, and for the PAINT notes to mention the third
  `GO:0008216` IBD row.

## 2026-12-26 · DHS34 in the eIF5A hypusination module

DHS34 supplies the first reaction (`dhs34_transfer`). The authors identified the substrate by accession. “Deoxyhypusine synthase activity was assayed by measuring incorporation of radioactivity from [1,8-3H]spermidine into L. donovani eIF5A (accession number ABO34138.1) precursor protein (38, 39).” The A4GVE9 UniProt entry cross-references ABO34138.1 and assigns hypusine to Lys53. The following hydroxylation is a separate DOHH reaction. [PMID:19880510, Experimental Procedures](https://pmc.ncbi.nlm.nih.gov/articles/PMC2804193/)

The apparent dimer was measured on recombinant protein. “Upon induction of E. coli transformed with the DHS34 expression vector, a protein that matched the estimated ∼73 kDa of DHS34 with a His tag was induced (Fig. 5B).” Gel exclusion gave “a molecular mass of 137 ± 7.6 kDa (supplemental Fig. 1)”. This supports the self-association row and leaves the endogenous composition in L. donovani open. [PMID:19880510, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC2804193/)

The comparison with T. brucei concerns a different species. “We demonstrate that the functional species of DHS in T. brucei is a heterotetrameric complex between TbDHSc and TbDHSp and that complex formation is required not only for full activity but also for stability of the proteins in the parasite.” [PMID:23525104, Discussion](https://pubmed.ncbi.nlm.nih.gov/23525104/)

Both tag orientations support the broad cytoplasmic location of T. brucei DHSc. “We used the SmOxP9 line, which expresses T7 polymerase and Tet repressor74.” “We generated cell lines and microscopy data in the procyclic life cycle stage by endogenous N- or C-terminal tagging, using the workflow outlined in the project announcement12.” Supplementary Data 2, TableS3, A4252 (`Gene ID`) is `Tb927.10.2750`. N4252 (`C localisation`) is `cytoplasm`. Y4252 (`N localisation`) is `cytoplasm,flagellar cytoplasm[weak]`. These are ortholog measurements. [PMID:36804636, Methods and Supplementary Data 2](https://pubmed.ncbi.nlm.nih.gov/36804636/)

The QuickGO record has seven annotations for B5APK2 and no IBA. PANTHER v20 places the L. major graft leaf PTN000194054 (Q4Q3H5) beside T. brucei Q38BX0. B5APK2 has no named leaf. The L. major leaf receives IBAs for synthase activity, **spermidine** metabolic process (the current name of GO:0008216), and cytoplasm. In the family review, the proposed move of the MF and BP gains below the bacterial split retains both kinetoplastid leaves. Inclusion of the catalytic L. donovani protein remains a candidate for PAINT export. See the dated comparator records and tree paths in B5APK2-source-evidence.yaml.
