# TAPBP (tapasin, O15533) — curation journal

Working notes for the GO annotation review of human TAPBP. Journal format: appended
as the review progressed. Provenance is given inline as
`[source: PMID:NNNNNN "verbatim quote"]` or `[file:... "quote"]`.

## 0. Provider deep research was unavailable

No `TAPBP-deep-research-<provider>.md` exists in this gene folder and none could be
generated in this container: there is no deep-research provider API key here (a run was
attempted upstream and timed out). This file therefore carries the literature synthesis
that a provider file would normally hold. It is my own synthesis and is deliberately
**not** named `-deep-research-*`, per CLAUDE.md. Everything below rests on the 18 cached
`publications/PMID_*.md` entries, the cached Reactome events, the UniProt flat file
`TAPBP-uniprot.txt` (O15533) and the PANTHER extract `TAPBP-phylo.yaml`. Of the 18 cached
papers, six carry full text (PMID:19119025, PMID:21263072, PMID:22638925, PMID:22810586,
PMID:35948544, PMID:36104323); the other twelve are abstract-only, which constrains how
confidently individual experimental rows can be second-guessed.

> **Correction (2026-12-31): provider deep research was not run, not unavailable.**
>
> The statement above is wrong on its central point and is corrected here rather than quietly
> rewritten, because it is a claim about how this review was produced. A working deep-research
> provider **does** exist in this repository and needs no additional API key:
> `just deep-research-claude-code <organism> <GENE>` (the `deep-research-claude-code` recipe in
> `project.justfile`, which runs `scripts/deep_research_wrapper.py` with the `claude-code` provider
> against the local Claude Code login). The provider is demonstrated by artifact rather than by
> assertion, and by merged artifacts rather than by an unmerged sibling pull request: `main` already
> carries 80 `*-deep-research-claude-code.md` files.
>
> **The accurate statement is that provider deep research was never run for this gene — not that it
> was unavailable.** The distinction matters: as written, the note tells a later curator that the
> tooling was broken, when in fact a documented step of the review workflow was skipped.
>
> **Why it was skipped.** The reviewing session confirmed that no `PERPLEXITY_API_KEY`,
> `FUTUREHOUSE_API_KEY` or `OPENAI_API_KEY` was set and concluded from those absences that no
> provider worked, without ever enumerating the available `just` recipes. That is a clean negative
> obtained from the wrong query — which reads like a finding and is not one, and is the specific
> failure this project's own guidance warns about.
>
> **What is unchanged.** No file was ever fabricated under a `-deep-research-*` provider name, which
> `CLAUDE.md` forbids and which remains correct here. The synthesis in this file is genuinely the
> reviewer's own, assembled from the sources it lists (cached publications, the UniProt flat file, the
> PANTHER extract and, where applicable, cached Reactome entries and live ontology queries), and no
> curation verdict in the review rests on the mistaken availability claim.
>
> **Current state.** The research gap is still open: a later attempt to run the provider for this gene
> was refused by the permission classifier of the session doing the curation, so it has not been
> filled. Backfilling it is a maintainer follow-up, and `CLAUDE.md` asks that missing research be
> generated rather than regenerated over existing output.

## 1. What the protein is

Tapasin is a 448-residue type I single-pass ER membrane glycoprotein: signal peptide
1–20, lumenal domain 21–414, transmembrane helix 415–435, short cytoplasmic tail 436–448
[source: file:human/TAPBP/TAPBP-uniprot.txt "TOPO_DOM 21..414"]. Reactome states the
topology and the function in one sentence
[source: Reactome:R-HSA-983142 "Tapasin is a type I transmembrane protein that interacts directly with TAP and tethers the MHC complex to it."].
The cytoplasmic tail ends `...CKDSKKKAE`, i.e. a di-lysine (KKxx) COPI retrieval motif —
this matters for the retrograde-transport row below, and the motif is stated explicitly in
the literature [source: PMID:22638925 "TMD0TAP1 and TMD0TAP2 lack any known ER retention signal but interact with tapasin, which harbors a di-lysine ER retrieval signal"].
The lumenal part comprises an N-terminal domain plus an Ig-like C1-type domain (292–399);
InterPro assigns the tapasin-specific signature IPR008056 and PANTHER family PTHR23411
(TAPASIN).

