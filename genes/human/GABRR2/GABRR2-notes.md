# GABRR2 (P28476) — research notes

Human GABA(A) receptor subunit rho-2 ("GABA(C) receptor" in the older literature),
465 aa precursor (predicted signal peptide 1-20), large extracellular N-terminal
domain, four predicted transmembrane helices, long cytoplasmic TM3-TM4 loop.
HGNC:4091, chromosome 6q14-q21, immediately adjacent to GABRR1. UniProt PE 2
(evidence at transcript level). HPA: tissue-enriched (retina). Two isoforms by
alternative initiation (P28476-1 displayed, P28476-2 = VSP_044373, an upstream
in-frame ATG whose product probably lacks a signal peptide).

## Starting point: no positive experimental GO evidence

`GABRR2-goa.tsv` has 31 rows and not one experimental code: 8 IBA (GO_REF:0000033,
PAINT nodes PTN008566841 and, for plasma membrane, the deeper Cys-loop node
PTN001054635), 15 IEA (InterPro2GO; UniProt SubCell SL-0039/SL-0219; the combined
UniProt pipeline GO_REF:0000120; GOC inter-ontology inference; five Ensembl Compara
projections from rat P47742 / mouse P56476), 4 ISS (GO_REF:0000024, manual UniProt
transfer from rat P47742 for the two molecular functions and from mouse P56476 for
the two locations) and 4 TAS (3 PINC rows from PMID:1315307 in 2003, 1 Reactome row).

Donor identities checked against the EBI proteins API (rest.uniprot.org is blocked
in this environment):

- **UniProtKB:P47742 = GBRR2_RAT** (rat Gabrr2), donor of the GO:0004890 and
  GO:0022851 ISS rows and of four Ensembl Compara projections. A one-to-one
  orthologue, so the transfers are sound, but they are **rat** evidence on a human
  entry.
- **UniProtKB:P56476 = GBRR2_MOUSE** (mouse Gabrr2), donor of the plasma-membrane
  and postsynaptic-membrane ISS rows and of the intracellular-vesicle projection.
  Also rodent, not human.
- The IBA donor lists are dominated by rodent and human GABA(A) alpha/beta/gamma/delta
  subunits (e.g. UniProtKB:P28472 beta-3, P18505 beta-1, P47870 beta-2, O14764 delta,
  P24046 rho-1 — all checked via the proteins API), i.e. the pan-GABA(A) clade.
- PANTHER (data.pantherdb.org) is unreachable here, so `just phylo` could not be run
  and **no PAINT node placement was inspected**. No IBA row is overruled in this
  review; the expected `missing_tree_evidence` warning does not arise because every
  IBA row is kept (ACCEPT or KEEP_AS_NON_CORE).

## Biology

GABA(A) receptors are heteropentameric GABA-gated chloride channels. The three rho
subunits (rho-1/GABRR1, rho-2/GABRR2, rho-3/GABRR3) are the divergent arm of the
family: they assemble into homopentamers or rho-rho heteropentamers whose
pharmacology is distinct — insensitive to bicuculline, barbiturates and
benzodiazepines, blocked by TPMPA, slowly desensitizing — and these are the
receptors historically called GABA(C). GO now treats them as a subclass of GABA(A)
receptors, and the definition of `GO:1902711` GABA-A receptor complex says so
explicitly ("or 5 chains of the GABA-A receptor subunits rho1-3 (formally known as
GABA-C receptor)"). Every GABA site lies at an interface between two neighbouring
rho subunits — UniProt's three BINDING features for 4-aminobutanoate carry the note
"ligand shared between two neighboring rho subunits" — so no single subunit holds
the ligand site or the pore alone.

Key points for this gene, with the human/rodent split made explicit:

- **Cloned from human retina, and functional as a human homooligomer.** The subunit
  was identified from a human retina cDNA library [PMID:1315307]; two years later the
  same group showed that "The rho 2 subunit also forms homooligomeric GABA-activated
  chloride channels when expressed in Xenopus oocytes", with currents smaller than
  rho-1 but similar GABA affinity and cooperativity, insensitive to bicuculline,
  hexobarbital and diazepam, and reversibly blocked by ZnCl2 [PMID:7965056]. Earlier,
  "The rho 2 receptor for gamma-aminobutyric acid (GABA) induces GABA-gated currents
  when expressed as a homooligomer in Xenopus oocytes" [PMID:8386671]. This is direct,
  **human**, protein-level functional evidence for a GABA-gated chloride channel, and
  it is cited nowhere in this gene's GOA.
