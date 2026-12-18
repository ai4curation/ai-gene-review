# WDR12 notes

- B7PY76 is the reviewed UniProt entry WDR12_IXOSC for the 425 aa I. scapularis
  ORF ISCW009002; UniProt assigns it to the WD repeat WDR12/YTM1 family and to
  PTHR19855:SF11 [file:genes/IXOSC/WDR12/WDR12-uniprot.txt, "DR   PANTHER;
  PTHR19855:SF11; RIBOSOME BIOGENESIS PROTEIN WDR12; 1."].
- `just fetch-gene IXOSC B7PY76 --uniprot-id B7PY76 --alias WDR12` seeded
  nine GOA rows, all electronic. Four come from UniRule UR000107549, one from
  InterPro IPR028599, and the locations are supported by UniProtKB-SubCell or
  UniProt's combined IEA pipeline.
- `just fetch-gene-pmids IXOSC WDR12` found no PMIDs in the seeded review,
  because the B7PY76 UniProt entry is inferred from HAMAP rather than from
  I. scapularis-specific experiments.
- Deep research could not run in this runtime: both Falcon and the
  Perplexity-lite fallback reported that the requested provider was
  unavailable.
- `just phylo IXOSC WDR12` could not run because
  `.cache/panther_release/PANTHER19.0.sqlite` is absent, but the committed
  `interpro/panther/PTHR19855/PTHR19855-paint.tsv` table was sufficient to
  inspect the relevant WDR12/Ytm1 IBD rows without the SQLite tree. It places
  the PeBoW and preribosome terms on PTN000458044 Deuterostomia and
  PTN000458086 Ascomycota rather than on an arthropod-covering node, while
  `just paint-losses IXOSC WDR12` reported no IRD or IKR loss on this gene's
  lineage. B7PY76 has no IBA rows, so no existing annotation in this review
  needed tree-specific IBA evidence.
- UniProtKB searches on 2026-12-08 for taxonomy_id:6945 AND xref:PTHR12221 and
  taxonomy_id:6945 AND xref:PTHR17605 found A0ACM8FXH7, an I. scapularis
  Pescadillo homolog assigned to PTHR12221/PTHR12221:SF6, and A0ACM8DN31, an
  I. scapularis ribosome biogenesis protein BOP1 homolog assigned to
  PTHR17605/PTHR17605:SF0.
- Mammalian WDR12 directly supports the predicted function: Holzel et al.
  found WDR12 in a stable Pes1 and Bop1 complex and required for processing the
  32S precursor rRNA [PMID:16043514, "Here, we show that the products of the nucleolar target
  genes Pes1 and Bop1 form a stable complex with a novel member, WDR12 (PeBoW
  complex)."].
- The B7PY76 architecture matches the diagnostic WDR12/Ytm1 module rather than
  a generic WD-repeat protein: UniProt/HAMAP predicts an N-terminal UBL/Nle
  domain at residues 7-93 plus the C-terminal WD repeats, matching the
  domain organization of characterized WDR12/Ytm1 proteins
  [file:genes/IXOSC/WDR12/WDR12-uniprot.txt, "FT   REGION          7..93
  FT                   /note=\"Ubiquitin-like (UBL) domain\""].
- Yeast Ytm1 provides independent fungal support for the conserved subcomplex:
  Ytm1 is present in 66S preribosomes with Erb1 and Nop7, and WD40 motif
  mutations delay pre-rRNA processing [PMID:16287855, "Ytm1 binds directly to
  Erb1 and is present in a heterotrimeric subcomplex together with Erb1 and
  Nop7, both within preribosomes and independently of preribosomes."].
- The N-terminal WDR12/Ytm1 UBL/MIDO region links the PeBoW subcomplex to
  Rea1/Mdn1 remodeling: yeast Ytm1 uses this N-terminal domain to bind the Rea1
  MIDAS and release the Ytm1-Erb1-Nop7 subcomplex from early pre-60S particles
  [PMID:20542003, "Here, we demonstrate that Ytm1 is capable of binding to the
  Rea1 MIDAS and that this contact is essential for an earlier step during 60S
  subunit biogenesis."].
- The existing PTHR19855 family review assesses the Deuterostomia and
  Ascomycota PeBoW-complex IBD placements as SOUND and summarizes WDR12/Ytm1
  as a conserved pre-60S assembly clade. The arthropod B7PY76 review therefore
  records a candidate PAINT MOVE_IBD/raise-the-node request rather than
  treating the missing B7PY76 IBA rows as an export failure.