UniProt's own functional summary is the compact statement of the core role
[source: file:human/TAPBP/TAPBP-uniprot.txt "Involved in the association of MHC class I with transporter associated with antigen processing (TAP) and in the assembly of MHC class I with peptide (peptide loading)."],
and the subunit note gives the bridging claim explicitly
[source: file:human/TAPBP/TAPBP-uniprot.txt "Obligatory mediator for the interaction between newly assembled MHC class I molecules, calreticulin, PDIA3 and TAP."].

## 2. Core biology, from the cached literature

**Bridge between TAP and MHC I.** Tapasin recruits peptide-receptive MHC I and the
accessory chaperones to the N-terminal membrane extensions (TMD0) of TAP1 and TAP2
[source: PMID:17947644 "Tapasin organizes the peptide-loading complex (PLC) by recruiting peptide-receptive MHC class I (MHC-I) and accessory chaperones to the N-terminal regions of the TAP subunits TAP1 and TAP2."].
Direct co-IP shows each TMD0 binds tapasin autonomously
[source: PMID:22638925 "Importantly, each TMD0 interacts with tapasin, confirming that the TMD0s are correctly folded and form an independent interaction domain for tapasin."],
and cryo-EM of the reconstituted PLC puts tapasin at the centre of the assembly
[source: PMID:35948544 "As major interaction hub, tapasin contacts all other PLC subunits"].
That is an adaptor/bridging activity in the strict sense: two macromolecular partners
held in productive contact.

**Peptide editor / chaperone, not a peptide receptor.** Tapasin stabilises the
peptide-receptive conformation of MHC I and catalyses exchange
[source: PMID:36104323 "During peptide loading and editing, tapasin stabilizes peptide-receptive MHC I heterodimers and catalyzes peptide exchange by accelerating peptide association and dissociation"].
Structurally the mechanism acts *on the MHC groove*, via an editing loop over the F-pocket
[source: PMID:35948544 "A well-resolved loop of tapasin (residues 11–20), henceforth referred to as editing loop, is positioned on top of the F-pocket of the empty MHC I peptide-binding groove"],
[source: PMID:36104323 "The editing loop of tapasin rigidifies upon client recognition and contributes to a widened MHC I F-pocket."].
The 2009 heterodimer structure says the same in functional terms
[source: PMID:19119025 "Further, we identify a conserved surface on tapasin that mediates the recruitment and peptide loading of MHC class I molecules, and we propose that interaction with this surface stabilizes the MHC class I peptide binding groove in an open, peptide-receptive conformation that facilitates peptide binding."].
Note what that sentence does **and does not** say: the surface facilitates peptide binding
*by MHC I*. Nothing in the cached corpus demonstrates tapasin binding free peptide itself —
see §4 on `GO:0042605`.

**Functional unit is the tapasin–ERp57 conjugate.** Tapasin is disulfide-linked to PDIA3
(ERp57) through Cys95 of the mature protein (Cys115 in the precursor numbering UniProt uses)
[source: PMID:19119025 "Within the PLC, Cys57, the N-terminal residue in the catalytic motif of the ERp57 a domain, forms a disulfide bond with Cys95 of tapasin"],
and the conjugate, not tapasin alone, is active
[source: PMID:17603487 "although recombinant tapasin was ineffective in recruiting MHC class I molecules and facilitating peptide binding, recombinant tapasin-ERp57 conjugates accomplished both of those functions"],
[source: PMID:19119025 "Furthermore, the tapasin/ERp57 heterodimer, but not monomeric tapasin, supports PLC assembly, the stabilization of empty MHC class I molecules, and peptide editing in vitro"].
UniProt records the same [source: file:human/TAPBP/TAPBP-uniprot.txt "Heterodimer with PDIA3; disulfide-linked."].