- **Human rho-2 in mammalian cells, and brain-wide transcript.** "By RT-PCR, we
  demonstrated that rho 1 expression is primarily restricted to the retina, whereas
  the rho 2 subunit was present in all brain regions tested"; "Transfection of HEK-293
  cells with rho 2 cDNA resulted in GABA-gated whole-cell currents" differing from
  rho-1 in amplitude (~4:1) and inactivation; co-transfection data "support the idea
  that rho 1 and rho 2 subunits form heterooligomeric GABAC receptors in mammalian
  cells" [PMID:9987010]. So the human subunit reaches the surface and gates in a
  mammalian cell as well as in oocytes.
- **Human rho-2 pharmacology.** TPMPA and two phosphinic-acid analogues are 4-8 fold
  less potent at human rho-2 than human rho-1, and 2-MeTACA is an antagonist at rho-1
  but a partial agonist at rho-2: "These studies reveal significant differences in the
  antagonist profile of human recombinant p1 and p2 GABA(C) receptors" (the cache
  renders rho as "p") [PMID:9797041]; the same contrast holds for the cyclopropane
  analogues [PMID:11080214] and distinguishes human rho-1/rho-2 from rat rho-3
  [PMID:11861315]. The most recent study gives "GABA is slightly more potent at
  GABA-ρ2 receptors (EC50 = 800 nM) than at GABA-ρ1 receptors (EC50 = 1 µM) expressed
  in oocytes" with a ~10-fold smaller maximal current, on the "subcloned human GABA-ρ2
  cDNA" [PMID:35054520].
- **Species difference in homomer formation.** Rat rho-2 behaves differently: "r rho 2
  subunits alone were unable to form functional homomeric receptors" in oocytes
  [PMID:8524843], although "homomeric rat rho2 receptors can be expressed in HEK 293
  cells" with small, slow currents [PMID:15733087]. UniProt's human entry carries the
  rat-derived caution "Rho-2 is unable to form a functional homopentamer (By
  similarity)", which conflicts with the human oocyte data in PMID:7965056 and
  PMID:8386671 — recorded as a source defect on the UniProt reference.
- **Where rho-2 acts (rodent).** Mouse: rho subunits are "expressed predominantly in
  PC soma and proximal dendritic compartments", co-immunoprecipitate with GABA(A)
  alpha-1, and "contribute to functional ionotropic receptors that mediate a component
  of phasic inhibitory GABAergic transmission at IN-PC synapses in the cerebellum"
  [PMID:16945976]. Mouse cerebellar GFAP+ cells: "Electron microscopy revealed the
  presence of GABAρ in the plasma membrane of GFAP(+) cells", with GABAρ2-GFP in
  relatively immobile surface clusters, adult expression restricted to Purkinje
  neurons and some ependymal cells [PMID:25422464]. Rat hippocampus (the SynGO source
  behind the `GO:1904315` and `GO:0098982` projections): CACA-evoked, TPMPA-sensitive
  conductance suppresses postsynaptic excitability, and "GABA(C) receptors can be
  activated by endogenous synaptic transmitter release following strong stimulation",
  but "these receptors are extrasynaptic and activated via spillover of synaptically
  released GABA" [PMID:16420458]. Rat retina rho-2 was cloned in 1995 [PMID:7643126].
  All of this is rodent; there is no human tissue localisation beyond mRNA and
  post-mortem Western blots.
- **Human protein detected in brain.** Post-mortem Western blots show reduced protein
  for several subunits including "GABAA receptor rho 2 (GABRρ2) in superior frontal
  cortex from subjects with autism" [PMID:24668190] — not function, but it does show
  the human protein exists in brain tissue, which bears on UniProt's PE 2.
