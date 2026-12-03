# CRYN9 CHS4 curation notes

- Seeded `CHS4` from UniProt `J9VF17`; QuickGO returned 10 rows: exact chitin
  synthase activity from GO_REF:0000120, IMP, and ISS, plasma membrane from
  UniProtKB-SubCell, TreeGrafter projections to chitin biosynthesis, cell
  septum, fungal-type cell wall organization and cell periphery, and an
  InterPro2GO hexosyltransferase parent row.
- C. neoformans H99 CHS4 has no PAINT IBA rows in the current GOA snapshot.
  The current PANTHER evidence arrives through TreeGrafter/GO_REF:0000118
  and combined automated GO_REF:0000120 rows that name `PANTHER:PTN001115648`;
  the local `PTHR22914` PAINT file does not contain that node. The PTHR22914
  family review still supports the broad family claim that all classes are
  GT2 chitin synthases.
- Banks et al. made individual H99 chitin synthase deletion mutants and report
  deleting more than 97 percent of `CHS4` in the relevant construct
  [PMID:16278457, "This resulted in the deletion of greater than 95% of CHS1,
  greater than 81% of CHS2, greater than 99% of CHS3, greater than 97% of
  CHS4"]. The PMID cache is abstract-only because the fetcher hit a
  publisher-restricted PMC path; the ASM PDF was consulted for the
  CHS4-specific Fig. 8 result on page 1910 that `chs4` and `chs5` strains had
  about half as much chitin as wild type.
- Banks et al. classify C. neoformans Chs4 and Chs5 as the two class-V chitin
  synthases after phylogenetic analysis of the conserved catalytic domain.
  Chs4 lacks the myosin-motor extension present in Chs5, but retains the
  multipass chitin synthase domain architecture expected for a membrane enzyme.
- PTHR22914 PAINT has no IBA row on the `PTN001115648` TreeGrafter node that
  GOA reports for CHS4, and it has no row for J9VF17 itself. The snapshot does
  carry septum and fungal-type wall organization on the class-V-seeded
  `PTN001115636` node, seeded partly by A. nidulans CsmA; that node is not
  assessed in the merged family review, so the CRYN9 review treats the wall
  process as supported by direct CHS4 phenotypes but leaves the septum
  compartment over-annotated pending CHS4-specific localization.
- Rodrigues et al. reused the Banks individual `chs1-8` deletion strains to
  assay capsule, extracellular vesicle, and chitinase phenotypes
  [PMID:32743128, "differed from wild type cells in at least four phenotypic
  traits"]. These phenotypes support a cell-wall/capsule consequence of CHS4
  loss but are too downstream for a new vesicle or capsule GO term.
- Pianalto et al. measured wall-biosynthetic transcription after caspofungin
  and found significant CHS4 up-regulation [PMID:31266771, "CHS1, CHS2, CHS4,
  CHS7, SKN1, and CDA1 all exhibited significant increases in expression"].
  This connects CHS4 to the echinocandin stress response but does not by itself
  show that CHS4 protein relocalizes or has a distinct stress-specific
  molecular function.