**Tapasin stabilises TAP itself.** Independent of the MHC-I-facing role, tapasin
thermostabilises the TAP1–TAP2 transporter and raises its steady-state level
[source: PMID:12213826 "However, at near physiological temperatures, both tapasin and nucleotides stabilize the peptide binding site of TAP1.TAP2 complexes against inactivation, and enhanced thermostability of both TAP subunits is observed in the presence of tapasin."],
[source: PMID:12213826 "The enhanced structural stability of TAP1.TAP2 complexes in the presence of tapasin might explain the observations that tapasin increases TAP protein expression levels in mammalian cells."],
and the later literature treats this as settled
[source: PMID:21263072 "Tapasin stabilizes TAP and increases peptide transport by TAP"].
Loss of tapasin reduces peptide binding to TAP
[source: PMID:10636848 "The binding of peptides to TAP in tapasin mutant 721.220 cells was significantly diminished in comparison with 721.221 cells."],
reversibly [source: PMID:10636848 "After transfection of tapasin cDNA into 721.220 cells, efficient peptide-TAP interaction was restored."].

**Non-classical (class Ib) clients.** Tapasin is required for high-affinity peptide
loading of HLA-G, an MHC class Ib molecule
[source: PMID:12582157 "HLA-G, an MHC class Ib molecule that binds a more restricted set of peptides than class Ia molecules"],
[source: PMID:12582157 "In the absence of tapasin, HLA-G molecules cannot bind high affinity peptides, and an abundant supply of peptides cannot overcome the tapasin requirement for high affinity peptide loading."].
UniProt adds MR1, another non-classical client
[source: file:human/TAPBP/TAPBP-uniprot.txt "providing for stable MR1 pools ready for metabolite antigen processing"].
So the `GO:0002398 MHC class Ib protein complex assembly` row is not over-specific: GO's
definitions of `GO:0002474`/`GO:0002502` restrict "class I" to *classical* molecules
("Class I here refers to classical class I molecules"), which makes the Ib term a genuinely
distinct, separately-supported claim rather than a redundant one.

**Disease.** Biallelic TAPBP loss causes MHC class I deficiency 3, i.e. the organism-level
confirmation of the pathway role (UniProt DISEASE, from PubMed:12149238).

## 3. Phylogeny (read before judging the four IBA rows)

`TAPBP-phylo.yaml` (PANTHER 19.0, family PTHR23411 TAPASIN, 299 leaves) puts all four IBA
rows at one PAINT node, PTN008387945, a speciation node at Euteleostomi with 31 leaves in
19 species and two subfamilies (`PTHR23411:SF22` TAPASIN and `PTHR23411:SF18`
TAPASIN-RELATED PROTEIN). Human TAPBP sits in SF22, 11 steps below the node across two
duplications. `just paint-losses human TAPBP` reports **no IRD or IKR loss** on this
lineage, so none of the four rows is withdrawn by a newer PAINT decision.

Seed structure, row by row:

- `GO:0002502` — seeds O15533 (TAPBP itself) and Q9BX59 (TAPBPL, the *paralog*).
  Self-seeding; `target_in_seed_clade: true`. Sound, and anyway backed by two IDA rows.
- `GO:0042824` — seeds RGD:3819 (rat Tapbp, a true ortholog) and O15533 itself. Sound;
  three IDA rows and a NAS besides.
- `GO:0062061` — sole seed is O15533 itself. Per CLAUDE.md this is the *expected* marker
  that experimental grounding exists on the target, never circularity. Sound; an IDA row
  besides.
