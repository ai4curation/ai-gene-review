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
one primary paper [PMID:19706418 "In this study, we characterize ERFAD (ER
flavoprotein associated with degradation), an ER luminal flavoprotein that
functions in ERAD."]. Knockdown delays degradation of a model substrate
[PMID:19706418 "Upon knockdown of ERFAD, the degradation of the ERAD model
substrate ribophorin 332 is delayed, and the overall level of polyubiquitinated
cellular proteins is decreased."]. The effect is substrate-selective: it applies
to the SEL1L/Hrd1-dependent substrate RI332 but not to the Hrd1-independent
substrate TCRα [PMID:19706418 "Conversely, we observed no effect of ERFAD
knockdown on the degradation of the Hrd1-independent ERAD substrate TCRα"].

**FAD is bound.** [PMID:19706418 "Our studies show that ERFAD is a
flavoprotein."] UniProt records the cofactor with experimental evidence
(`COFACTOR: Name=FAD` with `ECO:0000269|PubMed:19706418`).

**Partners.** SEL1L, OS-9 and ERdj5/DNAJC10 [PMID:19706418 "We also identify the
ERAD components SEL1L, OS-9 and ERdj5, a known reductase of ERAD substrates, as
interaction partners of ERFAD."], and the PDI-family protein ERp90/TXNDC16
[PMID:21359175 "Importantly, we show that ERp90 co-immunoprecipitates with
ERFAD, a flavoprotein involved in ER-associated degradation (ERAD), through what
is most likely a direct interaction."]. SEL1L recurs in three large-scale
interactome studies (PMID:22119785, PMID:28514442, PMID:33961781), so the
interaction is well replicated. The first of those also replicates the ERp90
interaction, in the same cluster [PMID:22119785 "In addition to confirming the
ERFAD-SEL1L interaction30, cluster 5D validated the recently reported
interaction of ERFAD with TXD16/ERp9024, reinforcing the connection between ERAD
and oxidative protein folding/unfolding."], so two of the four recorded partners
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
determine its redox chemistry [PMID:19706418 "Despite considerable effort, we
were unable to purify sufficient amounts of the protein to reliably determine
whether it is capable of using NADPH."] and were explicit that the reductase
role is a hypothesis, not a result [PMID:19706418 "Although we do not have
direct evidence that ERFAD is a reductase for ERdj5, this will be an obvious
working hypothesis to guide future experiments."]. UniProt's FUNCTION line is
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
  activation of hypoxia-targeted nitro prodrugs in cells [PMID:24632291 "Forced
  expression of FOXRED2 increased SN29428 activation and cytotoxicity in hypoxic
  HEK293 cells"]. The authors note this was a new role for the protein
  [PMID:24632291 "one of which (FOXRED2) has not previously been implicated in
  xenobiotic metabolism"]. This shows the protein can act as a one-electron
  flavoreductase, but on synthetic compounds in an overexpression assay — not a
  physiological substrate.
- **Proteasome inhibition on overexpression.** [PMID:20972601 "Over-expression of
  FOXRED2 inhibits proteasome activity in the microsomal fractions containing ER
  and interferes with proteasome assembly"]. An overexpression phenotype in an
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
[PMID:12118011 "we found that the purified endogenous ligand was a peptide with
29 amino acid residues and that it was uniquely modified with bromine. We
subsequently determined that the C-6 position of the indole moiety in the
N-terminal Trp was brominated."], and no mammalian enzyme has ever been shown to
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

The honest summary: the conjecture names a real and interesting gap — what this
flavoprotein actually does — and proposes a specific answer that the protein's
own sequence does not support in its canonical form. It is a reason to run the
experiment, not a reason to annotate.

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

## Open questions

- What does ERFAD reduce? Is ERdj5 the physiological acceptor, as PMID:19706418
  hypothesised but did not show?
- Does ERFAD use NADPH, which would be unusual for an ER-luminal protein, and
  which the primary paper could not test?
- Why is the substrate selectivity restricted to SEL1L/Hrd1-dependent substrates?
- Does ERFAD have any role in producing 6-bromotryptophan, and if so, is it the
  halogenating enzyme or a redox partner of one?
