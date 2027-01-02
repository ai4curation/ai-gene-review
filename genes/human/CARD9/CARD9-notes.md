# CARD9 (human, UniProtKB:Q9H257) — curation notes

Reviewer journal for the GO annotation review on branch `claude/innate-immunity-sensors`
(PR #10073). 145 seeded GOA rows adjudicated, 2 `NEW` rows added, 147 rows in total.
This file records how decisions were reached; the decisions themselves live in each row's
`review.reason` in `CARD9-ai-review.yaml`.

## 1. What the gene is, in one paragraph

CARD9 is the myeloid CARD adaptor that converts SYK-dependent C-type lectin receptor
engagement into NF-kappaB and MAPK output. It catalyses nothing. Its own activities are
regulated self-association and CARD-CARD recruitment of BCL10:

- At rest it is a soluble homodimer whose CARD packs against the adjacent linker and
  coiled-coil regions
  [source: file:human/CARD9/CARD9-uniprot.txt "Maintained in an autoinhibited state via homodimerization in which the CARD domain forms an extensive interaction with the adjacent linker and coiled-coil regions"]
  (from CC:ACTIVITY REGULATION).
- PKC-delta phosphorylates Thr231 and TRIM62 ubiquitinates Lys125; both break that
  interface
  [source: PMID:22265677 "Here we demonstrated that protein kinase C-δ (PKCδ) was activated upon Dectin-1-Syk signaling, mediated phosphorylation of Card9 at Thr231, and was responsible for Card9-Bcl10 complex assembly and canonical NF-κB control."]
  [source: PMID:26488816 "We show that TRIM62 ubiquitinates CARD9 at K125 and demonstrate that a CARD9 mutation at this residue (K125R) abrogates CLR-induced CARD9-mediated cytokine production."].
- The freed CARD polymerises and templates BCL10 [source: PMID:31296852 "From this structural insight, we then define the distinct structural mechanisms of activation in CARD9 and CARD11 and demonstrate that, upon activation, both proteins form helical templates that directly nucleate Bcl10 polymerization."].

## 2. Which entity performs the step — the organising question

For an adaptor this is the question that decides most of the file, so it was asked of
every row that asserts a kinase activity, NF-kappaB activation, cytokine production or an
immune-response process.

| Step | Performed by | What CARD9 gets |
|---|---|---|
| Glycan recognition | CLEC7A / CLEC6A / CLEC4E / CLEC4D | nothing |
| ITAM phosphorylation, SYK activation | SRC-family kinases, SYK | nothing |
| Thr231 phosphorylation of CARD9 | PKC-delta (CARD9 is the **substrate**) | nothing — `GO:0004672` and relatives are absent from GOA and were not proposed |
| Lys125 K27-ubiquitination of CARD9 | TRIM62 (CARD9 is the **substrate**) | nothing |
| CARD oligomerisation, BCL10 templating | **CARD9 itself** | `GO:0042803`, `GO:0051260`, `GO:0050700` — ACCEPT, and all three in `core_functions` |
| MALT1 protease activity, TRAF6 K63 chains | MALT1, TRAF6 | nothing |
| IkB phosphorylation | IKK complex | `GO:0043123` *positive regulation of* — ACCEPT |
| p38 / JNK phosphorylation | TAK1 tier | `GO:0032874`, `GO:0046330` *positive regulation of* — ACCEPT |
| Cytokine/chemokine transcription | NF-kappaB, AP-1 | the five *positive regulation of X production* terms — KEEP_AS_NON_CORE |

The useful consequence: every "positive regulation of" term on this gene survives, because
regulation is exactly the relation a scaffold has to a step a partner catalyses, while no
catalytic term exists on the gene and none was invented.

### Comparison with the landed RIPK2 review

RIPK2 is the closest precedent in the corpus — the other CARD-filament adaptor whose
essential role is scaffolding rather than catalysis — and this review follows it on the
central points and diverges on two, deliberately.

Followed:
- `GO:0035591 signaling adaptor activity` as the first core function, with the explicit
  statement that the essential role is scaffolding, not catalysis.
- `GO:0050700 CARD domain binding` as a second, separate core function for the
  recruitment module, with `GO:0051260 protein homooligomerization` under
  `directly_involved_in`.
- Bare `GO:0005515` rows removed with the partner named in each reason, and upgraded only
  where a dedicated study supports a specific term.

Diverged, with reasons given in the rows:
1. **No third "ubiquitinated scaffold" core function.** RIPK2 has one, built on
   `GO:0031625 ubiquitin protein ligase binding`, because XIAP's BIR2 contact was mapped
   in a dedicated study. CARD9's equivalent E3 is TRIM62, which is *not* among its
   GO:0005515 partners at all (the record's TRIM entries are TRIM23, TRIM29, TRIM42 and
   TRIM54, all yeast-two-hybrid-only), so there is no row to upgrade and no evidence-backed
   way to assert ligase binding. The third core function here is regulated self-association
   (`GO:0042803`) instead, which is what the structural work actually establishes.
2. **`GO:0005886 plasma membrane` is not a core location.** RIPK2's review names it
   alongside cytosol. For CARD9 the only membrane evidence is Reactome's compartment
   assignment plus an overexpressed tagged protein at forming phagosomes in mouse
   macrophages, so the thirteen Reactome rows are kept as non-core and
   `core_functions.locations` names cytosol alone.
3. **Cytoplasm.** RIPK2 ACCEPTs its `GO:0005737` rows. The cytoplasm policy forbids that in
   a eukaryote, so all four CARD9 cytoplasm rows are TOO_GENERAL (see §5). The landed NOD2
   review in the same PR is the precedent followed here.

## 3. IBA rows and the CARD11 hazard

`CARD9-phylo.yaml` was read in full before any IBA verdict, and `just paint-losses human
CARD9` reports "No IRD or IKR loss on this gene's lineage".

Six IBA rows, at two nodes:

- **PTN002684610** (Euteleostomi speciation, 19 leaves, **one subfamily — PTHR14559:SF3,
  CARD9 only**): `GO:0032449 CBM complex`. The best-placed row on the gene. CARD9 is itself
  a seed, the only other seed is mouse Card9
  [source: file:human/CARD9/CARD9-phylo.yaml "By the tree the other seed is a one-to-one ortholog of CARD9"],
  and the seeds sit in one branch below the node with CARD9 inside it.
  ACCEPT.
- **PTN000377501** (duplication after Bilateria, 74 leaves, **five subfamilies**):
  `GO:0007165`, `GO:0005737`, `GO:0035591`, `GO:0043123`, `GO:0050776`. This is the
  paralogue-leakage node. Its `top_subfamilies` list includes
  `- {id: 'PTHR14559:SF4', leaves: 20, name: CASPASE RECRUITMENT DOMAIN-CONTAINING PROTEIN 11}`,
  and for four of the five rows the seeds include human CARD11 (Q9BXL7) and/or mouse Card11
  (Q8CIS0), paralogues at 39% identity over 30% of the seed, sitting in a different branch
  below the node
  [source: file:human/CARD9/CARD9-phylo.yaml "none of the other seeds shares CARD9's own branch below it (PTN002684610)"].

**No CARD11-derived defect was realised.** The hazard was looked for in the specific shape
the brief names — a T-cell-receptor or B-cell-receptor signalling term, or any
lymphocyte-restricted claim, propagated from the CARD11 seeds. There is none in the 145
rows: GOA carries no `GO:0050852`, no `GO:0050853` and no antigen-receptor term for CARD9.
The five terms actually asserted at that node (signal transduction, cytoplasm, adaptor
activity, positive regulation of canonical NF-kappaB, regulation of immune response) are
true of all four paralogues, so the deep placement costs granularity, not correctness.
That is why four of the five are judged TOO_GENERAL on term granularity (never on the
propagation) and `GO:0035591` and `GO:0043123` are ACCEPTed.

The literature confirms the division of labour directly, and both sentences are quoted in
the `GO:0043123` IBA row so the adverse tree facts are answered rather than stepped around:
[source: PMID:16862125 "Yet, Card9 is dispensable for antigen receptor signalling that uses Carma1 as a link to Bcl10-Malt1."] and [source: PMID:17486093 "although Card11-/- lymphocytes were defective in antigen receptor-mediated activation, Card9-/- lymphocytes were not"]. Note
also that Reactome states the analogy explicitly
[source: Reactome:R-HSA-5607740 "CARD9 is analogous to CARD-containing MAGUK protein 1 (CARMA1), which mediates T-cell receptor (TCR) activation of NF-kB in lymphocytes"]
— which is the right framing: analogous, not
interchangeable.

CARD9 is its own seed on all six rows. Per CLAUDE.md and the skill that is the expected
marker of experimental grounding on the target, never circularity, and no source is marked
`CIRCULAR_OR_REDUNDANT` anywhere in this review. The single-seed `GO:0035591` row is not
treated as weak support for the same reason.

## 4. The protein-binding block (70 rows, the dominant block)

| Source | Rows | Outcome |
|---|---|---|
| PMID:22267217 Gringhuis (BCL10) | 1 | **MODIFY → GO:0050700** |
| PMID:25416956 HuRI Y2H map | 59 | 1 MODIFY (BCL10) + 58 REMOVE |
| PMID:29892012 Chen Y2H (CDCA7L) | 1 | REMOVE |
| PMID:31515488 Fragoza Y2H | 8 | REMOVE |
| PMID:36217029 SARS-CoV-2 contactome | 1 | REMOVE |

`MARK_AS_OVER_ANNOTATED` is never used on `GO:0005515`, per the policy. Every REMOVE reason
names the partner and states that removal does not dispute the interaction.

**Upgrades declined, and why.** The two BCL10 rows are the only ones with an
evidence-backed informative term. Four others were examined against live QuickGO term
lookups and declined:

- **USP15 (Q9Y4E8, rows 64 and 73).** `GO:1990381 ubiquitin-specific protease binding`
  exists and is current. Declined: USP15 is a real functional regulator of CARD9
  ubiquitination, but that was shown in a paper neither of these two rows cites, and both
  cited references are systematic two-hybrid screens that assay only the binary contact.
  Inventing the function from the interaction is exactly what the policy forbids.
- **TRIM23 (P36406, rows 14 and 67).** `GO:0031625 ubiquitin protein ligase binding`
  exists. Declined: the E3 that acts on CARD9 is TRIM62, not TRIM23, and nothing in either
  screen connects TRIM23 to CARD9 function. This is the one place RIPK2 and CARD9 differ on
  the same candidate upgrade, and the difference is evidential, not stylistic.
- **PAK5 (Q9P286, rows 57 and 72).** `GO:0019901 protein kinase binding` exists. Declined:
  the kinases that act on CARD9 are PKC-delta and SYK, neither of which appears among the
  IPI partners at all.
- **SUMO1 (P63165, row 20).** `GO:0032182 ubiquitin-like protein binding` exists. Declined:
  no study establishes CARD9 SUMOylation or functional SUMO1 binding, and SUMO1 is a
  frequent non-specific hit in systematic two-hybrid data.

**The CARD-domain-binding direction.** `GO:0050700` means binding *to* a CARD, so the
partner must supply it. BCL10 does. NOD2, the other CARD-bearing partner on the record,
does not supply it for this contact — [source: PMID:24960071 "Here we show that this interaction is not mediated by the CARDs of NOD2 and CARD9 as previously suggested, but that NOD2 possesses two interaction sites for CARD9; one in the CARD-NACHT linker and one in the NACHT itself."] — which is the NOD2 lesson, and it is quoted on the `GO:0050700` rows so
the limit of the term is on the record.

## 5. Cytoplasm

Four `GO:0005737` rows, none accepted, cytoplasm never in `core_functions.locations`. All
four are TOO_GENERAL, entailed by the accepted `located_in GO:0005829 cytosol` row and by
cytosol in `core_functions.locations` (which the policy counts as `is_active_in`).

The IDA row from PMID:26488816 is the interesting one: its own evidence *does* resolve the
compartment
[source: PMID:26488816 "all isoforms of CARD9 showed relatively diffuse cytoplasmic localization when expressed alone"],
and diffuse staining of a soluble protein is cytosol by the policy — so
`MODIFY → GO:0005829` was the alternative. It was not taken, because mixing MODIFY with
TOO_GENERAL across four rows on one term makes the review say two things about one claim and
trips `inconsistent_review_actions`; the landed NOD2 review met the identical situation and
took the uniform term-level judgement. The alternative and the reason for declining it are
both stated in that row's `reason` rather than left implicit.

## 6. Rows resting only on an organism-level phenotype

Graded down, never accepted, per the `NEW` section of CLAUDE.md and the
high-throughput/organism-phenotype rule in the skill. A knockout or human loss-of-function
phenotype shows the gene is *required*, which is what being a substrate also looks like.

| Rows | Term | Action | Why it is only organism-level |
|---|---|---|---|
| 3, 4 | `GO:0002446` neutrophil mediated immunity | **MODIFY → GO:0090023** | the process is carried out by neutrophils, and [source: PMID:26679537 "cell-intrinsic neutrophil chemotaxis is Card9-independent"]; what is CARD9-dependent is chemokine induction by myeloid and glial cells |
| 94, 95 | `GO:0016064` immunoglobulin mediated immune response | KEEP_AS_NON_CORE | B cells make the IgG; CARD9 is required in CX3CR1+ macrophages |
| 118, 119 | `GO:0048874` modulation of intestinal microbiota composition | KEEP_AS_NON_CORE | community composition in knockout animals; CARD9 performs no step of community assembly |
| 142, 143, 144 | `GO:2000318` positive regulation of Th17 response | KEEP_AS_NON_CORE | Th17 differentiation is done by CD4+ T cells; the readout is a circulating Th17 count in patients |
| 99–106, 0–2, 139, 140 | cytokine/chemokine production terms | KEEP_AS_NON_CORE / TOO_GENERAL | transcription is done by NF-kappaB and AP-1 |
| 141 | `GO:1904044` response to aldosterone | **REMOVE** | see §8 |

The antifungal rows (`GO:0061760`, ten of them) are the deliberate exception and are
ACCEPTed: here CARD9 does a step of the response itself — it polymerises and nucleates the
BCL10 filament that propagates the signal — so the human genetics is corroborating a
participation claim rather than standing in for one. Row 128 (PMID:24231284, a
clinical-genetics letter whose cached abstract carries no results text) and row 129
(PMID:25057046, genetics only in the cached abstract) say so explicitly in their reasons:
they are accepted because the term is right for the gene and the cellular work sits on the
other rows, not because a phenotype alone would suffice.

## 7. The two NEW rows

1. **`GO:0002223 stimulatory C-type lectin receptor signaling pathway` (IMP,
   PMID:25702837).** The gene had no row for the pathway it is defined by.
   - *Participation*: CARD9 does a step — the CARD filament directly templates BCL10
     polymerisation, which is the signal-propagating event between the receptor-proximal
     kinases and the IKK complex.
   - *Comparator check, positive control confirmed first*: the query is written verbatim in
     the row's `reason`. It returns 4 hits, so it can return a positive — SYK (P43405) by
     ISS/IEA/TAS and CLEC7A (Q9BXN2) by ISS — while CARD9 has none. Because the downstream
     CBM partners BCL10 and MALT1 also lack it, a second query of their full BP sets was run
     before trusting the gap: both carry `GO:0050852` T cell receptor signaling pathway and
     BCL10 also `GO:0002224` toll-like receptor signaling pathway. So downstream CBM adaptors
     *do* receive receptor-pathway terms for the pathways they transduce, and the absence in
     the C-type lectin branch is a gap, not a convention. Raised as a `suggested_questions`
     entry for BCL10 and MALT1 as well.
2. **`GO:0008270 zinc ion binding` (IDA, PMID:30206119).** Measured on the human protein
   itself: picomolar affinity at a concentration comparable to free cytosolic zinc, apo and
   Zn-bound NMR structures, three curated UniProt BINDING residues (Cys3, Cys10, His73) with
   ECO:0000269 and PDB evidence, and a functional consequence (inhibition of
   BCL10-nucleating polymerisation). No comparator argument is used, so no comparator check
   applies. Deliberately **not** in `core_functions`: zinc is a regulator of the core
   activity and whether it acts in cells is unknown — recorded as a knowledge gap with a
   matching experiment instead.

Nothing else was proposed. In particular no catalytic, no apoptotic, no antiviral and no
sub-compartment term, and no `proposed_new_terms` entry: every term this review needed
already exists, each checked live against QuickGO rather than from memory. No claim of the
form "GO has no term for X" appears anywhere in the review.

## 8. Source defects

Two, both against electronic pipelines rather than against curators.

1. **InterPro, `IPR001315` → `GO:0042981`** (row 113, REMOVE). The generic CARD signature's
   apoptosis mapping is right for the apoptosome branch of the superfamily and wrong for the
   CARD9/CARMA branch, which uses the same fold to nucleate BCL10 filaments. Filed as
   `requested_change: CHECK`, `confidence: SUSPECTED`, because this review examined the
   mapping only through one gene and separating the branches is InterPro's call (a
   CARD9-specific signature, IPR042142, already exists).