- `GO:0023024` — the one row whose seeding is weak: the sole seed is the paralog
  Q9BX59 (TAPBPL) and `target_in_seed_clade` is **false**
  [source: file:human/TAPBP/TAPBP-phylo.yaml "The single seed leaf PTN002511797 is 9 steps below the PAINT node. By the tree the seed is a paralog of TAPBP."].
  But the *claim* — tapasin binds the MHC class I complex — is independently established on
  human material (see §2, plus the `GO:0042288` TAS row and the MHC-I–tapasin–ERp57 crystal
  structure), so the right verdict is ACCEPT-with-a-caveat, not a removal. Per the
  skill manual, a true claim is not overruled because its IBA seeding happens to be
  paralogous; the weakness is a note for PAINT, not grounds for deleting a well-supported
  function. I recorded the observation in the row's `reason` rather than as a source defect,
  because the propagated claim is correct for this gene.

Identity check in the family alignment: Q9BX59 (TAPBPL) is at tree distance 2.453 from
TAPBP across one duplication — distant enough that the propagation would be questionable
if the term were not separately supported, which it is.

## 4. The hard calls

### `GO:0010468 regulation of gene expression` (IMP, PMID:18802093) → MODIFY to `GO:0061635`

The cited paper is about the varicellovirus UL49.5 protein blocking TAP; tapasin appears in
it as a PLC component that turns out to be *dispensable* for that inhibition
[source: PMID:18802093 "Inhibition of TAP by UL49.5 appeared to be independent of the presence of other peptide-loading complex components, including tapasin."].
Nothing about tapasin regulating transcription or translation of any gene is in it, and
tapasin has no activity of that kind anywhere in the corpus. What *is* real, and what is
annotated from the same PMID as `GO:0061635 regulation of protein complex stability` (IDA),
is that tapasin controls the stability and abundance of the TAP1–TAP2 complex (§2,
PMID:12213826, PMID:21263072). The phrase "tapasin increases TAP protein expression levels"
is almost certainly what led to the gene-expression term, but the mechanism is
post-translational stabilisation, not gene expression. So the essence is sound and the term
is wrong: MODIFY to `GO:0061635`, which the gene already carries. (A lateral correction, not
a refinement — `GO:0061635` is not a descendant of `GO:0010468`.)

### `GO:0006890 retrograde vesicle-mediated transport, Golgi to ER` (NAS, PMID:11884415) → MARK_AS_OVER_ANNOTATED

This is the cargo-versus-participant question. The source paper reports that tapasin binds
COPI coatomer [source: PMID:11884415 "We show that tapasin interacts with beta- and gamma-subunits of COPI coatomer."]
and proposes a cargo-receptor model
[source: PMID:11884415 "The COPI subunit-associated tapasin also interacts with MHC class I molecules suggesting that tapasin acts as the cargo receptor for packing MHC class I molecules as cargo proteins into COPI-coated vesicles."].
Taken at face value that would be participation. Three things argue the other way:

1. The mechanistic basis of tapasin's COPI association is its own C-terminal di-lysine
   retrieval motif [source: PMID:22638925 "interact with tapasin, which harbors a di-lysine ER retrieval signal"] — the
   signal that makes a membrane protein COPI **cargo**. Being retrieved, and bringing a bound
   client along, is being transported, not transporting.
2. The transport steps themselves (coat recruitment, budding, tethering, fusion) are
   executed by ARF1/COPI and the tethering and SNARE machinery; tapasin catalyses none of
   them and contributes neither structure nor cofactor activity that a step depends on.
   This is the CLAUDE.md participation test, and being cargo is its textbook negative case.
3. The evidence code is NAS — a non-traceable author statement, not an experimental
   assertion a curator grounded in an assay — and the cargo-receptor model is a single-group
   proposal that the later structural and reconstitution literature on tapasin (PMID:17603487,
   PMID:19119025, PMID:35948544, PMID:36104323) does not build on.

**Revised after a comparator check: `MARK_AS_OVER_ANNOTATED`, not `REMOVE`.** The three
points above were first read as defeating the `involved_in` relation outright. They do not,
and the thing that settled it is the comparator check CLAUDE.md asks for, run with a positive
control first: `GO:0006890` returns 105,652 annotations, so the query answers, and LMAN1 —
the canonical ER-to-Golgi cargo receptor — carries `GO:0006888` ER-to-Golgi vesicle-mediated
transport by IBA, IDA **and** NAS. GO does annotate cargo receptors into vesicle-transport
processes, so the absence this review assumed is not there to be claimed.

