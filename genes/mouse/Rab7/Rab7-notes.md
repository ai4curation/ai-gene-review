# Rab7 (mouse, Rab7a) — Review Notes

UniProt: **P51150** (RAB7A_MOUSE), 207 aa. Official MGI symbol **Rab7a** (MGI:105068),
historical/synonym symbol **Rab7**. Directory and files use the `Rab7` prefix (as
fetched). NCBI taxon 10090.

## Summary of gene function

Mouse Rab7 (Rab7a) is the direct ortholog of human RAB7A and is functionally identical:
a Rab-family small GTPase (EC 3.6.5.2) that acts as the master regulator of the late
endocytic pathway. It cycles between an inactive GDP-bound (cytosolic) state and an
active GTP-bound (membrane-associated) state. When GTP-loaded by the Mon1–Ccz1 GEF on
maturing endosomes (Rab5→Rab7 conversion), it recruits effectors (RILP, HOPS,
retromer, FYCO1, PLEKHM1, ORP1L) to drive late endosome–lysosome fusion,
autophagosome–lysosome fusion, phagosome maturation, retrograde endosome→Golgi
transport, and lysosome positioning. It is inactivated by TBC-domain GAPs.

The mouse-specific experimental literature emphasizes physiological roles:
- **Lipophagy / β-adrenergic lipolysis** in adipocytes [PMID:23708524].
- **Synaptic AMPA-receptor trafficking and LTD** in neurons [PMID:24217640].
- **Osteoclast bone resorption / ruffled border** via PLEKHM1/DEF8 and RUFY4
  [PMID:27777970, PMID:38744829, PMID:22467241].
- **Secretory-lysosome trafficking** via V-ATPase a3-mediated Rab7 recruitment
  [PMID:29712939].
- Numerous late-endosome/lysosome co-localization studies (TrkB/NHE6, TrkA/Nedd4-2,
  BACE1, TMEM127, WASH/strumpellin, C9ORF72, etc.).

## 2026-07-19 SynGO revisit

The SynGO annotations from PMID:24217640 were revisited during the human/mouse
RAB7A/Rab7a comparison for the Deliverome project. The accessible paper text
supports AMPA-receptor routing from early endosomes toward late
endosomal/lysosomal compartments during LTD [source: PMID:24217640 "transport from the cell surface to early endosomes and from early endosomes to late endosomes/lysosomes"] (Stargazin regulates AMPA receptor trafficking through adaptor protein complexes during long-term depression). However, the experimentally centered
actors in the accessible text are stargazin, AP-2, and AP-3A, not Rab7. I
therefore changed the four cached SynGO review rows from `UNDECIDED` to
`KEEP_AS_NON_CORE`, retaining them as indirect neuronal-context annotations
rather than core Rab7 biology.

## Key requested reference

**[PMID:41814093]** Jozić et al. (2026) *Nature Biotechnology*,
"In vivo endosomal escape assay identifies mechanisms for efficient hepatic LNP
delivery." DOI: 10.1038/s41587-026-03022-6.
- Used **LysoTag mice** for immunoisolation of liver lysosomes and lysosomal
  proteomics to quantify endosomal escape of lipid nanoparticles (LNPs) in vivo.
- Key Rab7 finding: *"Loss of Rab7, a mediator of late endosomal maturation,
  increased LNP escape."* In vivo evidence (mouse liver) that Rab7 is a mediator of
  **late endosomal maturation** and that its loss diverts cargo away from the
  degradative lysosomal route, increasing cytosolic escape.
- This supports the core Rab7 functions of late-endosome maturation
  (early→late endosome transport, endosome→lysosome transport) in an intact mouse.
- Added as a reference and cited as supporting evidence on the relevant
  maturation/transport annotations.

## Deep research provider status

Automated deep research could not be run in this environment: the **Falcon**
provider requires the `agentapi` binary (not in PATH), and the
OpenAI/Perplexity/Anthropic providers require API keys that are unset. No
`-deep-research-{provider}.md` file was fabricated (per project policy). A manual,
fully-cited synthesis was written to `Rab7-deep-research-manual.md` instead.

## Annotation review approach

119 GOA annotations seeded. The biology mirrors human RAB7A
(genes/human/RAB7A/RAB7A-ai-review.yaml). Decisions:
- ACCEPT core MF (GTPase activity, G protein activity, GTP/GDP binding) and core
  CC/BP (late endosome, lysosome, endosome→lysosome transport, retromer, retrograde
  transport, autophagy/lipophagy, phagosome maturation).
- REMOVE all `GO:0005515 protein binding` (uninformative per curation guidelines);
  the underlying effector interactions are captured by specific terms.
- KEEP_AS_NON_CORE for tissue/context-specialized roles (synaptic, bone resorption,
  melanosome, mitophagy, exosome, viral, sterol sensing, EGF catabolism).
- MARK_AS_OVER_ANNOTATED for Golgi apparatus (GO:0005794, IDA from a bulk Golgi
  membrane proteomics study [PMID:11042173]) — Rab7 is a late-endosome/lysosome
  protein and this is most consistent with co-fractionation/contamination rather
  than a genuine steady-state Golgi pool.

## 2026-12-25 — re-review pass for PANTHER family PTHR47981

Second look alongside human RAB7A and DNAJC27, with the two reviews compared row by row
so they agree where the evidence is shared and differ only where it is not.

### Tree check (new file: `Rab7-phylo.yaml`)