2. **Ensembl, `GO:1904044` response to aldosterone** (row 141, REMOVE). The donor was traced
   live through QuickGO: a single rat row (UniProtKB:Q9EPY0, assigned by RGD) that is an IEP
   from PMID:29713904 — a retinal microarray in which `Card9` was one of twelve transcripts
   found *down*-regulated after systemic aldosterone, with the authors stating the role of
   these genes still needs clarifying. A transcript-abundance change in rat retina does not
   make a myeloid adaptor a participant in a response to aldosterone. Filed as
   `requested_change: DELETE_ROW`, `confidence: PROBABLE` (the rat paper is abstract-only,
   though the abstract names Card9 in the down-regulated list). The rat annotation itself is
   within GO convention for IEP and is not challenged.

The thirteen Reactome plasma-membrane rows were considered for a third defect and declined:
Reactome states its reason
[source: Reactome:R-HSA-5607753 "Activated CARD9 localised in lipid rafts may self-associate..."]
(appropriately hedged), so this is a modelling choice to record as non-core, not a record
error. It is raised as a `suggested_questions` entry instead.

## 9. Consistency with the landed C-type lectin receptors

CARD9 is where CLEC7A, CLEC4E, CLEC6A/CLEC4D and (indirectly) CD209 converge, so the shared
terms were aligned deliberately:

- `GO:0061760 antifungal innate immune response` — ACCEPT on CLEC7A, CLEC4E and here.
- `GO:0002223` — ACCEPT on CLEC7A and SYK, `NEW` on CLEC4E, `NEW` here. The whole axis now
  carries it except BCL10 and MALT1, which is the gap raised upstream.
- Cytokine-production terms — ACCEPT on the receptors (where ligation is the proximate
  cause), KEEP_AS_NON_CORE on the transducers SYK, NOD2, RIPK2 and here. The split follows
  the "which entity performs the step" test rather than the gene's importance.
- `contributes_to_molecular_function` is unused in this review. No row carries a
  `contributes_to` qualifier, and the parent-beside-its-own-child pairing that a sibling
  commit removed from CLEC4E therefore has no analogue here.

## 10. Checks run

- `just validate human CARD9` → `✓ Valid (with 2 warnings)`, both of which are the
  content-free wrapper warnings; no residual substantive warning, and no
  `consistency_exception` anywhere in the file.
- `uv run python -m ai_gene_review.validation.quote_check
  genes/human/CARD9/CARD9-ai-review.yaml` → **270 verified, 0 not found, 0 unchecked**.
- `just paint-losses human CARD9` → no IRD or IKR loss on this lineage.
- `python -m ai_gene_review.validation.protein_binding_policy` → no violations.
- `just backfill-record-sections genes/human/CARD9` → 0 mismatched, 0 unplaceable.
- `uv run ai-gene-review fetch-pmid` run for 9 PMIDs needed by claims cited here; 8 were
  newly cached (PMID:16862125, PMID:17486093, PMID:19864672, PMID:22265677, PMID:24960071,
  PMID:25267792, PMID:26521038, PMID:30206119) and 1 (PMID:29713904) was already present.
  Six came back abstract-only; PMID:30206119's PMC full text is publisher-restricted and
  returned 403. All 27 PMIDs cited anywhere in the review, including prose-only mentions in
  `reason`, have a file under `publications/`.
- `PMID:25702837`'s seeded `title` was the placeholder `TODO: Fetch title` and was replaced
  with the real title from the cached record.

## 11. Open points for a human curator

- Should `GO:0002223` be extended to BCL10 and MALT1? (`suggested_questions`)
- Is `located_in plasma membrane` the right representation for a soluble adaptor recruited
  beneath an engaged receptor, or should GO/Reactome use a cytoplasmic-side term?
  (`suggested_questions`)
- Which cell type should the neutrophil-recruitment phenotype be credited to, given that
  neutrophil-intrinsic chemotaxis is CARD9-independent? (`suggested_questions`)
- The deep-research file cites several 2026 papers (PMIDs 41905735, 43224103, 42142016,
  41547356 and others) that are not in the publications cache. None was used anywhere in
  this review; if they are fetched later, the CK2/Ser498 regulation and the CARD9-N
  transcript would be worth revisiting.