What that changes is the reading of tapasin's role. It is **both** things at once: COPI cargo
by virtue of its own KKxx motif (point 1, which stands), and a retrieval receptor carrying
MHC class I as its client — and in the second role it does some of the work on another
entity's behalf, which is the scaffold/cofactor-shaped exception CLAUDE.md carves out
(thyroglobulin, fibrinogen) rather than the angiotensinogen case. A term that is right about
one role and wrong about the other is "not entirely wrong", which is what
`MARK_AS_OVER_ANNOTATED` is for.

Point 3 also cuts the other way on reflection: because the evidence code is NAS, the authors'
statement *is* the annotation, so removing the row overrules their own framing on a paper
whose full text I have not read — exactly the move CLAUDE.md cautions against. It is still
not `ACCEPT`, because ARF1/COPI and the tethering and SNARE machinery perform the transport
steps and tapasin performs none of them (point 2). The interaction and the retrieval motif are
not disputed, and the `suggested_questions` entry stays, since the underlying convention is
still a maintainer's to set.

### `GO:0042605 peptide antigen binding` (IEA GO_REF:0000120 from mouse Tapbp; TAS PMID:12788224) → UNDECIDED (both rows)

Tapasin's documented activity is on the *MHC groove*, not on free peptide: the editing loop
sits over the F-pocket and widens it (§2), and the recognised surface "facilitates peptide
binding" by MHC I rather than by tapasin [PMID:19119025, quoted above]. No cached paper
reports direct binding of a peptide antigen by tapasin, and no structure in the corpus shows
a peptide in a tapasin site. On the other hand the two rows are an unvetted cross-species
projection and a review TAS whose full text is not cached, so I cannot read what the authors
actually asserted. That is precisely the standing `UNDECIDED` case: not demonstrably wrong,
not supportable from anything I can quote. Flagged as a maintainer decision and paired with
a suggested experiment (direct peptide-binding assay on tapasin ectodomain in the absence of
MHC I).

### `GO:0006457 protein folding` (IEA GO_REF:0000108, inferred from the MF `GO:0044183`) → KEEP_AS_NON_CORE

A logical inter-ontology inference from the IDA molecular function `protein folding
chaperone` (PMID:36104323). The claim is true in the broad sense — tapasin assists the
maturation of MHC I — but the inference cannot resolve *which* folding process, and no
accepted term in this review entails it (the candidate `chaperone-mediated protein folding`,
`GO:0061077`, is **obsolete**; checked against the GO snapshot, not asserted from memory).
It is therefore as precise as its own evidence allows and peripheral to the informative,
MHC-I-specific claims: keep, non-core. Not `TOO_GENERAL`, because nothing kept here entails it.

### Protein binding (`GO:0005515`, 13 rows)

Policy applied row by row. Seven rows whose WITH/FROM names TAP1 (Q03518) or TAP2 (Q03519)
MODIFY to the informative terms the gene already carries, `GO:0046978 TAP1 binding` and
`GO:0046979 TAP2 binding` — both independently established by IDA
[source: PMID:22638925 "For both TMD0s, co-precipitation of tapasin was observed."] and by
UniProt's IntAct-backed interaction records (13 experiments for TAP1, 8 for TAP2). Six rows
whose partner is a viral immunoevasin — bovine herpesvirus 1 UL49.5/gN (Q77CE4, four rows)
and EBV BNLF2a (P0C739, two rows, one of them from a systematic virus-host interactome screen
[source: PMID:22810586 "by systematically examining host interactome and transcriptome network perturbations caused by DNA tumour virus proteins"])
— are REMOVEd as uninformative: the interactions are real and stay recorded in UniProt/IntAct,
but no evidence-backed informative MF follows from them, and in both viral systems the
published mechanism targets TAP directly with tapasin dispensable
[source: PMID:18802093 "Inhibition of TAP by UL49.5 appeared to be independent of the presence of other peptide-loading complex components, including tapasin."],
[source: PMID:19201886 "For interactions of BNLF2a with the HLA class I peptide-loading complex, the presence of TAP2 is essential, whereas tapasin is dispensible."].
Removal never means the interaction is false, and `MARK_AS_OVER_ANNOTATED` is excluded for
`GO:0005515` by name.

