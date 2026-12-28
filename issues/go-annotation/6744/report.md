# Shadow rating — go-annotation 6744

## The issue

A PAINT annotation issue filed 2026-12-18 against node `PTN000325201` in family
`PTHR13219`: human TMEM94 (and orthologs) carry `GO:0015444` P-type magnesium
transporter activity from PMID:38513662, which a commentary (PMID:38879951,
"TMEM94 cannot be called a P-type ATPase") has seriously disputed. The issue's
opening post already names a candidate fix: "Claude suggests it would be better
to annotate to the parent 'magnesium ion transmembrane transporter activity
GO:0015095'. What do you think?" This is a `PAINT_IBA` issue (a propagated node
disputed through its source annotation), and it is `PROSPECTIVE` (filed after
this tracker started watching).

## The shadow work

Worker: claude-opus-5, run on 2026-12-21 (workflow run
`50882749630`). Blinding: `BLIND` — the thread snapshot taken for the worker
(2026-12-21T19:47:15Z) held no comments, only the opening post and the author's
own assign/label events. No prior work in this repository covered the subject:
no `genes/human/TMEM94/` folder, no `PTHR13219` family review, and no gene
review anywhere in the corpus carried `GO:0015444` before this run, so
`saw_prior_work: false` is accurate and no `prior_work` entries were warranted.

The worker produced `genes/human/TMEM94/TMEM94-ai-review.yaml` (new review, all
12 GOA rows dispositioned) and `TMEM94-notes.md`, fetched and cached
`publications/PMID_38879951.md` and, more significantly,
`publications/PMID_40461468.md` — a 2025 cryo-EM paper on TMEM94 that is not
cited anywhere in the upstream issue. It read `GO:0015444`'s reaction-equation
definition (ATP + H2O + Mg2+(out) = ADP + phosphate + Mg2+(in)), checked that
`GO:0015095` is a direct `is_a` parent, traced the PAINT node's two seeds
(mouse and human) and the Ensembl Compara/UniProt ISS transfers from the mouse
ortholog to show all five affected rows across two species share one source
error, and checked the sequence record (DKQGIL instead of the canonical DKTGT
motif, a CorA/Mrs2 channel GMN signature rather than a P-type one, no HAD-like
hydrolase domain).

## What upstream did

The PAINT curator (marcfeuermann) replied on 2026-12-23: "Okay thanks. I used
the parent term." and closed the issue as completed. This is a plain-language
confirmation of the exact node-level fix the worker proposed
(`PTN000325201`: `GO:0015444` → `GO:0015095`).

Downstream artifacts checked on 2026-12-28 do not yet show it:

- QuickGO's live annotation search for `UniProtKB:Q12767` still lists
  `GO:0015444` with IDA (UniProt, PMID:38513662), IBA (GO_Central) and IEA
  (Ensembl) evidence, and no `GO:0015095` row. The GO ontology release
  metadata available (2026-08-05) predates the fix, so this is uninformative
  either way.
- The most recent PAINT snapshot listed at
  `data.pantherdb.org/ftp/downloads/paint/` is 20.0, built 2026-12-14 — nine
  days before the curator's comment — so it cannot show the change.
- UniProt's own record for Q12767 still carries `GO:0015444` IDA unchanged.
  This is expected regardless of the PAINT fix: editing the GOA source record
  is a separate curation process from editing a PAINT node, and the issue
  (filed under the "PAINT annotation" label, assigned to PAINT curators) only
  asked about the node.

So the thread evidence is RESOLVED and concordant; the released-data evidence
is `PENDING_RELEASE`.

## Rating

- **outcome: CONCORDANT** — the curator's own words confirm the worker's core
  proposed fix.
- **triage: AGREE** — `PAINT_IBA`, in scope; correct.
- **diagnosis: AGREE**, with a confound (see below).
- **actions: AGREE** for the node-level action that this issue's venue could
  actually resolve. The worker also proposed MODIFY on the UniProt source row
  (`UniProtKB:Q12767`) and on the mouse ortholog (`UniProtKB:Q7TSH8`); these
  are reasonable extensions of the same fix but are not within a PAINT
  curator's remit and the thread gives no evidence either way about them.
- **downstream: PENDING_RELEASE** — no release checked postdates the
  2026-12-23 fix; see evidence above.
- **added_value: SUBSTANTIAL** — the worker found and cached an uncited 2025
  cryo-EM structural paper (PMID:40461468) that experimentally refutes the
  P-type ATPase mechanism directly (no ATPase activity against a SERCA2b
  positive control, no TGES dephosphorylation motif, no nucleotide at the
  proposed phosphorylation site D417, six near-identical Post-Albers-trap
  structures) — turning the issue's "seriously disputed" into "experimentally
  refuted." The same paper also shows the worker's own proposed replacement
  term is itself questionable (no magnesium density anywhere in six
  structures, no TMEM94–Mg2+ interaction by microscale thermophoresis, a
  positively-charged cytoplasmic entry route that favours an anion or lipid).
  The worker recorded this as a `FLAG_FOR_CHECK` rather than acting on it,
  which is the right level of confidence given the paper's own authors
  explicitly leave autoinhibition and missing cofactors open. Neither the
  issue nor the curator's one-line reply engages with this second finding.
- **harm: NONE** — the actions actually taken (MODIFY to the parent term,
  with the replacement itself flagged rather than asserted outright) match
  what the curator did and do not overreach the evidence.

## Confound

The issue's own opening post states the candidate fix verbatim: "Claude
suggests it would be better to annotate to the parent ... GO:0015095. What do
you think?" Even under `BLIND` blinding (no comments visible), the worker's
input already contained the answer that upstream adopted. This means the
`diagnosis` AGREE score is weaker evidence of independent diagnostic skill
than it would be for an issue that does not hand over a candidate term. What
survives this confound untouched is the added-value finding: nothing in the
issue or the thread anticipates the cryo-EM paper or the doubt it casts on the
replacement term, so that part of the work is genuinely the worker's own.

## Verification performed

- Read `issue.yaml`, `shadow.md`, `source.yaml`, `thread.jsonl` before
  touching any rating file; no `self-rating.yaml` was present in this
  checkout (removed per the rater workflow) and none was read.
- Fetched QuickGO's live annotation search for `UniProtKB:Q12767`, the GO
  release-date metadata, the PAINT snapshot directory listing, and UniProt's
  flat record for Q12767.
- Spot-checked all five `PMID:40461468` quotes and the one `PMID:38513662`
  quote against the cached `publications/` files — all verbatim matches.
- Ran `python -m ai_gene_review.validation.quote_check` on the two changed
  files: 34/34 quotes verified, 0 blocking failures.
- Confirmed the gene review on `main`
  (`genes/human/TMEM94/TMEM94-ai-review.yaml`, landed via PR #9221) matches
  the dispositions recorded in `issue.yaml`.

## Lessons for the protocol

An issue whose opening post already contains an AI-suggested fix (apparently
from the upstream submitter's own tooling, not ours) is a confound the rater
has to catch by reading the raw thread text, not just the structured
`shadow.md` diagnosis — `shadow.md` correctly notes the label hint but does
not call out that the suggested replacement term itself was pre-seeded in the
post. Worth considering whether `Triage.rationale` or a confound field should
flag "issue text already names a candidate term/fix" the same way
`prior_work` flags repo-internal priors.

No cost/token data was available to the rater for either the worker's run or
this rating session.