- **Partner.** The rho C-terminus binds the ZZ-zinc-finger of the SQSTM1/p62 family
  scaffold ZIP3: the binding region "interacted with 10 amino acids conserved in rho
  1-3 but not in GABA(A) receptors", and "only rho 1-3 subunits bound to ZIP3"
  [PMID:12431995], which is what the `GO:0019904` protein domain specific binding row
  rests on (via rat P47742 IPI).
- **No disease gene.** GABRR1/GABRR2 were screened and excluded in autosomal recessive
  retinitis pigmentosa [PMID:10851258]; the rest is association genetics (alcohol
  dependence, creatinine, cognition) and expression correlates (autism, schizophrenia,
  a mouse Rett model, cancer cell lines), none of which supports a GO annotation.

## Verdict summary

Core: contributes_to `GO:0022851` GABA-gated chloride ion channel activity /
`GO:0004890` GABA-A receptor activity, as part of `GO:1902711` GABA-A receptor
complex at the `GO:0005886` plasma membrane, involved_in `GO:1902476` chloride
transmembrane transport, `GO:0060078` regulation of postsynaptic membrane potential
and `GO:0051932` GABAergic synaptic transmission.

- **ACCEPT** (17 rows): the four `GO:0004890` rows, the three `GO:0022851` rows,
  `GO:1904315`, the five `GO:0005886` rows, `GO:1902711`, `GO:1902476`, `GO:0051932`,
  `GO:0060078`.
- **TOO_GENERAL** (7 rows): `GO:0004888`, `GO:0005216`, `GO:0005230`, `GO:0016020`,
  `GO:0006811`, `GO:0034220`, `GO:0007268` — each an ancestor of a term asserted and
  accepted elsewhere in this review (`GO:0004890`/`GO:0022851` for the first three,
  `GO:0005886` for membrane, `GO:1902476` for the two ion-transport terms,
  `GO:0051932` for chemical synaptic transmission). Ancestry checked in QuickGO.
- **KEEP_AS_NON_CORE** (6 rows): `GO:0019904` (real, family-level, peripheral);
  `GO:0045211` ×2 and `GO:0098982` ×2 (true of rodent rho-2, no human data, and the
  receptor's best-documented pool is extrasynaptic); `GO:0007165` (true but
  unspecific, and — unlike chemical synaptic transmission — it has no asserted
  descendant on this gene, so KEEP_AS_NON_CORE rather than TOO_GENERAL).
- **MARK_AS_OVER_ANNOTATED** (1 row): `GO:0097708` intracellular vesicle with
  `is_active_in`. A GABA-gated channel cannot be active where there is no
  extracellular GABA; trafficking through vesicles is not where the activity happens.
- **NEW** (1 row): `GO:0007214` gamma-aminobutyric acid signaling pathway, involved_in,
  IDA from PMID:7965056. Not in GOA for P28476, but present on the paralogue GABRR1
  (TAS PMID:10779366) and on GABRA6 — so it is the family convention, and the human
  functional data support it directly. ~~It is a descendant of `GO:0007165`, which the
  gene carries as a 2003 PINC TAS kept non-core here; the justification for adding a
  descendant is that the human oocyte experiment identifies the *ligand* and the
  *response*, which the generic parent does not, and GO's convention is to annotate
  the receptor of a pathway to that pathway.~~ (Superseded: `GO:0007214` is not a
  descendant of `GO:0007165`; see Independent review fixes.)

Per batch policy, the human experimental evidence (PMID:7965056, PMID:8386671,
PMID:9987010, PMID:9797041, PMID:35054520) is cited on the existing rows for terms
GOA already carries rather than added as duplicate NEW rows.

## Reactome

