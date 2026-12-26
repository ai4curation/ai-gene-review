# TEX101 (Q9BY14) research notes

Human TEX101 (testis-expressed protein 101; aliases NYD-SP8, SGRG, scleroderma-associated
autoantigen) is a 249-residue precursor with a 25-residue signal peptide, a C-terminal
propeptide replaced by a GPI anchor at N222, two N-glycosylation sites and two tandem
Ly6/uPAR (LU) domains (crystal structure 7BPR, residues 26-222). Tissue-enriched in testis
(HPA). GOA holds no positive experimental annotation for the human protein: every row is
ISS/IEA from mouse Tex101 (Q9JMI7), IBA, or Reactome TAS.

## Key papers

### Human protein
- PMID:30429210 (Schiza et al. 2019, full text). Missense variant rs35033974 (G99V) causes
  near-complete loss of the variant protein in spermatozoa ("the abundance of the G99V form
  was ∼97% lower than predicted"). Spermatozoa from four homozygous men: LY6K is the top
  down-regulated protein; Western blot "confirmed reduced levels of TEX101, LY6K, and ADAM29
  proteins, while levels of a testis-specific protein DPEP3 ... were not affected". Human
  genetic evidence for the cell-surface chaperone / partner-stabilising role. Imaging of
  ejaculated human spermatozoa: TEX101 in the neck, equatorial and post-equatorial regions,
  "In the equatorial and postequatorial regions TEX101 and LY6K were localized to the plasma
  membrane"; only LY6K was occasionally in the acrosomal region. Also notes that ADAM3, ADAM5
  and ADAM6 are noncoding pseudogenes in human, so the mouse ADAM3-based mechanism cannot be
  transferred as such. Homozygous fathers exist, so the variant is not a monogenic cause of
  infertility.
- PMID:30097533 (Schiza et al. 2018, abstract only). Co-IP-MS of human TEX101 from testis and
  spermatozoa: DPEP3 is the top interactor; TEX101-DPEP3 complex validated by hybrid
  immunoassay; antibody T4 disrupts it. Supports a physical complex (protein binding only; no
  informative MF term).
- PMID:28330469 (Korbakis et al. 2017, full text). Seminal plasma: TEX101 mostly an unbound free
  soluble form, small fraction with seminal microvesicles; absent after vasectomy, so it is of
  testicular origin. IHC of human testis: no staining of Sertoli, Leydig or spermatogonia;
  "very intense extracellular/membrane staining in secondary spermatocytes, spermatids, and
  testicular spermatozoa". Human support for plasma membrane and extracellular region.
- PMID:19153666 (Yin et al. 2009, abstract only) and PMID:21380641 (review). Human sperm
  GPI-anchored NYD-SP8 (= TEX101) is released during sperm-egg interaction, binds cumulus cells
  and triggers calcium-dependent progesterone release leading to the acrosome reaction;
  immunisation of mice reduced fertility. Single laboratory, not replicated; conflicts with the
  mouse picture in which TEX101 is shed in the caput epididymis before sperm reach the egg.
  Not used for a NEW row; raised as a question.
- PMID:16516155 (Teng et al. 2006). Cloning (SGRG); in situ signal in spermatogonia, in contrast
  with protein data (absent from spermatogonia in PMID:28330469). Speculative ECM-degradation
  function by uPAR analogy, not supported later.
- PMID:32608065 (Masutani et al. 2020, abstract). Crystal structures of human and mouse TEX101:
  two tandem LU domains; surfaces proposed for protein or membrane interaction.

### Mouse ortholog (source of the ISS/IEA rows)
- PMID:23633567 (Fujihara et al. 2013): Tex101-/- males produce normal-looking but
  fertilization-incompetent sperm lacking ADAM3; ACE removes TEX101 (GPI-releasing activity,
  not peptidase) and this removal is required for fertile sperm.
- PMID:23969891 (Li et al. 2013; short communication, no abstract cached): Tex101 knockout
  sperm fail to migrate into the oviduct.
- PMID:24501175: LY6K/TEX101 GPI-anchored complex; Ly6k-/- phenocopies oviduct-migration
  failure without ADAM3 loss.
- PMID:27005865 (full text): in Tex101-/- testis Ly6k mRNA is translated but Ly6k protein is
  barely present; siRNA in a TEX101/Ly6k double-positive line: both partners stabilise the
  complex; TEX101 on the plasma membrane and in cytoplasmic/vesicular regions of spermatocytes
  and spermatids. No acrosome statement found in the cached text, although UniProt cites this
  paper for the mouse "acrosome" location (perhaps from a figure).
- PMID:16388701: TEX101 shed from sperm in the caput epididymis.
- PMID:16678124: cellubrevin (VAMP3) associated with TEX101; vesicle trafficking to the surface.
- PMID:18503752, PMID:15917346: TEX101 in detergent-resistant membrane fractions (testis, sperm).
- PMID:19144954 (full text): mouse sperm DRM protein localisation. "TEX101 ... was present only
  in the cytoplasmic droplet." MGI cites this paper for an IDA "acrosomal membrane" row on mouse
  Tex101, which is the sole source of the human IEA acrosomal membrane row. The paper places the
  acrosomal cap signal on IZUMO, caveolin 2 and flotillin 2, not TEX101. Recorded as a source
  defect query to MGI.
- PMID:21724266: DPEP3-TEX101 complex on spermatocytes, spermatids, testicular sperm.
- PMID:16822331, PMID:18620756: N-glycosylation, GPI anchor (PI-PLC sensitive); soluble forms.
- PMID:35774118 (review, full text): "Mice with a partial disruption of the TEX101 gene ...
  possessed normal sperm morphology and sperm motility, but were ultimately infertile".
  Contradicts the sperm-motility rows.

### Bovine
- PMID:24818024: GPI-anchored, N-glycosylated TEX101 in testicular and epididymal sperm plasma
  membrane fractions; head staining but not equatorial/post-acrosomal (differs from human).

## Evidence per annotation (summary of verdicts)
- plasma membrane (IEA, ISS, TAS): ACCEPT. Human IHC and sperm imaging plus GPI anchor.
- extracellular region (IEA, ISS, TAS): KEEP_AS_NON_CORE. Shed soluble form in human seminal
  plasma; function of the soluble form unknown.
- membrane raft (IEA, ISS) and plasma membrane raft (IBA): KEEP_AS_NON_CORE. Mouse DRM data;
  operational (detergent resistance); no human raft data found. (Superseded for membrane raft:
  now TOO_GENERAL; see Independent review fixes.)
- cytoplasmic vesicle (IEA, ISS): KEEP_AS_NON_CORE. Biosynthetic transport vesicles in mouse
  spermatocytes/spermatids; human primary spermatocytes show cytoplasmic staining.
- acrosomal vesicle (IEA, ISS): MARK_AS_OVER_ANNOTATED. Human sperm imaging places TEX101 at the
  plasma membrane of equatorial/post-equatorial regions and neck, not the acrosome; mouse basis
  not visible in cached text.
- acrosomal membrane (IEA): REMOVE; its only source (MGI IDA, PMID:19144954) reports TEX101 only in
  the cytoplasmic droplet.
- binding of sperm to zona pellucida (IBA, IEA, ISS): MARK_AS_OVER_ANNOTATED. In mouse TEX101 acts
  in testicular germ cells and is removed from sperm before fertilisation; the ZP defect is
  secondary to ADAM3 loss, and ADAM3 is a pseudogene in human. Requirement, not participation.
- fertilization (IEA, ISS): KEEP_AS_NON_CORE. Records the mouse requirement for fertile sperm.
- flagellated sperm motility and its regulation (IBA, IEA, ISS): MARK_AS_OVER_ANNOTATED. Knockout
  sperm motility reported normal; defect is oviduct entry.
- NEW protein stabilization (GO:0050821), IMP, PMID:30429210 (human G99V natural knockdown), with
  mouse PMID:27005865.

GOA has two ISS rows each for extracellular region and plasma membrane (2017 and 2021 dates,
same mouse donor); the stub collapses them to one row each. One transfer per donor, not an error.

## Open questions
- Does human TEX101 act on ejaculated sperm (it is retained there, unlike mouse)?
- Is the NYD-SP8 cumulus/acrosome reaction effect reproducible?
- Which partner proteins does human TEX101 stabilise besides LY6K and ADAM29, and is ACE or
  GPLD1 the releasing enzyme in human?
- PANTHER is unreachable here, so the IBA node PTN000421721 (seeded by mouse Tex101 only) could
  not be inspected.

## Independent review fixes

- GO:0045121 membrane raft (IEA, ISS): KEEP_AS_NON_CORE -> TOO_GENERAL. The earlier reason said
  the is_active_in plasma membrane raft row does not entail located_in membrane raft; under the
  repo's rules is_active_in entails located_in (action_consistency.py `_QUALIFIER_ENTAILS`), so
  the term is entailed by plasma membrane raft (GO:0044853), kept on the IBA row. Plasma membrane
  raft itself stays KEEP_AS_NON_CORE.
- GO:1901317 regulation of flagellated sperm motility (IBA, MARK_AS_OVER_ANNOTATED): added
  propagation_review, root_cause SOURCE_BAD. Seeds verified in TEX101-goa.tsv WITH/FROM
  (MGI:MGI:1930791, PANTHER:PTN000421721); QuickGO confirms the mouse Q9JMI7 IMP from
  PMID:23633567 assigned by UniProt. Failure modes ROLE_CONFLATION and SOURCE_EVIDENCE_WEAK;
  LINEAGE_OR_TAXON_MISMATCH (suggested by the reviewer) was not used because sperm motility
  occurs in the target lineage and the problem is the seed itself.
