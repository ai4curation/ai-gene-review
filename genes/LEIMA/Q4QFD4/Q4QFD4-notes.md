# LmjF15.0510 / ISP2 (Q4QFD4, ECOT2_LEIMA) - Leishmania major - curation notes

**Manual literature review:** `just deep-research LEIMA Q4QFD4 --provider perplexity`
could not run in this workspace because the installed deep-research client only exposed
the `claude_code` provider. I therefore reviewed the seeded UniProt/GOA files, cached
primary publications, current UniProt/PANTHER/QuickGO records, RCSB PDB records for ISP2
structures, and PubMed/PMC search results manually. I did not edit generated provider
research.

## Identity

- UniProt Q4QFD4, ECOT2_LEIMA, 158 aa, ORFNames `LmjF15.0510` and
  `LmjF_15_0510`.
- The Leishmania papers call this gene **ISP2** or LmISP2. UniProt has no `GN Name=`
  line, so the review keeps the accession in the directory name and uses the TriTrypDB
  ORF identifier `LmjF15.0510` as the gene symbol.
- Domain/family calls agree: MEROPS I11.003, CDD Ecotin, Pfam PF03974, InterPro
  ecotin signatures `IPR005658` and `IPR023084`, and PANTHER `PTHR35890:SF3`.

## Core molecular activity

ISP2 is an ecotin/I11-family inhibitor of trypsin-fold S1A serine peptidases. Two
primary papers support the existing `GO:0004867 serine-type endopeptidase inhibitor
activity` row:

- Faria et al. 2011 (PMID:21098233) used L. major `isp2/isp3` null parasites and
  macrophage infection assays. The phenotype was rescued by recombinant ISP2 during the
  first 3 h of macrophage contact
  [source: PMID:21098233 "The addition of APT or r-ISP2 during the initial 3 h of interaction rescued the mutant parasites from cell death"].
  The paper tied the double-mutant phenotype to neutrophil elastase and TLR4 rather than
  to complement activation
  [source: PMID:21098233 "We present evidence that ISP2 plays a role in oxidant resistance by controlling the activity of NE and preventing the activation of TLR4 mediated responses by L. major."].

- Nagy et al. 2019 (PMID:31860690) purified L. major ISP2 and compared it with
  E. coli, Y. pestis and P. aeruginosa ecotins. The L. major protein inhibited the
  complement MASP proteases in vitro and the four ecotins all blocked lectin-pathway
  activation in normal human serum
  [source: PMID:31860690 "Here we show, that ecotin orthologs from Escherichia coli, Yersinia pestis, Pseudomonas aeruginosa and Leishmania major are potent inhibitors of MASP-1 and MASP-2, the two key activator proteases of the complement lectin pathway."],
  [source: PMID:31860690 "all four ecotin orthologs block LP-activation in normal human serum (NHS) with high and equal efficiency"].

## Existing rows

- `GO:0004867`, InterPro IEA: **ACCEPT**. The family mapping is biologically right for
  this protein and is backed by direct L. major ISP2 inhibition evidence from
  PMID:21098233 and PMID:31860690.
- `GO:0042784`, GeneDB IMP to PMID:21098233: **MARK_AS_OVER_ANNOTATED**, with a
  GeneDB/TriTrypDB source defect. Faria et al. 2011 is the macrophage
  neutrophil-elastase/TLR4 study and does not assay host complement activation, so the
  upstream row's term should be moved to the supported TLR4-suppression term rather
  than merely linked to the wrong PMID or deleted outright. Nagy et al. 2019 make the
  MASP/complement claim biochemically plausible with purified ISP2, but they do not
  show that native L. major ISP2 reaches host serum complement components during
  infection. A future direct-assay row would need intact-parasite evidence and might
  use the existing generic complement-suppression term, the child `GO:0141115
  symbiont-mediated suppression of host complement activation by inactivation of
  complement proteins`, or a new child for inhibition of lectin-pathway serine
  proteases.
- `GO:0039722`, PMID:21098233: **NEW**. Faria et al. show that ISP2 suppresses an
  NE-dependent route to macrophage TLR4 activation. Although their mutant deletes both
  `isp2` and `isp3`, recombinant ISP2 rescue and undetectable ISP3 protein support
  attributing the pathway-suppression effect to ISP2.

## PANTHER and IBA

PTHR35890's PAINT file has two IBD rows, `GO:0004867` and periplasm
`GO:0030288`, both placed at node `PTN002185576` for Gammaproteobacteria and seeded
only by E. coli ecotin P23827. This is not a family-wide ancestral call that should
have propagated to the Leishmania/Trypanosoma branch. `just paint-losses LEIMA Q4QFD4`
reported no IRD or IKR loss on the Q4QFD4 lineage, and `just phylo` could not run
because the PANTHER19.0 SQLite release is not present in this workspace.

## Open questions

- Is L. major ISP2 physically exposed to serum MASP complexes in the parasite stage
  relevant to mammalian entry, or is the MASP/alternative-pathway result primarily a
  biochemical capacity of purified ISP2?
- Would GO prefer the existing generic complement-suppression term for MASP inhibition,
  the `GO:0141115` inactivation-of-complement-proteins child, or a new child describing
  suppression through inhibition of host complement lectin-pathway serine proteases?
- Which phenotypes belong to ISP2 alone? Faria et al. argue the `isp2/isp3` null
  phenotype is probably ISP2-driven because ISP2 is abundant and ISP3 protein was not
  detected, but direct single-gene mutant/complementation assays would settle it.
