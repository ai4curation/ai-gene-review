# hmgA (SSO0531, O08424) - Saccharolobus (Sulfolobus) solfataricus HMG-CoA reductase

## Identity check

- Stub `id: O08424` (HMDH_SACS2), gene `hmgA`, ordered locus SSO0531 (ORF C22_020),
  NCBITaxon:273057. 409 aa, PE 1, Swiss-Prot. Class I signatures: InterPro IPR004554
  (eukaryotic/archaeal type), CDD cd00643 HMG-CoA_reductase_classI, NCBIfam TIGR00533
  (HMG_CoA_R_NADP). PANTHER PTHR10572:SF24, leaf PTN000060416 in the PANTHER 19 tree.
- `just phylo SACS2 hmgA` wrote `hmgA-phylo.yaml` for the three IBA rows (all from the one PAINT
  node PTN000060346). `just paint-losses SACS2 hmgA` reports no IRD or IKR on the lineage (the
  PANTHER API now serves release 20 while this repo is pinned to 19.0, so the tool did not use the
  tree; the PAINT slice `interpro/panther/PTHR10572/PTHR10572-paint.tsv` contains no loss rows at
  all for this family, so there is nothing on any lineage).
- No deep-research provider file (no provider keys in this campaign); this file records the manual
  literature search.

## Literature search (2026-12-19)

Europe PMC queries and outcome:
- `("HMG-CoA reductase" OR "hydroxymethylglutaryl-CoA reductase" OR "hydroxymethylglutaryl
  coenzyme A reductase") AND (Sulfolobus OR Saccharolobus)` -> 110 hits, mostly metabolic
  engineering in yeast. Papers on this protein: PMID:9171410 (cloning, purification, kinetics),
  PMID:10600463 (argU co-expression, all four reactions, mevinolin Ki), PMID:10694393 (engineering
  a phosphorylation site).
- `AUTH:"Rodwell VW" AND (archae* OR Haloferax OR Sulfolobus)` -> the same three plus the class
  I/II background (PMID:10068515, PMID:15028676, PMID:15535874) and the A. fulgidus class II enzyme
  (PMID:10892815).
- Two retrieved papers were set aside: PMID:22081574 uses "the hmg gene" as a simvastatin marker in
  Sulfolobus islandicus but its abstract does not say which species' gene, and PMID:29139594
  studies "HMG-CoA reductase" in organic cosolvents without naming the organism in the abstract.
  Neither is cited in the review.
- No crystal structure of this enzyme has been published, although PMID:10600463 states that the
  yield improvement was made with crystallisation in view.

## What the papers show

- The gene encodes a biosynthetic, NADPH-specific class I enzyme
  [source: PMID:9171410 "The S. solfataricus hmgA gene encodes a true biosynthetic HMG-CoA reductase."],
  with the cofactor and substrate stereochemistry settled directly
  [source: PMID:9171410 "The substrate was (S)- not (R)-HMG-CoA; the reductant was NADPH not NADH."] and
  Michaelis constants in the normal range
  [source: PMID:9171410 "The Km values for HMG-CoA (17 microM) and NADPH (23 microM) were similar in magnitude to those of other biosynthetic HMG-CoA reductases."]. The purified enzyme is
  thermostable and thermoacidophilic [source: PMID:9171410 "Unlike other HMG-CoA reductases, the enzyme was stable at 90 degrees C and was optimally active at pH 5.5 and 85 degrees C."].
- It is 47% identical to the H. volcanii enzyme [source: PMID:9171410 "S. solfataricus HMG-CoA reductase exhibited a high degree of sequence identity (47%) to the HMG-CoA reductase of the halophilic archaeon Haloferax volcanii"], and the two archaeal genes are distant homologs of the eukaryotic
  ones while P. mevalonii's catabolic enzyme is far diverged.
- Raising the tRNA(AGA,AGG) pool lifted the yield more than tenfold and allowed all four reactions
  and the statin Ki to be measured [source: PMID:10600463 "facilitated determination of kinetic parameters and of pH optima for all four catalyzed reactions"]; the paper calls it a class I enzyme
  [source: PMID:10600463 "The thermostable class I HMG-CoA reductase of Sulfolobus solfataricus offers potential for industrial applications"].