**Correction (2026-12-29): GOA has 61 rows, not 57.** The first pass left out four rows that repeat a
term, evidence code, reference and WITH/FROM already reviewed: AgBase's copies of three IntAct
`GO:0005515` rows (PMID:15793001 with Q77CE4; PMID:18802093 with Q03518 and with Q77CE4) and the
second of UniProt's two `GO:0060090` IDA rows from PMID:17947644. Each now has its own row with its
twin's action (two `MODIFY`, two `REMOVE`).

### Cross-species WITH/FROM on the TAP1/TAP2 IPI rows

`GO:0046978`/`GO:0046979` IPI rows from PMID:12047747 cite **rat** TAP1/TAP2 (P36370/P36372)
as the partners of human tapasin — the paper expressed rat subunits in the human TAP-deficient
T2 line [source: PMID:12047747 "Immunoprecipitation of rat TAP1 and TAP2 expressed individually in the human TAP-deficient cell line, T2, revealed that both bound the endogenously expressed HLA-A2 and -B51 class I molecules."].
The claims are correct and independently supported by the human IDA rows, so ACCEPT; the
cross-species WITH/FROM is noted in `reason` and deliberately **not** raised as a source
defect, since reconstitution in a human cell line is a normal design, not a curation error.

### Locations

ER membrane is the functional location (IDA PMID:11884415; UniProt topology; and the PLC
acts there [source: PMID:36104323 "As the major MHC I editor, tapasin fulfils its function predominantly as part of the peptide-loading complex (PLC) in conjunction with the oxidoreductase ERp57 and the lectin-like chaperone calreticulin in the ER"]).
The `GO:0005783` root-organelle IC row is informative and stays as-is per the organelle policy
(never `TOO_GENERAL`, never MODIFYed to a sub-compartment). The four Reactome `GO:0098553
lumenal side of ER membrane` rows match the type I topology exactly and are accepted. Golgi
membrane (IDA) and the three ERGIC-membrane Reactome rows reflect the KKxx retrieval cycle —
real but peripheral, kept as non-core. `GO:0030670 phagocytic vesicle membrane` is the
cross-presentation context: Reactome models SEC22B-dependent delivery of PLC components to
phagosomes in dendritic cells
[source: Reactome:R-HSA-8863914 "In DCs subset of ER proteins including MHC-I peptide loading complex (PLC) and transporter associated with antigen processing (TAP) transit to phagosomes via the intermediate compartment ER-Golgi intermediate compartment (ERGIC)"],
a documented, cell-type-restricted location — kept as non-core rather than accepted or removed.
Generic `GO:0016020 membrane` (InterPro IEA) is `TOO_GENERAL` beside the accepted ER membrane
rows, per the maintainer ruling that names `membrane` as the example of that action.

## 5. What I did not do

- No deep-research provider file was created, and nothing I wrote is named `-deep-research-*`.
  (The parenthesis here originally read `none is possible here`; see the correction in section 0
  — the `claude-code` provider was available and was never run, so the research was skipped
  rather than impossible.)
- No source defects were recorded. The two candidates I considered — the paralog-only seeding
  of the `GO:0023024` IBA, and the cross-species WITH/FROM on the PMID:12047747 IPI rows — both
  fail the depth test in CLAUDE.md: the propagated claim is true for this gene, and the
  cross-species design is normal practice. Both are recorded as prose in `reason` instead.
- No `NEW` rows. The existing 61 rows already cover the adaptor activity, the chaperone/editor
  activity, both complexes, both TAP subunits, the class Ia and class Ib processes and the
  locations; the participation and comparator tests gave me nothing extra that is not already
  entailed.