`just phylo mouse Rab7` run for the first time. The five IBA rows mirror the human ones
(lysosome, late endosome, phagocytic vesicle, endosome→lysosome transport,
phagosome–lysosome fusion). Mouse Rab7a is a seed for several of them, sits inside the
seed clade for all, and PAINT records no loss on the path. All five stay accepted. The
one criticism of the tree — that the `GO:0090385` IBD at PTN000635769 rests on a single
human seed 19 steps below the node — is a node-placement problem and is recorded as
TOO_DEEP with a MOVE_IBD proposal in
`interpro/panther/PTHR47981/PTHR47981-review.yaml`, not against this gene's row.

### Changed rows

- **`GO:0005737` cytoplasm (IDA) ACCEPT → TOO_GENERAL.** Required by
  `projects/CYTOPLASM.md`; `just validate` was already warning on it. The review asserts
  cytosol and late endosome `located_in`, both under cytoplasm with a qualifier that
  entails this row's. Not MODIFY: the cited study's readout does not resolve the
  location further than "cytoplasmic".
- **`GO:0005829` cytosol (IDA) ACCEPT → KEEP_AS_NON_CORE**, matching the four human
  cytosol rows. The GDP-bound pool is real and cytosol is a specific term, but Rab7 acts
  only once prenylated and membrane-bound. The row's old `supporting_text` quoted this
  very notes file restating the textbook GTPase cycle — editorial prose, not source
  text — and was dropped rather than re-quoted, since the cached PMID:23708524 record
  does not carry the localization panels.
- **`GO:0031410` cytoplasmic vesicle (IEA and EXP) and `GO:0098588` bounding membrane of
  organelle (IEA) ACCEPT → TOO_GENERAL**, matching human. Subsumed by accepted
  `GO:0045335` / the four specific membrane terms. TOO_GENERAL judges the term, so the
  EXP code on one of the vesicle rows does not change the call.
- **`GO:0006886` intracellular protein transport (TAS) KEEP_AS_NON_CORE → TOO_GENERAL.**
  Its reason already said "too general". Subsumed by accepted `GO:0006622`.
- **`GO:0032935` sterol sensor activity (ISO) KEEP_AS_NON_CORE → MARK_AS_OVER_ANNOTATED**
  and **`GO:0032991` protein-containing complex (ISO) ACCEPT → KEEP_AS_NON_CORE**, both
  following the human source rows, which were corrected on the same grounds after
  PMID:19564404 was re-read in full. A `propagation_review` was added to the sterol row
  recording that the transfer itself is fine (mouse Rab7 does what human RAB7A does) and
  the fault is at the source — root cause `TERM_SCOPING_PROBLEM`, failure mode
  `ROLE_CONFLATION`.

### The Golgi annotation — reversed, with the counter-argument answered

`GO:0005794` Golgi apparatus (IDA, PMID:11042173) was MARK_AS_OVER_ANNOTATED. **Changed
to KEEP_AS_NON_CORE.** Two reasons:

1. **The organelle claim holds.** The review accepts `GO:0042147` retrograde transport,
   endosome to Golgi — carried in human by an IMP from the retromer-recruitment work on
   RAB7A itself, not by transfer from Rab7b. A protein required for endosome-to-Golgi
   retrieval is one the rest of this review predicts should be recoverable from a Golgi
   membrane preparation, so the detection is consistent with the accepted process rather
   than something to explain away as contamination. This is the argument that carries
   the reversal.
2. `projects/ORGANELLES.md` covers GO:0005794 as a root organelle term, so it is not to
   be downgraded for being general and must not be MODIFYed to a sub-compartment — and a
   bulk Golgi-membrane proteomic survey could not resolve one anyway.

**Correction (2026-12-26, after PR review).** A first version of reason 2 above also
claimed the policy "does not license MARK_AS_OVER_ANNOTATED" for a direct-evidence
organelle row. That was wrong and is withdrawn. `projects/ORGANELLES.md` contains the
opposite precedent: both of STOM's `GO:0005739` rows, the IDA included, are
MARK_AS_OVER_ANNOTATED, because the full text showed ER/MAM co-fractionation and imaging
showed no mitochondrial pattern (see the STOM entry and the summary table on that page).
The direct-evidence rule gives ACCEPT or KEEP_AS_NON_CORE *when the organelle claim
holds*; it is not a bar on the action when the claim fails. The reviewer caught this, and
it mattered more than a wrong call on one row would have — other reviews cite that page,
and a false statement about what a policy licenses travels further than a misjudged row.
The outcome here is unchanged, because reason 1 was always the load-bearing one.

The argument the other way is in `Rab7-deep-research-manual.md`: Golgi-directed traffic
belongs to Rab7b, not Rab7a [PMID:23179371]. The paralog division is correct and the
point is a fair one, but what that paper contrasts is the *direction of transport* each
paralog controls, not where each protein can be detected — and human RAB7A's
endosome-to-Golgi annotation is an IMP from the retromer-recruitment work on RAB7A
itself, not a transfer from Rab7b. Both the counter-argument and the answer are now in
the row's `reason`, with the manual research file and PMID:23179371 cited.

### Housekeeping

- Dropped a `supporting_text` on the `GO:0008333` row that quoted the manual research
  file with a sentence of editorial commentary ("Manual synthesis of mouse Rab7/Rab7a
  literature supports...") rather than source text. It was the one baselined local-quote
  failure for this file (`conf/local_quote_baseline.yaml`, hash a076c2d5b3c13dda); that
  baseline entry is now stale but `conf/**` is out of scope for this PR, so pruning it is
  left as follow-up.
- Fixed a folded-scalar line break that rendered "GFP-Atg5- positive".
