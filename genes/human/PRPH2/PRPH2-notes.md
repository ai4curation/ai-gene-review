# PRPH2 (peripherin-2 / RDS, P23942) review notes

Campaign: DISMECH_VISION_ALIGNMENT. No OpenScientist report was available; the review is
grounded in the UniProt record, the GOA-cited papers and primary papers fetched for this review.

## Function summary (with provenance)

- Tetraspanin of the photoreceptor outer segment disc rim. "Peripherin/rds and rom-1 are
  homologous integral membrane protein subunits found as an oligomeric complex at the rim
  regions of rod and cone photoreceptor outer segment disks" [PMID:8634257]. Bovine ROS.
- Forms non-covalent homo- and hetero-tetramers with ROM1 that are linked into higher-order
  complexes by the Cys150 intermolecular disulfide [PMID:29961824, mouse knock-in]. Human
  PRPH2-ROM1 cryo-EM structures (HEK293T-expressed): "Cysteine bridges connect dimers forming
  positive-curved oligomers" [PMID:36351012].
- Membrane bending: "the intrinsically disordered cytoplasmic C-terminus of the photoreceptor
  tetraspanin peripherin-2/rds (P/rds) can directly generate membrane curvature" [PMID:23886945];
  liposome assays with a C-terminal domain and amphipathic-helix peptide (species of the construct
  not stated in the abstract). GO now has GO:0180020 membrane bending activity.
- Outer segment morphogenesis: "Prph2 is essential for the formation of photoreceptor outer
  segments" and initiates disc formation, maturation requiring Prph2/Rom1 oligomers
  [PMID:30307502, PMID:29961824, mouse]. Mouse Prph2 carries GO:0035845 by IMP/IGI.

## Decisions in brief

- Core: membrane bending activity (NEW, ISS), photoreceptor cell outer segment organization (NEW,
  ISS from mouse), location photoreceptor disc membrane (NEW, IC; rim of discs).
- `membrane` rows MODIFY to photoreceptor disc membrane.
- Plasma membrane IBA (tetraspanin family) and the TspanC8-type IBAs (protein maturation,
  protein localization to plasma membrane; donor TSPAN33 Q86UF1) marked as over-annotation.
- Y2H protein-binding rows (PMID:32814053) removed as uninformative.
