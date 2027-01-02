# FOXRED2 (ERFAD) curation notes

UniProt `Q8IWF2`; HGNC symbol **FOXRED2**, widely called **ERFAD** in the
functional literature (UniProt lists `ERFAD` as a synonym, cited to
PMID:21359175). 684 aa precursor with a predicted signal peptide (1-26) and a
C-terminal ER-retention motif at 681-684, N-glycosylated at Asn143.

No provider deep-research file exists for this gene. `just deep-research human
FOXRED2 --provider perplexity` was attempted on 2026-12-18 and failed:
`Provider 'perplexity' not available. Available: openscientist, claude_code`.
Per the repository rule, nothing here is named `-deep-research-<provider>.md`;
these are my own notes.

## What is established

**An ER-luminal flavoprotein that acts in ERAD.** The gene was characterised in
one primary paper [source: PMID:19706418 "In this study, we characterize ERFAD (ER flavoprotein associated with degradation), an ER luminal flavoprotein that functions in ERAD."]. Knockdown delays degradation of a model substrate
[source: PMID:19706418 "Upon knockdown of ERFAD, the degradation of the ERAD model substrate ribophorin 332 is delayed, and the overall level of polyubiquitinated cellular proteins is decreased."]. The effect is substrate-selective: it applies
to the SEL1L/Hrd1-dependent substrate RI332 but not to the Hrd1-independent
substrate TCRα [source: PMID:19706418 "Conversely, we observed no effect of ERFAD knockdown on the degradation of the Hrd1-independent ERAD substrate TCRα"].

**FAD is bound.** [source: PMID:19706418 "Our studies show that ERFAD is a flavoprotein."] UniProt records the cofactor with experimental evidence
(`COFACTOR: Name=FAD` with `ECO:0000269|PubMed:19706418`).

**Partners.** SEL1L, OS-9 and ERdj5/DNAJC10 [source: PMID:19706418 "We also identify the ERAD components SEL1L, OS-9 and ERdj5, a known reductase of ERAD substrates, as interaction partners of ERFAD."], and the PDI-family protein ERp90/TXNDC16
[source: PMID:21359175 "Importantly, we show that ERp90 co-immunoprecipitates with ERFAD, a flavoprotein involved in ER-associated degradation (ERAD), through what is most likely a direct interaction."]. SEL1L recurs in three large-scale
interactome studies (PMID:22119785, PMID:28514442, PMID:33961781), so the
interaction is well replicated. The first of those also replicates the ERp90
interaction, in the same cluster [source: PMID:22119785 "In addition to confirming the ERFAD-SEL1L interaction30, cluster 5D validated the recently reported interaction of ERFAD with TXD16/ERp9024, reinforcing the connection between ERAD and oxidative protein folding/unfolding."], so two of the four recorded partners
rest on more than one study.

**Isoform 2 is unlikely to be the functional form.** UniProt records two
isoforms. Isoform 2 (`Q8IWF2-2`, `VSP_033997`) is missing residues 1 to 327 of
the 684-residue displayed sequence, so it lacks both the predicted signal peptide
(1 to 26) and the FAD-binding Rossmann motif at residue 37 found by the motif
scan. A protein without the signal peptide is not made into the ER lumen, and one
without the dinucleotide-binding motif is not expected to bind FAD. Every
functional observation in the literature is on the full-length protein, so all
the annotations in this review are read as applying to isoform 1, and none are
marked isoform-specific. Isoform 2 is supported only by the cDNA sequencing
project that reported it (`ECO:0000303|PubMed:14702039`); whether it is
translated at all is unknown.

## What is not established: the catalytic activity

