# EGD1 notes

## Re-review, 2026-12-25

First notes file for this gene, written during the PANTHER PTHR10351 family re-review
(human BTF3, human BTF3L4, yeast EGD1, yeast BTT1). The review existed but had no
history record, which is why it was selected.

### Changes to annotation actions

- **Five `GO:0005515` rows: `MARK_AS_OVER_ANNOTATED` to `REMOVE`.** The protein-binding
  policy excludes that action for this term by name. Each reason now says that removal
  judges the term rather than the experiment. The partners are recorded per row in
  `supporting_entities`; four of the six distinct partners are EGD2, the alpha subunit,
  whose association is the central fact about EGD1 and is far better expressed by the
  NAC-complex rows. PMID:27107014's MEOX2 and PKNOX1 pairings are from a deliberate
  cross-kingdom screen and UniProt marks them `Xeno`, so they are not yeast cellular
  interactions at all.

- **Two `GO:0005737` cytoplasm rows: `ACCEPT` to `TOO_GENERAL`.** `projects/CYTOPLASM.md`
  forbids accepting cytoplasm in a eukaryote. The review asserts `GO:0005829` cytosol with
  `is_active_in` (which entails `located_in`) and `GO:0005854` NAC membership. Neither row
  is `MODIFY`: the IEA row is a vocabulary mapping and the IDA row localised NAC to
  cytoplasmic ribosomes rather than resolving a soluble cytosolic pool.

- **`GO:0015031` protein transport: `ACCEPT` to `KEEP_AS_NON_CORE`.** The old reason
  argued the term was less precise than the cotranslational targeting term already
  present, while the action accepted it as core — the one combination CLAUDE.md names as
  forbidden. The obvious fix, `TOO_GENERAL`, turns out to be wrong too, and the
  validator caught it: `GO:0006613` is *not* a descendant of `GO:0015031`. Its ancestry
  runs `GO:0006612` protein targeting to membrane, `GO:0006605` protein targeting,
  `GO:0045184` establishment of protein localization — protein targeting and protein
  transport are siblings under establishment of protein localization, not parent and
  child. So no asserted term entails this row, and since the row's own evidence is a
  mapping from the UniProt keyword KW-0653 it cannot support the deeper term either.
  `KEEP_AS_NON_CORE` is what is left, and the reason now records the hierarchy check.

- **`GO:0006613` rows (ARBA IEA and IGI): already `KEEP_AS_NON_CORE`, reasons
  strengthened.** The in vitro result (PMID:10518932) is solid; the in vivo picture is
  not — PMID:10219998 reports that "the lack of NAC does not cause secretion of
  signal-less invertase in yeast", and PMID:26618777 found no aberrant translocation
  phenotype. The companion BTT1 review previously accepted the same rows as core; both
  genes now agree.

- **`GO:0051082` unfolded protein binding: `MODIFY` to `GO:0044183` kept.** The source
  term is obsolete (the GO snapshot carries it as "obsolete unfolded protein binding").
  `GO:0044183 protein folding chaperone` is the replacement the unfolded-protein-binding
  audit recorded for the NAC class, for both EGD1 and EGD2
  (`projects/UNFOLDED_PROTEIN_BINDING.md`, human gene checklist). Kept for consistency
  with that decision and with the paralog. Note that the IMP's source, PMID:9482879, is
  about mitochondrial targeting rather than folding; its own proposal, that NAC "provides
  a ribosomal environment for nascent mitochondrial targeting sequences to achieve
  secondary structure", is the chaperone reading the replacement expresses.

- **`NEW GO:0043022` ribosome binding.** Added. PMID:16316984 (Wegrzyn et al. 2006,
  fetched for this re-review) identified the conserved RRK(X)nKK motif in beta-NAC and
  showed it is required for the whole complex to attach to ribosomes; EGD1 carries it at
  R24-R25-K26 (checked against the sequence), with the ubiquitination lysines K29/K30
  immediately after it [source: PMID:19087962 "for the beta-subunit of NAC (Egd1p), mutation of K29 and K30 was"]. UniProt states the dependency outright: "NAC associates
  with ribosomes via EGD1 or BTT1, and with the CCR4-NOT complex." PMID:26618777 shows
  the RRK/AAA variant loses NAC's aggregation-suppressing activity. The beta subunit does
  this binding itself, so the MF belongs on the gene.

