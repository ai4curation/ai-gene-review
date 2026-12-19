# ISP1 / Q4QFF0 notes

## Literature triage

- Eschenlauer et al. identified the three *L. major* ecotin-like genes `ISP1`
  (`LmjF15.0300`), `ISP2` (`LmjF15.0510`) and `ISP3` (`LmjF15.0520`), and
  showed by western blotting that ISP1 protein was detectable in procyclic and
  metacyclic promastigotes but not in lesion amastigotes
  [PMID:19016791].
- Morrison et al. directly assayed recombinant ISP1 and found selective
  serine-peptidase inhibition: weak inhibition of human neutrophil elastase,
  no detected bovine trypsin inhibition under the tested conditions, and weak
  inhibition of *Phlebotomus papatasi* midgut serine-peptidase activity relative
  to ISP2 [PMID:22486816].
- The same 2012 study made an `isp1/isp2/isp3` triple mutant from the earlier
  `isp2/isp3` double mutant and used ISP1 versus ISP2/ISP3 add-backs to show
  that ISP1 is not the paralog chiefly responsible for the macrophage uptake and
  early survival phenotype. ISP1 add-back instead rescued promastigote
  aggregation and flagellar-pocket membrane defects, leaving an unresolved
  endogenous target in flagellar-pocket homeostasis [PMID:22486816].

## Annotation decisions

- The single ISP1 GOA row is the InterPro2GO IEA `GO:0004867`
  `serine-type endopeptidase inhibitor activity` from the ecotin signature
  `IPR005658`. Keep it: the term is broad enough for ISP1's measured
  recombinant inhibition of serine endopeptidases.
- Do not transfer the stronger ISP2 macrophage-survival biology to ISP1. The
  Morrison add-back experiment explicitly assigned that uptake/survival
  phenotype to ISP2 rather than ISP1.
- Do not add a biological-process term for cilium or flagellar organization.
  ISP1 is needed for normal flagellar-pocket dynamics, motility and stage
  balance, but the direct molecular target is unknown, so a new process row
  would be premature.
- Add direct cellular-component rows for `motile cilium`, `ciliary tip` and
  `cytosol`. Morrison et al. validated the anti-ISP1 antibody against the
  `isp1/isp2/isp3` null mutant, found ISP1 in the cytosol and in foci along the
  flagellum with frequent flagellar-tip accumulation, and reproduced the
  flagellar localization in *L. mexicana* where it was lost from the flagellum
  of `pfr1` and `pfr2` mutants. No `core_functions.locations` value is recorded
  because the compartment in which ISP1 inhibits its endogenous peptidase target
  has not been resolved.
- `just phylo LEIMA ISP1` could not run in the sparse worktree because the local
  PANTHER 19 SQLite database is absent. `just paint-losses LEIMA ISP1` did run
  and reported no IRD or IKR loss on the Q4QFF0 lineage.
- The cached `interpro/panther/PTHR35890/PTHR35890-paint.tsv` file places the
  family `GO:0004867` IBD on `PTN002185576`, a `taxon:1236`
  Gammaproteobacteria node, seeded by *E. coli* ecotin `P23827`; current PAINT
  therefore cannot propagate this MF row to the *L. major* ISP1 leaf.
