# ERG19 / MVD1 (Saccharomyces cerevisiae) — Review Notes

UniProt: **P32377** (MVD1_YEAST) · SGD: S000005326 (MVD1) · ORF: YNR043W · Chr XIV
Standard SGD name **ERG19**; aliases MVD1, MPD. PDB: **1FI4**.

## Identity and core function

ERG19 encodes **diphosphomevalonate decarboxylase** (mevalonate-5-diphosphate
decarboxylase; MDD/MVD), **EC 4.1.1.33**. It catalyzes the third and final step
of the mevalonate module of isoprenoid/ergosterol biosynthesis:

> (R)-5-diphosphomevalonate + ATP → isopentenyl diphosphate (IPP) + ADP + CO2 + phosphate
> (Rhea:RHEA:23732) [UniProt; PMID:8626466 "recombinant ... enzyme is a homodimer of 43-kDa subunits with a specific activity of 2.4 units/mg"]

This is an ATP-dependent decarboxylation: ATP phosphorylates the 3-hydroxyl of
diphosphomevalonate, and the resulting phosphate is eliminated together with the
carboxyl group (decarboxylation), yielding IPP. So although classed as a lyase
(carboxy-lyase, EC 4.1.1.x), the chemistry involves an ATP-dependent
phosphotransfer step — the enzyme is part of the **GHMP kinase superfamily**
(galactokinase, homoserine kinase, mevalonate kinase, phosphomevalonate kinase)
[PMID:15169949 "insight into phosphotransferase reactions catalyzed by a variety
of enzymes in the ... (GHMP kinase) family"].

IPP produced here is the universal C5 building block of all isoprenoids; in yeast
the downstream pathway makes farnesyl diphosphate (FPP), then squalene →
lanosterol → **ergosterol**, plus dolichol, ubiquinone, heme A, and substrates
for protein prenylation [UniProt FUNCTION; PMID:28904410].

## Essentiality and genetics

- **Essential gene** for viability. ERG19 disruption is lethal; ergosterol
  auxotrophy in the pathway cannot bypass the block at this step [PMID:9244250
  "the ERG19 gene, which was shown to be an essential gene for yeast, was disrupted"].
- A temperature-sensitive *erg19* allele carries a single **Leu79→Pro** change in a
  conserved sequence, conferring thermosensitivity [PMID:9244250; UniProt MUTAGEN L79].
- Original *erg19* mutant strains were isolated as ergosterol auxotrophs blocked in
  MDD [PMID:1779710 "mutant strains ... blocked in mevalonate diphosphate
  decarboxylase (erg19)"].
- High-level overexpression of wild-type ERG19 lowers steady-state sterol
  accumulation, suggesting a regulatory role in the mevalonate pathway [PMID:9244250].

## Structure

- Homodimer [PMID:11698677 SUBUNIT; PMID:8626466].
- Crystal structure **PDB 1FI4**, 2.27 Å, residues 1–396, solved as part of a
  structural-genomics effort on sterol/isoprenoid enzymes [PMID:11698677 "Structural
  genomics of enzymes involved in sterol/isoprenoid biosynthesis"].
- Two-domain GHMP-kinase-like fold (N-terminal + GHMP kinase C-terminal domain;
  Gene3D 3.30.230.10 + 3.30.70.890; SUPFAM ribosomal-S5-D2-like + GHMP kinase C).
- Substrate-binding residues (modeled by similarity): 19–22, 74, 153–158, 209
  (bind (R)-5-diphosphomevalonate) [UniProt FT BINDING].

## Active-site / catalytic residues

- **Asp302** is a crucial catalytic residue: D302N and D302A reduce k_cat ~10^3 and
  ~10^5-fold respectively, while still binding nucleotide — assigns a catalytic
  (general base) role to Asp302 [PMID:15169949 "10(3) and 10(5)-fold decreases in
  k(cat) ... support assignment of a crucial catalytic role to Asp 302"].
- **Lys18** influences the active site (K18M: 30-fold activity decrease, 16-fold
  higher K_m for ATP) but is not essential for chemistry [PMID:15169949].
  (Note: this study was on the GHMP/MDD active site generally; numbering per the
  enzyme studied — the conserved Asp/Lys are present in the yeast enzyme.)

## Localization

- Bulk proteomic/GFP data place the protein in the **cytoplasm/cytosol**
  [PMID:14562095 HDA cytoplasm; IBA cytosol GO_Central].
- A **vacuole** annotation (NAS) derives from the ergosterol-biosynthesis review,
  which describes the FPP/"second module" enzymes as acting in the vacuole
  [PMID:28904410]. This is a review-level, non-experimental assertion and conflicts
  with the high-throughput cytosolic localization; treat as weaker evidence. The
  UniProt comment likewise states the second module is "carried out in the vacuole"
  but cites the review, not direct localization of MDD.
- Abundance: ~13,700 molecules/cell in log-phase SD medium [UniProt MISCELLANEOUS,
  PMID:14562106].

## Pathway placement (mevalonate module)

acetyl-CoA → (HMG-CoA, HMG-CoA reductase ERG13/HMG1/HMG2) → mevalonate →
(ERG12, mevalonate kinase) → mevalonate-5-P → (ERG8, phosphomevalonate kinase) →
mevalonate-5-PP → **(ERG19/MVD1) → IPP** → (IDI1 isomerase) → DMAPP →
(ERG20, FPP synthase) → FPP → sterol/ergosterol + dolichol + ubiquinone + prenylation.

UniPathway: UPA00057 / UER00100 (IPP from (R)-mevalonate, step 3/3).

## Annotation review orientation

- **MF (diphosphomevalonate decarboxylase activity, GO:0004163)** — well supported
  by direct biochemistry (IDA PMID:8626466, PMID:15169949) and IMP (PMID:9244250,
  PMID:1779710). Clear **core function**. The multiple redundant IEA/RCA copies are
  acceptable but the IDA/IMP-backed ones are the primary evidence.
- **carboxy-lyase activity (GO:0016831)** — correct parent of GO:0004163, but a
  generalization; MODIFY/redundant relative to the specific term.
- **BP terms**: isopentenyl diphosphate biosynthetic process, mevalonate pathway
  (GO:0019287) is the most precise direct-process term -> core. Ergosterol
  biosynthetic process (GO:0006696), sterol biosynthetic process (GO:0016126),
  and isoprenoid biosynthetic process (GO:0008299) are broader pathway-context
  terms. FPP biosynthetic process, mevalonate pathway (GO:0010142) is a
  downstream process to remove: the enzyme's *direct* product is IPP, not FPP.
- **CC**: cytosol/cytoplasm well supported; vacuole is weak (NAS from a review).
- ATP binding (GO:0005524) is correct biochemically (ATP is a co-substrate),
  but current UniProt v203 dropped the GO:0005524 cross-reference present in
  v202. The current entry still carries the broad `KW   ATP-binding` keyword;
  its FT BINDING features are all for (R)-5-diphosphomevalonate rather than ATP.

## Provenance note

Automated deep research succeeded on a third attempt:
`ERG19-deep-research-falcon.md` (falcon / "Edison Scientific Literature", 17 citations,
~19 min runtime). The first two attempts failed only because the wrapper's default
600 s cap killed the provider mid-run; re-running with `--timeout 3600` let it finish.
(The `WARNING - agentapi not found in PATH` line in the logs is benign and unrelated to
the timeout.) The review is grounded in the UniProt record (P32377), the six cached
primary publications (PMID:8626466, 15169949, 9244250, 1779710, 28904410, 14562095),
the structural-genomics paper for PDB 1FI4 (PMID:11698677), the PANTHER family data
(PTHR10977), and this deep-research report.

## Deep research (falcon) — corroboration & additions

The falcon report independently confirms the core review and contradicts nothing:

- **Reaction / cofactors:** confirms the ATP-dependent decarboxylation of
  mevalonate-5-diphosphate to IPP, and additionally states the reaction **requires
  Mg2+** and is coupled to ATP hydrolysis (products IPP + CO2 + ADP)
  [Cordier 1999, doi:10.1023/a:1006181720100; PMID:42506259 "In the lower
  segment of the pathway, mevalonate undergoes sequential phosphorylation
  reactions catalyzed by mevalonate kinase and phosphomevalonate kinase, followed
  by an ATP-dependent decarboxylation step mediated by mevalonate diphosphate
  decarboxylase"]. This reinforces the added ATP-binding
  molecular function; Mg2+ dependence is family/review-level here (flagged as inferred
  by the report) and is not annotated as metal binding in UniProt P32377, so no
  metal-ion GO term was added.
- **Mechanism:** GHMP-kinase-superfamily mechanism via ATP-dependent phosphorylation of
  the substrate C3-hydroxyl (transient 3-phospho-MVAPP) then decarboxylation/elimination
  is consistent with the Asp302/Lys18 active-site biochemistry.
- **Localization:** independently described as a **cytosolic homodimer** / cytoplasmic
  precursor-module enzyme [Johnston 2020 Yeast, doi:10.1002/yea.3452;
  PMID:42506259]. This further supports flagging the NAS vacuole annotation
  (GO:0005773) as over-annotated.
- **Essentiality:** an Arabidopsis MVD cDNA complements a yeast thermosensitive
  MVD-deficient strain and rescues the lethal **ERG19 deletion** [Cordier 1999] —
  additional support for essentiality alongside PMID:9244250.
- **Regulation (context, non-core):** ERG genes including ERG19 are controlled by
  Upc2/Ecm22 (sterol-responsive) and Hap1/Rox1/Mot3 (heme/oxygen); early-module genes
  (ERG8, ERG13, ERG19) are down-regulated as oxygen decreases [Jorda & Puig 2020 Genes,
  doi:10.3390/genes11070795 = PMID:32679672].
- **Applied context (non-core):** ERG19 is included in MVA-pathway overexpression
  cassettes for terpenoid production (e.g. 528 mg/L taxadiene, Karaca 2024) and is
  discussed as part of the essential fungal sterol axis for antifungal targeting
  (Gutierrez-Perez & Cramer 2025; fungal vs human homolog <50% identity).

None of these change the annotation actions; they corroborate the core MF/BP/CC calls
and the vacuole over-annotation flag.

## 2026-10-01 current-GOA / IBA review

- Refreshed ERG19 from current UniProt/GOA before editing. Current GOA has 24
  live rows after the header; the refresh materialized the current
  `PANTHER:PTN000104601` IBA rows for `GO:0004163` and `GO:0019287`, plus
  separate `SGD_PWY:IPPSYN-PWY` and `SGD_PWY:PWY-922` RCA source rows for
  decarboxylase activity and cytosolic site of action.
- Checked `interpro/panther/PTHR10977/PTHR10977-paint.tsv` and the current
  `.cache/panther/IBD.gaf`; `PANTHER:PTN000104601` carries all three ERG19
  IBA assertions (`GO:0005829`, `GO:0004163`, `GO:0019287`). The node is a
  direct fit for the diphosphomevalonate decarboxylase clade, so the three IBA
  rows remain core `ACCEPT`s with `NO_FAILURE_CORE` propagation reviews.
- Preserved the existing `NEW` ATP-binding proposal. The refreshed GOA still
  lacks an ATP-binding row despite the direct TNP-ATP and ATP K_m data in
  PMID:15169949 and the ATP-dependent GHMP fold described by PMID:11698677.
  The refresh also moved the UniProt entry from v202 to v203 and removed the
  old `DR   GO; GO:0005524; F:ATP binding; IEA:UniProtKB-KW.` cross-reference;
  only the broader `ATP-binding` keyword remains.
- Rechecked newer literature. The 2024 isopentenol-utilization paper replaces
  the native mevalonate pathway in an engineered yeast chassis, and the 2026
  J. Fungi review updates the Garay preprint mentioned in the falcon report;
  both are pathway/engineering context and neither changes the direct GO
  annotation set for yeast ERG19.

## 2026-10-24 merge with main (PR Shepherd)

- Merged `origin/main` into the review branch to clear a `CONFLICTING` state.
  `taxon.label` now reads `Saccharomyces cerevisiae S288C`, the normalized
  `NCBITaxon:559292` label introduced by the taxon dynamic-enum binding; the
  conflicting `description` text was identical on both sides apart from line
  reflowing.
- Re-quoted the falcon support on the `GO:0005773` vacuole row, whose
  `supporting_text` was a paraphrase grandfathered in
  `conf/local_quote_baseline.yaml`. It now quotes the report's localization
  row verbatim: [file:yeast/ERG19/ERG19-deep-research-falcon.md "One
  review/preprint describes MDD/Mvd1 as a cytosolic homodimer and a 2020
  cell-factory review states the MVA-pathway proteins are mostly cytosolic.
  ... direct ERG19-specific localization experiment in *S. cerevisiae* was not
  found in retrieved texts."] That states the argument for
  `MARK_AS_OVER_ANNOTATED` more directly than the paraphrase did: the vacuolar
  placement comes from a review pathway figure, not from an ERG19 localization
  assay. The now-passing baseline entry was dropped. No term, action, evidence
  code or reason changed.

## 2026-12-03 PR #3750 reviewer follow-up (PR Shepherd)

Addresses the 🟡 of the second review, plus suggestions 7-9. No GO term,
action, evidence code or qualifier changed; this was citation selection and
prose.

- **PMID:8626466's kinetics are the human orthologue's, and the review now says
  so.** The cached abstract reads [PMID:8626466, "The recombinant human enzyme
  is a homodimer of 43-kDa subunits with a specific activity of 2.4 units/mg."],
  and of the yeast protein it says only that the homolog was cloned and
  expressed. The reference entry now carries both statements as separate
  findings with their own quotes, is flagged `full_text_unavailable`, and its
  `review_notes` spell out the split. The `GO:0004163` IDA `reason` no longer
  offers the homodimer or a specific activity as yeast evidence.
  The `ACCEPT` stands: UniProt's curated catalytic-activity and pathway
  statements for P32377 both carry `ECO:0000269|PubMed:8626466`
  [file:yeast/ERG19/ERG19-uniprot.txt, "Reaction=(R)-5-diphosphomevalonate +
  ATP = isopentenyl diphosphate + ADP + CO2 + phosphate; Xref=Rhea:RHEA:23732,
  ChEBI:CHEBI:16526, ChEBI:CHEBI:30616, ChEBI:CHEBI:43474, ChEBI:CHEBI:57557,
  ChEBI:CHEBI:128769, ChEBI:CHEBI:456216; EC=4.1.1.33;
  Evidence={ECO:0000269|PubMed:8626466};"], so a curator with the full text did
  ground the yeast activity there, which is not ours to overrule.
  UniProt likewise credits the homodimer to PubMed:11698677, not to this paper
  [file:yeast/ERG19/ERG19-uniprot.txt, "SUBUNIT: Homodimer.
  {ECO:0000269|PubMed:11698677}."].
- **The cloning sentence no longer carries ten rows.** It was supporting
  activity, process and pathway claims that cloning and expression do not
  establish. The UniProt record this PR refreshed is now a cited reference, and
  each row takes the curated statement that matches its claim: the `CC
  CATALYTIC ACTIVITY` reaction for the six `GO:0004163` rows and core function
  1, the `CC PATHWAY` step 3/3 line for the two `GO:0019287` rows, and the `CC
  FUNCTION` ergosterol-module clause for `GO:0006696`. All are curated
  `ECO:0000269` statements. The quote is retained only on the `GO:0004163` IDA
  row, whose own reference is that paper, beside the curated activity line it
  actually rests on.
- **Suggestion 7: the vacuole error is recorded as a source defect.** UniProt's
  own curated FUNCTION text asserts it [file:yeast/ERG19/ERG19-uniprot.txt,
  "The second module is carried out in the vacuole and involves the formation
  of farnesyl diphosphate"] on author-statement evidence only
  (`ECO:0000303|PubMed:32679672`), which is the same weak evidence class as the
  NAS row this review marks over-annotated. That quote is now in the row's
  `supported_by`, and a `review.source_defects` entry asks UniProt to check the
  clause (`requested_change: CHECK`, not a removal: the clause is about the
  whole second module, and we have assessed the localization of MVD1 only).
- **Suggestion 8: `GO:0016831` no longer quotes a title.** The `MODIFY` to
  `GO:0004163` now rests on the curated reaction statement plus the paper's own
  GHMP-family conclusion [PMID:15169949, "Demonstration of the influence of
  conserved aspartate 302 appears to represent the first documentation of the
  functional importance of a residue in the MDD catalytic site and affords
  insight into phosphotransferase reactions catalyzed by a variety of enzymes
  in the galactokinase, homoserine kinase, mevalonate kinase,
  phosphom-evalonate kinase (GHMP kinase) family."].
- **Suggestion 9: "two-domain" corrected.** The cited paper says
  [PMID:11698677, "Mevalonate-5-diphosphate decarboxylase (MDD) is a
  single-domain alpha/beta protein that catalyzes the last of three sequential
  ATP-dependent reactions which convert mevalonate to isopentenyl diphosphate"].
  The `description` and the finding now follow the paper, and the two-domain
  reading is attributed where it comes from: UniProt's SCOP-based `DR SUPFAM`
  lines (SSF55060 GHMP Kinase C-terminal domain, SSF54211 Ribosomal protein S5
  domain 2-like).
- **Not changed, deliberately.** Suggestion 10 (`GO:0008299` as `TOO_GENERAL`
  rather than `ACCEPT`): the reviewer called it a judgement either way, and the
  existing product-class argument is explicit in the row, so a shepherd pass is
  the wrong place to flip a term-level call. Suggestion 11 (folding core
  function 2 into core function 1): restructuring `core_functions` changes what
  the review asserts as its core claims, which again is a curator's call rather
  than a review-follow-up fix. Both are left for the gene's next substantive
  pass.