This is the central gap. The authors who characterised the protein could not
determine its redox chemistry [source: PMID:19706418 "Despite considerable effort, we were unable to purify sufficient amounts of the protein to reliably determine whether it is capable of using NADPH."] and were explicit that the reductase
role is a hypothesis, not a result [source: PMID:19706418 "Although we do not have direct evidence that ERFAD is a reductase for ERdj5, this will be an obvious working hypothesis to guide future experiments."]. UniProt's FUNCTION line is
correspondingly hedged ("Probable flavoprotein which may function in endoplasmic
reticulum associated degradation (ERAD)"). Pharos classes the protein Tdark.

Seventeen years after the gene was cloned, no substrate, no product and no
turnover number has been reported for ERFAD.

### The monooxygenase IBA is over-propagated

GOA carries `GO:0004497` monooxygenase activity by IBA. `just phylo human
FOXRED2` shows why this is weak, and the contrast with the gene's other IBA rows
is sharp. Two different PAINT nodes are involved:

- **PTN002461028** — the **family root**, a speciation node at **LUCA**, 752
  leaves in 95 species across **53 subfamilies**. This node carries the
  monooxygenase assertion. FOXRED2 sits 21 steps below it across 2 duplications.
  The eight seeds are flavin monooxygenases: plant YUCCA indole-3-pyruvate
  monooxygenases, an FMO-type fly protein, yeast, rice, *M. tuberculosis* and
  *Xanthomonas*. The nearest seed shares 20% identity over 184 aligned columns
  spanning only 27% of FOXRED2.
- **PTN001125207** — a speciation node at **Metazoa-Choanoflagellida**, 40 leaves
  and **one subfamily** (`PTHR43539:SF23`, the ERFAD subfamily). This node carries
  ERAD and ER-lumen, and FOXRED2's own experimental annotation is among its
  seeds.

So the two subfamily-specific claims rest on a tight, well-placed node, and the
catalytic claim rests on the broadest node in the tree. The seeds do bracket
FOXRED2 and it is inside their clade — that argues the family is genuinely
FAD-dependent, which nobody disputes — but a LUCA-level node spanning 53
subfamilies cannot specify *which* flavin chemistry a given subfamily performs.
Monooxygenase activity has never been assayed for ERFAD.

### Reported activities that are not the core function

- **Xenobiotic prodrug reduction.** Forced FOXRED2 expression increases reductive
  activation of hypoxia-targeted nitro prodrugs in cells [source: PMID:24632291 "Forced expression of FOXRED2 increased SN29428 activation and cytotoxicity in hypoxic HEK293 cells"]. The authors note this was a new role for the protein
  [source: PMID:24632291 "one of which (FOXRED2) has not previously been implicated in xenobiotic metabolism"]. This shows the protein can act as a one-electron
  flavoreductase, but on synthetic compounds in an overexpression assay — not a
  physiological substrate.
- **Proteasome inhibition on overexpression.** [source: PMID:20972601 "Over-expression of FOXRED2 inhibits proteasome activity in the microsomal fractions containing ER and interferes with proteasome assembly"]. An overexpression phenotype in an
  Aβ-toxicity model; it does not establish a normal cellular role.
- **Melanoma cell proliferation.** Knockdown reduces proliferation, invasion and
  migration of melanoma lines (PMID:38076169). A cancer-cell dependency, not a
  molecular function.

## The bromination conjecture (external, not peer reviewed)

An external conjecture page, <https://conjectures.claude.com/genome-gazing/292>,
proposes that ERFAD brominates tryptophan at carbon 6 and is a source of human
blood 6-bromotryptophan. Its three lines are homology to the sponge enzyme OroF
and the bacterial halogenase DarH; a rare-variant burden association between
FOXRED2 and plasma 6-bromotryptophan in the GCKD study, with a matching
association for its partner TXNDC16/ERp90 in METSIM; and enrichment of both
transcripts in the brominated-dye gland of the sea snail *Dicathais orbita*. The
page states the idea is untested and offers the alternative that ERFAD only
supplies electrons or peroxide to a separate halogenating enzyme.

The premise behind it is real and predates the conjecture by two decades: a
bovine hypothalamic neuropeptide was purified and found to carry a bromine
[source: PMID:12118011 "we found that the purified endogenous ligand was a peptide with 29 amino acid residues and that it was uniquely modified with bromine. We subsequently determined that the C-6 position of the indole moiety in the N-terminal Trp was brominated."], and no mammalian enzyme has ever been shown to
install it. The position matters: the brominated residue in neuropeptide B is a
tryptophan brominated on C-6 of the indole, which is the same regiochemistry as
the 6-bromotryptophan the conjecture builds on. So the question the conjecture
asks is a genuine one, whatever becomes of its proposed answer.

**The conjecture itself is recorded as a hypothesis and is used nowhere as
evidence.** It is not
peer reviewed, it carries no accessible primary data of its own, and GO
annotation needs the underlying papers, not a summary of them. Two things are
worth recording:

1. **The genetic claim could not be verified from our cache.** The GCKD
   exome-metabolomics paper it rests on is PMID:39747595 (Scherer et al. 2025,
   *Nature Genetics*), which is cached here with full text. Neither "FOXRED2"
   nor "bromotryptophan" appears anywhere in that cached text — the gene-metabolite
   associations live in supplementary tables we do not hold. So the strongest
   line of the conjecture is, from here, unverifiable rather than refuted. If
   real, it is an association between rare FOXRED2 variants and a metabolite
   level, which is consistent with ERFAD brominating tryptophan and equally
   consistent with ERFAD being upstream of whatever does.
2. **The sequence does not support a canonical halogenase.** See
   `FOXRED2-bioinformatics/RESULTS.md`. FOXRED2 carries the FAD-binding Rossmann
   motif at residue 37 but has no `WxWxIP`, the motif that distinguishes group-A
   flavin-dependent halogenases (PrnA/RebH type) from the flavin monooxygenases
   they resemble. The miss is absolute: no `WxW` pair occurs anywhere in the
   sequence. Positive controls (RebH, PrnA) were scanned in the same run and both
   returned `WTWKIP`, so the negative is real and not an artefact of the scan.
   This does not exclude the page's own fallback, that ERFAD feeds a separate
   halogenase.

3. **The shared Pfam domain is real but says little.** The conjecture's
   structural anchor is `PF13738`, which FOXRED2 genuinely carries
   (`DR   Pfam; PF13738; Pyr_redox_3; 1.`), as does the bacterial brominase
   DarH. That claim is true. It is also close to uninformative: PF13738
   ("Pyridine nucleotide-disulphide oxidoreductase") is the generic
   FAD/NAD(P)-binding Rossmann family, covering 35,881 proteins across 20,587
   taxa in InterPro, and flavin reductases, monooxygenases and halogenases all
   carry it. Sharing it with a brominase constrains nothing either way.

### Update, 2026-12-19: a characterised animal halogenase in this family

Point 2 above is superseded on its central claim, and the correction matters
more than the original point did.

[PMID:41506867] characterises **OroF** (GenBank `YHI42577.1`, cluster
`PX316405`) from the sponge *Axinella corrugata* as an FAD-dependent pyrrole
dibrominase [source: PMID:41506867 "when OroF was incubated with pyrrole-2-carboxylic acid, FAD, NADPH, and KBr, with or without E. coli flavin reductase SsuE, both mono- and dibromopyrrole-2-carboxylic acid were detected"]. OroF is not a
distant relative. The authors place it in this protein's own family
[source: PMID:41506867 "Instead, OroF belongs to the endoplasmic reticulum flavoprotein associated with degradation- (ERFAD)-like family of FMO proteins, distributed throughout the animal kingdom."] at [source: PMID:41506867 "OroF shares 43% amino acid sequence identity with human ERFAD (NP_001095841.1)"] and an AlphaFold3 TM-score
of 0.85 against it. Both OroF and its paralog `YHI42576.1` carry `PTHR43539` and
`PF13738`, read directly off the GenBank deposit.

**The `WxWxIP` argument is withdrawn.** It tested the group-A (PrnA/RebH)
architecture, and OroF is explicitly not of that type [source: PMID:41506867 "In contrast, OroF shows no structural similarity with known FAD-dependent halogenases and lacks the conserved halide-binding motifs characteristic of this enzyme class, suggesting a novel catalytic mechanism that remains to be elucidated."]. Scanning OroF itself settles it: a demonstrated FAD-dependent
halogenase carries no `WxWxIP` and no `WxW` anywhere, failing the same test
FOXRED2 fails (see `genes/AMPQE/A0A1X7V7N8/A0A1X7V7N8-bioinformatics/RESULTS.md`
for the four-way comparison). So the absence of that motif in FOXRED2 is not
evidence against halogenase activity in this family. The limitation was flagged
generically in this gene's own RESULTS.md; it is now concrete.

Two things cut the other way, and neither was weakened. OroF brominates
**pyrroles**; tryptophan and 6-bromotryptophan appear nowhere in the paper, so
the conjecture's specific claim is still unsupported by any enzymology. And OroF
lacks the C-terminal retention motif that holds FOXRED2 in the ER
[source: PMID:41506867 "However, OroF lacks the canonical KEEL/KDEL motif required for endoplasmic reticulum retention, suggesting possible secretion or divergent subcellular localization."], so the two proteins differ in where they act.

The revised honest summary: the conjecture's homology line is considerably
stronger than this file first recorded, because a 43%-identical relative in the
same family is now a published FAD-dependent halogenase, and the sequence
argument this file used against it does not hold. What remains missing is any
enzymology on FOXRED2 itself and any evidence that the family's halogen
chemistry extends to tryptophan. The `GO:0004497` verdict is unaffected and in
fact better supported: a family whose one characterised reaction is halogenation
cannot carry a propagated monooxygenase assignment. It is still a reason to run
the experiment, not a reason to annotate.

## Curation decisions

- `GO:0036503` ERAD (IMP, IBA) and `GO:0005788` ER lumen (IDA, IEA, IBA) —
  ACCEPT. Well supported, and the IBA node is subfamily-specific with the gene's
  own experimental annotation among its seeds.
- `GO:0050660` FAD binding (IDA, IBA) — ACCEPT. Directly demonstrated.
- `GO:0004497` monooxygenase activity (IBA) — MARK_AS_OVER_ANNOTATED. Propagated
  from the family root at LUCA across 53 subfamilies; never assayed for this
  protein. Not REMOVE: the family is genuinely an FAD-dependent oxidoreductase
  family and the gene does sit inside the seeds' clade, so the row is
  over-reaching rather than false.
- Eight bare `GO:0005515` protein binding rows — REMOVE per the project's
  protein-binding policy. The interactions themselves (SEL1L, OS-9, DNAJC10,
  TXNDC16) are real and well replicated; the term carries no functional
  information. `FOXRED2-goa.tsv` lists ten such rows, not eight. Two
  observations from PMID:19706418 are each recorded twice, once by IntAct and
  once by UniProt: the DNAJC10/ERdj5 interaction (`UniProtKB:Q8IXB1`) and the
  SEL1L interaction (`UniProtKB:Q9UBV2`). The review carries one row per
  observation rather than one per assigner, so it has eight. The two OS-9 rows,
  `UniProtKB:Q13438-1` and `-2`, are not duplicates: they are the two OS-9
  isoforms, both tested in that paper, and both are kept as separate rows.
- No `NEW` molecular function is proposed. Nothing reported for this protein
  identifies a physiological substrate or reaction, and the prodrug-reduction and
  overexpression phenotypes do not meet the bar.

## Attempted independent hypothesis test (no result)

An OpenScientist run was launched to test the halogenation hypothesis
independently, deliberately without being told about OroF or the `WxWxIP` result
so that its read would not be anchored on the analysis above
(`just gene-hypothesis-research openscientist human FOXRED2 --focus-type
free-text --slug fad-halogenase-activity`, job
`eee7fd6f-0970-405c-a18f-09b99d0b4617`). It produced nothing: still at iteration
1 when the client's two-hour wall expired, cancelled, no `result_summary`. The
directory was removed so that a failed attempt is not mistaken for a completed
one. **No statement in this review or in these notes rests on OpenScientist.**

The wall, not the question, is the likely cause: this account's jobs that did
complete took between 1h50m and 5h23m from submission to completion, which the
recipe's two-hour client wall cannot collect, and that wall counts queue time.
A retry belongs on the `scripts/openscientist_attach_job.py submit` path, whose
bound is six hours and which never cancels the job.

## Open questions

- What does ERFAD reduce? Is ERdj5 the physiological acceptor, as PMID:19706418
  hypothesised but did not show?
- Does ERFAD use NADPH, which would be unusual for an ER-luminal protein, and
  which the primary paper could not test?
- Why is the substrate selectivity restricted to SEL1L/Hrd1-dependent substrates?
- Does ERFAD have any role in producing 6-bromotryptophan, and if so, is it the
  halogenating enzyme or a redox partner of one?
