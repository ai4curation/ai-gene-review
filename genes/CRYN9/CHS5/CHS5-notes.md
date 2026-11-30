# CRYN9 CHS5 curation notes

- Seeded `CHS5` from UniProt `J9VNT4`; QuickGO returned 16 rows: chitin
  synthase activity from GO_REF:0000120, IMP, and ISS; chitin biosynthesis from
  TreeGrafter and IMP; plasma membrane, cell septum, cell tip, and cell
  periphery location rows; fungal-type cell wall organization; ATP binding,
  cytoskeletal motor activity, and myosin complex rows from the InterPro
  myosin-head-like signature; and a generic hexosyltransferase parent from the
  chitin-synthase InterPro entry.
- C. neoformans H99 CHS5 has no PAINT IBA row in the current GOA snapshot.
  TreeGrafter emits broad chitin-synthase and wall-process rows from PTHR22914,
  and UniProt transfers chitin synthase activity from S. cerevisiae Chs3 plus
  cell septum and cell tip from Aspergillus nidulans CsmA.
- Banks et al. made individual H99 chitin synthase deletion mutants and report
  deleting more than 98 percent of `CHS5`
  [PMID:16278457, "greater than 98% of CHS5"]. The PMID cache is abstract-only
  because the fetcher hit a publisher-restricted PMC path; the ASM PDF was
  consulted for the CHS5-specific Fig. 8 result that `chs4` and `chs5` strains
  had about half as much chitin as wild type.
- Banks et al. classify C. neoformans Chs5 as the class V-myo chitin synthase:
  it has class V chitin synthase sequence properties and the N-terminal
  myosin-motor-like domain. They also predicted six transmembrane regions and a
  cytoplasmic catalytic domain for the C. neoformans chitin synthase set,
  consistent with a multipass plasma-membrane polymerase.
- The myosin-head-like domain explains InterPro's `GO:0005524` ATP binding row
  and is consistent with UniProt's predicted ATP-binding feature, but the
  domain is embedded in a chitin synthase. UniProt specifically notes, by
  similarity to A. nidulans CsmA/G5EB74, that the N-terminal MMD does not seem
  to have motor activity and instead supports polarized cell-wall synthesis
  through actin binding, so cytoskeletal motor activity and myosin complex are
  removed as InterPro2GO overextensions.
- CHS5 and A. nidulans CsmA/G5EB74 are both PTHR22914:SF45 class V-myo chitin
  synthases. This makes the CsmA septum transfer much stronger for CHS5 than
  for the SF13 CHS4 review: the annotation is still orthology-based, not a
  direct C. neoformans localization assay, but it is appropriately
  subfamily-scoped. The transferred `cell tip` term is kept only as a non-core
  hyphal-state inference because vegetative C. neoformans grows as a budding
  yeast rather than as a cylindrical hypha.
- Rodrigues et al. reused the Banks individual `chs1-8` deletion strains to
  assay capsule, extracellular vesicle, and chitinase phenotypes
  [PMID:32743128, "Other mutants with no apparent cell wall alterations (chs4Δ and
  chs5Δ) produced high values of extracellular vesicle detection"]. These
  phenotypes support a cell-wall/capsule consequence of CHS5 loss but are too
  downstream for a new vesicle or capsule GO term.
- The UniProt `CC:DISRUPTION PHENOTYPE` capsule sentence correctly captures
  lower fiber density and abnormal fiber distribution in `chs5Δ`, but its
  decreased-diameter clause appears to conflate CHS5 with the `chs3Δ`
  polysaccharide-diameter reduction. Rodrigues et al. summarize polysaccharide
  diameter for the eight mutants as `Increased`, `Increased`, `Reduced`,
  `Increased`, `Increased`, `Increased`, `Similar`, `Increased`, respectively.
- Pianalto et al. measured wall-biosynthetic transcription after caspofungin and
  found that CHS5 was one of the genes repressed rather than induced by the drug
  [PMID:31266771, "CHS5, CHS6, CDA2, and CDA3 all displayed decreased
  expression during caspofungin treatment"]. This connects CHS5 to the
  echinocandin stress response but does not by itself show a new
  stress-specific molecular function.