The row `located_in GO:0005886` TAS cites **Reactome:R-HSA-975449**, which is **not
in the local Reactome cache** (`reactome/R-HSA-975449.md` does not exist) and
reactome.org is unreachable here, so nothing from it is quoted and its text could not
be judged. The cache does hold `reactome/R-HSA-977443.md` ("GABA receptor
activation"), the pathway cross-referenced from this entry's UniProt record, whose
summary describes GABA A receptors as "fast-acting ligand gated chloride ion channels"
— consistent with the row, which is independently supported by the human functional
expression data. (Its next clause, "that mediate membrane depolarization and thus
inhibit neurotransmitter release", is a presynaptic special case and not the general
behaviour of these channels; noted but not relied on.)

## Source defects recorded

1. **PINC / PMID:1315307 (WRONG_REFERENCE, SUSPECTED, CHECK).** Four 2003 PINC TAS
   rows (GABA-A receptor activity, plasma membrane, signal transduction, chemical
   synaptic transmission) cite a cloning-and-mapping paper that assays no function and
   calls the subunit "putative"; its author statement goes only as far as "suggesting
   that the newly isolated cDNA encodes a new member of the rho subunit family,
   tentatively named GABA rho2". PMID:7965056 (same laboratory, 1994) is the paper that
   demonstrates the channel. Filed as a query to repoint, not a removal: a TAS needs
   only an author statement, and the 1992 full text is not in the cache.
2. **Ensembl / GO:0097708 (WRONG_GENE_PRODUCT, SUSPECTED, CHECK).** The projection
   comes from mouse P56476, whose own row is `is_active_in intracellular vesicle` IDA
   from PMID:30902970 — a paper on GABA-B receptor (GB1a)/APP axonal trafficking. Its
   cached full text never mentions Gabrr2 or a rho subunit; the mouse rho-2 rows from
   it may come from a proteomics supplement, which could not be read. Named as a
   candidate only.
3. **UniProt / CC:SUBUNIT (WRONG_STATEMENT, PROBABLE, CHECK).** "Rho-2 is unable to
   form a functional homopentamer (By similarity)" is transferred from rat, where it is
   true in oocytes [PMID:8524843], but human rho-2 forms functional homooligomers in
   oocytes [PMID:7965056, PMID:8386671] and in HEK-293 cells [PMID:9987010], and even
   rat rho-2 does so in HEK-293 cells [PMID:15733087].

Also noted, not filed as defects: UniProt's PE 2 ("Evidence at transcript level")
sits oddly beside Western-blot detection of the human protein in brain
[PMID:24668190], and the entry's FUNCTION block is entirely "By similarity" from
rodent rho-2 although three decades of experiments used the human cDNA. Both are
curation gaps rather than errors in a specific statement.

## Open questions

- Is there any native human tissue in which rho-2 protein has been localised
  (retina, cerebellum), as opposed to mRNA or post-mortem Western blots?
- Are human rho-2 homopentamers physiological, or is rho-2 mainly a partner of rho-1
  (and of alpha-1, per rodent co-IP) in native heteropentamers?
- Is rho-2's site of action synaptic, extrasynaptic, or both in humans? The rodent
  evidence pulls both ways (phasic IN-PC transmission in mouse Purkinje cells; GABA
  spillover onto extrasynaptic receptors in rat hippocampus), and the answer decides
  whether `GO:0045211` and `GO:0098982` should be more than non-core, and whether
  `GO:0160001` extrasynaptic signaling via GABA belongs here.
- Does the SQSTM1/ZIP3 interaction regulate rho-2 surface expression or PKC-zeta
  targeting to the receptor, as the ternary-complex model implies?

## Independent review fixes

- GO:0004890 IEA (GO_REF:0000120) row: the UniProt quote `DR   InterPro; IPR008059;
  GABAAa_rho2_rcpt.` (a cross-reference line, not curated text) replaced by the CC SIMILARITY
  text "Gamma-aminobutyric acid receptor (TC 1.A.9.5) subfamily." with record_section
  CC:SIMILARITY (verified in GABRR2-uniprot.txt line 113). No `backfill-record-sections` just
  recipe exists; the CLI `ai-gene-review backfill-record-sections --dry-run` reports nothing to
  change.
- GO:0007214 gamma-aminobutyric acid signaling pathway is NOT a descendant of GO:0007165 signal
  transduction (QuickGO ancestors: cell-cell signaling, signaling, cell communication, cellular
  process, biological regulation). Removed that claim from the NEW GO:0007214 row and from the
  GO:0007165 row, and the "NEW row would make this row redundant" sentence. Re-checked in QuickGO
  that no term in GOA or kept/proposed by the review is a descendant of GO:0007165, so the
  GO:0007165 verdict (KEEP_AS_NON_CORE, not TOO_GENERAL) stays coherent and is unchanged.
