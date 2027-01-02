# HMG2 (At2g17370, P43256) notes

## Identity

- UniProt P43256 (HMDH2_ARATH), TAIR symbol HMG2 (protein HMGR2), 562 aa. PANTHER PTHR10572:SF51.
- Class I HMG-CoA reductase: two N-terminal transmembrane helices (32-56, 77-100), linker, catalytic
  domain 147-562 with the charge-relay residues (240, 372, 448) and proton donor (544) retained (all
  ECO:0000250/PROSITE in UniProt; the catalytic machinery is intact, not degenerate).
- Paralog of HMG1 (At1g76490) from a Brassicales-Malvales duplication (PANTHER node PTN008501413);
  74% identity over 500 aligned columns. The two differ chiefly in the N-terminal region and in
  expression: [source: PMID:8302869 "HMG1 mRNA is detected in all tissues, whereas the presence of HMG2 mRNA is restricted to young seedlings, roots, and inflorescences."]
  and [source: PMID:7780305 "HMG2 expression is restricted to meristematic (root tip and shoot apex) and floral (secretory zone of the stigma, mature pollen grains, gynoecium vascular tissue, and fertilized ovules) tissues."]
  Enjuto et al. called HMGR2 "a divergent form of the enzyme" on sequence grounds, but the later
  genetics show it is functionally equivalent to HMGR1.

## Literature search (2026-12-19)

Same searches as for HMG1 (Europe PMC `(HMG1 OR HMGR1 OR At1g76490) AND Arabidopsis AND (reductase)`,
plus UniProt's curated bibliography for P43256, which lists 10 references). HMG2-specific primary
papers: Enjuto et al. 1994 (PMID:8302869), Enjuto et al. 1995 (PMID:7780305, promoter-GUS),
Suzuki et al. 2004 (PMID:14871314), Suzuki et al. 2009 (PMID:19363204, full text cached),
Kobayashi/Suzuki 2007 (PMID:17917299). No structure, no purified-enzyme kinetics and no direct
localization of the HMGR2 protein in vivo.

## Activity

- HMGR2 is a functional HMG-CoA reductase, shown two ways in Suzuki et al. 2009:
  [source: PMID:19363204 "This result biochemically indicates that HMGR2 has HMGR activity, as does HMGR1."]
  (hmg1-1 microsomes retain about 20% of wild-type HMGR activity, which must come from HMGR2, while
  hmg2-1 microsomes are at wild-type level), and
  [source: PMID:19363204 "The complementation of the hmg1 mutation by HMG2 indicates that the biochemical and cellular functions of HMGR2 are equal to those of HMGR1."]
- NADPH-dependence is not measured for HMGR2 itself; it is inferred from the intact class I catalytic
  domain, the equivalence to HMGR1 (whose Km for NADPH is 71 uM, PMID:7588795) and the family. Plants
  have no class II (NAD-dependent, EC 1.1.1.88) reductase.

## Genetics

- [source: PMID:14871314 "The hmg2 mutant showed no visible phenotype under normal growth conditions."]
  (both hmg1 and hmg2 are more sensitive than wild type to lovastatin).
- [source: PMID:17917299 "In contrast to hmg1, hmg2 showed a sterol content 15% lower than that of the wild type."]
  and [source: PMID:17917299 "A precise triterpenoid quantification using synthesized deuterated compounds of beta-amyrin (1), alpha-amyrin (2), and lupeol (3) showed that the levels of triterpenoids in hmg1 and hmg2 were 65% and 25% lower than in the wild type (WT), respectively."]
  So HMG2 contributes measurably to sterol and triterpenoid output despite the lack of a visible
  phenotype.
- [source: PMID:19363204 "hmg1 hmg2 male gametophytes appeared to be lethal based on crossing experiments"];
  plastid (MEP) isoprenoids cannot substitute.

## Localization

- Direct, on this protein: [source: PMID:8302869 "By using a coupled in vitro transcription-translation assay, we show that both HMGR1 and HMGR2 are cotranslationally inserted into endoplasmic reticulum-derived microsomal membranes."]
  UniProt records ER membrane, multi-pass, with ECO:0000269 from this paper.
- No in vivo localization of HMGR2 exists; the HMGR vesicles and OSER structures were characterised
  with HMGR1 constructs and an antibody raised against the shared catalytic domain (PMID:15618432,
  PMID:34502042), so those studies do not separate the isozymes.
- GOA rows: ER membrane (IBA, IEA from UniProt SL-0097), peroxisomal membrane (IBA), nucleus (ISM).
  The nucleus prediction is contradicted by the microsome insertion of this very protein and by its
  two TM helices.

## Phylogeny (HMG2-phylo.yaml)

- GO:0004420, GO:0008299, GO:0016126 IBAs from PTN000060346 (Archaea-Eukaryota); HMG2 is a seed of
  the sterol and isoprenoid nodes and sits inside the seed clade for all three. Sound.
- ER membrane IBA from PTN000060347 (Eukaryota): HMG2 is not a seed but its paralog AT1G76490 is, and
  one seed shares its own branch below the node. Sound, and confirmed directly (PMID:8302869).
- GO:0005778 peroxisomal membrane from PTN000060347: single seed human HMGCR (P04035), 19 steps below
  the node, 48% identity; HMG2 is outside any seed clade. The seed is an ortholog by the tree (across
  later duplications), which argues for transfer, but the location claim itself is contested in human
  and has no support in any plant or fungal member; the PTHR10572 family review assesses this IBD as
  NEEDS_PRUNING. Unlike HMG1, HMG2 has no peroxisome row of its own. REMOVE.

## Decisions (summary)

- MF GO:0004420 (IBA, IEA): ACCEPT (activity shown by assay and complementation, PMID:19363204).
- MF GO:0016616 (IEA): TOO_GENERAL.
- CC ER membrane (IBA, IEA): ACCEPT. Peroxisomal membrane (IBA): REMOVE. Nucleus (ISM): REMOVE.
- BP isoprenoid biosynthetic process (IBA, IEA, TAS): ACCEPT. Sterol biosynthetic process (IBA, IEA,
  IMP): ACCEPT. Triterpenoid biosynthetic process (IMP): ACCEPT. CoA metabolic process (IEA):
  MARK_AS_OVER_ANNOTATED.
- NEW: GO:0019287 (IMP, PMID:19363204) - HMG2 performs the mevalonate step, as HMG1 does, and the
  term is on HMG1 and HMGS but missing here.