- The wild-type enzyme is not regulated by phosphorylation, unlike animal class I HMGRs
  [source: PMID:10694393 "The HMG-CoA reductase of the thermophilic archaeon Sulfolobus solfataricus, whose stability recommends it for physical studies, lacks both a phosphoacceptor serine and a protein kinase recognition motif."]; engineering Ser406 plus a kinase motif made it phosphorylation-
  regulated, which also identifies Ala406 as the cognate of hamster Ser871, six residues from the
  catalytic His400.

## Class, cofactor, direction

- Class I, NADPH, biosynthetic, all three measured on this protein (PMID:9171410). GO:0004420
  (the NADPH reaction, EC 1.1.1.34) is the right term; GO:0140643 (NADH, EC 1.1.1.88) is a
  different claim and does not apply. Compare the archaeal class II case: A. fulgidus AF1736 is
  a class II enzyme with dual NAD(H)/NADP(H) specificity (PMID:10892815), so "archaeal" does not
  imply class I and the shared IPR009029 signature cannot settle the cofactor.
- Pathway: S. solfataricus has the complete classical mevalonate pathway, including the
  ERG8-type phosphomevalonate kinase SSO2988 and the diphosphomevalonate decarboxylase SSO2989
  (both reviewed in this repository), so the mevalonate this enzyme makes is converted to
  isopentenyl diphosphate by the classical route. GO:0019287 therefore applies directly.
- Genomic context: hmgA sits in an upper-pathway gene cluster with the DUF35/ChsH2-fold protein
  SSO0532, the acetoacetyl-CoA thiolase acaB-1 (SSO0534) and the HMG-CoA synthase SSO0535 - the
  three components of the archaeal thiolase-DUF35-HMG-CoA synthase complex (PMID:29531083) plus
  this reductase. See `genes/HALVD/hmgB/hmgB-bioinformatics/RESULTS.md` for the query.
- Localization: catalytic domain only, no membrane anchor, as for archaeal HMGRs generally
  [source: PMID:15535874 "the HMGRs of archaea and of certain eubacteria lack a membrane-anchor domain"].
  GOA has no CC row for this protein and none is proposed.

## IBA rows (PTHR10572, node PTN000060346)

All three IBAs come from PTN000060346, a speciation node at Archaea-Eukaryota with 238 leaves. The
extract records that the gene is 3 steps below the node across 0 duplications, that all the seeds
sit in the other branch (their common ancestor PTN000060347 is the Eukaryota node), and that the
gene is therefore outside the seed clade while still descending from the node the terms were placed
on. Read term by term:

- GO:0004420: sound, and confirmed on the target itself. The node's claim is that the common
  ancestor of the archaeal and eukaryotic members was an NADPH-dependent HMG-CoA reductase, and
  the purified S. solfataricus enzyme is exactly that (PMID:9171410).
- GO:0008299: sound at the pathway level, but one step more general than this gene's role; see the
  review's MODIFY to GO:0019287.
- GO:0016126 sterol biosynthetic process: wrong for this member. The seeds of that IBD are five
  eukaryotes (two Arabidopsis HMGRs, mouse Hmgcr, yeast HMG1, human HMGCR); crenarchaea make no
  sterols, and a UniProt query of the S. solfataricus proteome for squalene monooxygenase
  (EC 1.14.14.17) and lanosterol/cycloartenol synthase (EC 5.4.99.7/5.4.99.41) returns nothing,
  while the same query returns ERG1 and ERG7 for S. cerevisiae and SQLE and LSS for human. The
  term should be pruned off the archaeal branch (PTN000060415) rather than descending from
  PTN000060346.

## Decisions

- GO:0004420 IBA + IEA: ACCEPT, core.
- GO:0008299 IBA + IEA: MODIFY -> GO:0019287 (both rows, consistently).
- GO:0016126 IBA: REMOVE, with the phylo summary quoted and a GO_CENTRAL source defect.
- GO:0015936 IEA: MARK_AS_OVER_ANNOTATED (CoA is a released product).
- GO:0016616 IEA: TOO_GENERAL (class I/II shared signature cannot select the cofactor).

## Gaps

- No structure, despite two papers aimed at producing material for crystallography.
- How the enzyme is regulated in the organism is unknown: it has neither the phosphoacceptor serine
  of animal HMGRs nor the membrane sterol-sensing domain, and no transcriptional or post-
  translational control has been reported (contrast the salinity control of the H. volcanii enzyme).