- **`GO:0000423` mitophagy and `GO:0016236` macroautophagy: `KEEP_AS_NON_CORE` kept.**
  The mitophagy phenotype is strong and EGD1-specific (PMID:38177147). The
  `acts_upstream_of_or_within` qualifier is the honest one — what is shown is that EGD1 is
  required for efficient mitophagy, not that it carries out a step of it.

### Fabricated Falcon quotes corrected

Two `supporting_text` values cited `EGD1-deep-research-falcon.md` with paraphrases
("Falcon literature synthesis supports EGD1 as beta-NAC in ...") rather than the file's
own words. Both were listed in `conf/local_quote_baseline.yaml` and so only warned. They
are replaced with a verbatim quotation ("NAC is a conserved ribosome-associated factor
that binds near the polypeptide tunnel exit and contacts nascent chains very early during
translation."), and the substantive claims are now cited to primary papers instead. The
file itself is untouched. The corresponding baseline entries are now stale; pruning them
needs a `conf/**` change, which is out of scope for this content PR.

### Not proposed

A mitochondrial protein-targeting process term. PMID:9482879 is titled "The yeast nascent
polypeptide-associated complex initiates protein targeting to mitochondria in vivo" and
UniProt says NAC "promotes mitochondrial protein import by enhancing productive ribosome
interactions with the outer mitochondrial membrane", so the temptation is real. Two
reasons not to: `GO:0006613`, already annotated, explicitly covers mitochondrial import in
its own definition ("as does the import of some proteins into mitochondria"), so a
mitochondrial targeting term would be an ancestor-or-descendant duplicate of an existing
claim; and it is not established that EGD1 performs a step of import rather than
positioning the ribosome so that another machinery can. Raised as the first
`suggested_questions` entry instead.

### Source defects

None recorded. The record's hedged transcription sentence ("EGD1 may act as a
transcription factor that exert a negative effect on the expression of several genes that
are transcribed by RNA polymerase II. Can enhance DNA binding of the GAL4 protein
activator.") carries its own references, `ECO:0000269` with PubMed:10219998, 10512867 and
16926149, unlike the equivalent sentence on human BTF3, where the only evidence tag is a
NAC paper that never mentions transcription. That one is recorded as an
`OUTDATED_STATEMENT` defect on the BTF3 review.

### Review response, 2026-12-26

The automated reviewer on PR #9817 challenged the `GO:0051082` replacement, and the
challenge holds. `GO:0044183` protein folding chaperone is the *foldase* term:
`projects/UNFOLDED_PROTEIN_BINDING.md` defines it as "Actively assists protein folding
through iterative binding/release cycles", ATP yes, with GroEL/ES and TRiC/CCT as the
examples. NAC has no ATPase and no binding-and-release cycle, and the evidence cited in
this very review is shielding and aggregation prevention — UniProt's "protecting the
emerging polypeptides from interaction with other cytoplasmic proteins", Ott et al.'s
aggregation of newly synthesized proteins in `nacΔssbΔ` cells — not refolding.

The defence offered in the first pass was the audit's own gene checklist, which records
`MODIFY → GO:0044183` for EGD1 and EGD2 under "NAC complex". That precedent is real but
weaker than it looked: the same page marks the older `GO:0044183` sibling decisions as
needing re-review (groups 12 and 13), and a re-review PR is exactly the occasion to act on
that. `GO:0140309` is not the answer either, since it requires escort to an acceptor or
destination and NAC escorts nothing.

So the `MODIFY` replacement is now `{id: NTR, label: holdase chaperone activity}`, with a
matching top-level `proposed_new_terms` entry using the wording already shared by 22 other
reviews in the corpus so the requests merge. `contributes_to_molecular_function:
GO:0044183` is dropped from `core_functions`, and a second `core_functions` entry carries
`proposed_molecular_function: holdase chaperone activity`.

One honest difference from the crystallin-type holdases already requesting this term is
recorded in the justification: NAC's client is a nascent chain and its shielding also gates
which targeting factor reaches that chain, so if GO would rather create a distinct
nascent-chain term than fold NAC into a general holdase class, that would serve equally
well. `qualifier: enables` added to the `NEW GO:0043022` row.

This change means `projects/UNFOLDED_PROTEIN_BINDING.md` now disagrees with this review.
That is a status-page edit and belongs in a separate PR, per the shared-files rule.
