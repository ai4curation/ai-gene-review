# plsC (yhdO, BSU09540; UniProt O07584) — review notes

Part of projects/LIPID_DIVIDE.md (Part B, acyltransferases that accept both enantiomers).

## Sources and search record (2026-11-02)

- No deep-research provider key was available, so no `plsC-deep-research-<provider>.md` was generated.
- `just mod-description-deep-research BACSU plsC` was run: skipped, "no MOD provider configured for organism 'BACSU'".
- Read: PMID:42286214 (Rieche 2026, full text), PMID:17645809 (Yoshimura 2007, full text), PMID:17557823
  (Paoletti 2007, abstract), PMID:15743965 (Nishibori 2005, abstract), the UniProt record, and the committed
  PAINT slice `interpro/panther/PTHR10434/PTHR10434-paint.tsv` plus `PTHR10434-review.yaml`.
- PubMed searches as for plsY; newly cached PMID:35767906 (Palyzová 2022) and PMID:12682299 (Kobayashi 2003),
  both abstract-only.
- Paralog check: UniProt REST query `taxonomy_id:224308 AND xref:pfam-PF01553` returns exactly one protein,
  O07584 (PlsC). So B. subtilis 168 has no second PlsC/AGPAT-family acyltransferase. Combined with the
  phenotype (below) PlsC is the only LPAAT of this organism for phospholipid synthesis. (A non-homologous
  LPAAT cannot be excluded by a domain query alone, but the mutant phenotype leaves no room for one.)

## Function: 1-acyl-G3P (LPA) acyltransferase using acyl-ACP

- Second acylation of PA synthesis: [source: PMID:42286214 "Subsequently, 1-acyl-sn-glycerol-3-phosphate acyltransferase PlsC, belonging to the lysophosphatidic acid acyltransferases (LPAAT) family, catalyzes the attachment of a second activated fatty acid to the sn-2 position of the glycerol-phosphate backbone, thereby, converting lysophosphatidic acid (LPA) into phosphatidic acid (PA)"].
- Donor specificity: B. subtilis PlsC uses acyl-ACP and not acyl-CoA [source: PMID:17557823 "whereas PlsC used only acyl-ACP as an acyl donor"]; UniProt catalytic activity is written with fatty acyl-[ACP] (Rhea:42296,
  EC 2.3.1.n4, i.e. no official EC number yet). This matters for GO: `GO:0003841` is defined with acyl-CoA as
  donor, and GO already distinguishes donors in the preceding step (`GO:0004366` acyl-CoA GPAT vs `GO:0043772`
  acyl-phosphate GPAT). So the IBA/IEA rows carry a donor-mismatched definition, while the term name is
  donor-neutral and is universal GOA practice for bacterial PlsC. Recorded as an ontology proposal and a
  suggested question rather than by rewriting the annotation.
- Essentiality / sole LPAAT: plsC (yhdO) is in the indispensable set [source: PMID:17645809 "we showed that 271 genes, including plsC (yhdO) and plsX, when inactivated singly, were indispensable for growth in LB medium [10]"]
  (citing Kobayashi 2003, PMID:12682299). A plsC-ts strain accumulates its substrate and stops making
  phospholipid [source: PMID:17645809 "At the restrictive temperature, however, 1-acyl-G3P accumulation was observed, and phospholipid synthesis did not take place (Figure 3B)."]; depletion gives the same result with fatty-acid
  overflow [source: PMID:17557823 "Phospholipid synthesis ceased following PlsC depletion"].
- Catalytic motif: UniProt FT MOTIF 39..44 HXXXXD, "essential for acyltransferase activity" (ECO:0000250, i.e.
  by similarity, not measured here).

## Location

- UniProt: cell membrane (ECO:0000305), with "Localized in the septal membrane" (ECO:0000269, PMID:15743965).
- The GFP-fusion survey places the lipid synthases, including 1-acyl-glycerol-3-phosphate acyltransferase, in
  septal membranes [source: PMID:15743965 "The majority of the lipid synthases were also localized in the septal membranes; this includes 1-acyl-glycerol-3-phosphate acyltransferase"]. There is no transmembrane feature in
  the entry: PlsC-family enzymes are monotopic/peripheral membrane enzymes, so "membrane" (GO:0016020) is less
  informative than plasma membrane here, and the division-site localization is a real extra claim not in GOA.

## The IBA from the PTHR10434 node

- `PANTHER:PTN000046632` seeds (committed PAINT slice, 20250902): AGI_LocusCode:AT4G30580, MGI:1914762,
  MGI:1932075, SGD:S000002210, UniProtKB:O15120, UniProtKB:P26647, UniProtKB:Q381S0, UniProtKB:Q99943.
  P26647 is *E. coli* PlsC, so the node is not eukaryote-only: it spans bacteria and eukaryotes, which is what
  an ancestral LPAAT node should do, and the B. subtilis enzyme sits inside that clade with the same HXXXXD
  chemistry and the same reaction. The repository's own family review marks both this node's F and P assertions
  SOUND. Donor count is irrelevant; the node placement is the question, and it holds.
  [file:interpro/panther/PTHR10434/PTHR10434-paint.tsv]
- The GO:0006654 IBA at the same node is seeded by MGI:1932075, O15120, P26647, Q99943 — again including EcPlsC.

## Stereochemistry

- BsPlsC acylates both (R)- and (S)-LPA in the coupled liposome assay, with significantly more (R)-PA formed
  [source: PMID:42286214 "Our data shows that both the E."] [source: PMID:42286214 "Interestingly, both PlsC proteins appear to synthesize more (R)-configurated PA than the other stereoform, suggesting that LPA containing the G3P backbone is the preferred substrate."]. The authors themselves caveat the (S) result: [source: PMID:42286214 "Although this seems to indicate that BsPlsC prefers (R)-LPA as substrate, we cannot rule out this result is partially impacted by the lower availability of (S)-LPA."] — (S)-LPA is not commercially available and had to be generated in situ by PlsY, so
  substrate supply and enzyme preference are confounded, and no kinetics exist
  [source: PMID:42286214 "The current in vitro system is, however, unsuitable for such analysis, due to the coupling of enzymes."].

### Judgement (in vivo vs promiscuity): more cautious than for PlsY

PlsC's (S)-LPA activity is one tier weaker as evidence than PlsY's G1P activity:

1. It was never measured on a defined (S)-LPA substrate; (S)-LPA was made in situ by PlsY, so its concentration
   was both lower and unknown.
2. The only quantitative comparison (significantly less (S)-PA) is confounded by that supply difference.
3. Unlike PlsY, which was also assayed in detergent with both enantiomers supplied directly, PlsC has no
   assay in which the two substrates were equally available.

If the heterochiral lipids of B. subtilis are real, PlsC must handle (S)-LPA, because it is the organism's only
LPAAT and (S)-LPA would otherwise be a dead end (a point that follows from the single-LPAAT genetics, not from an
experiment). That makes the inference structurally the same as for PlsY but with weaker direct support. So: no
`NEW` annotation, no core function for the (S) reaction, and no separate proposed term for it in this review —
the plsY review's proposed G1P term carries the paired ontology request, and the PlsC half is recorded there and
as a knowledge gap here. Treating it as mere promiscuity would also be wrong: the activity is on the direct
pathway of this organism's only LPAAT, not a side reaction of a paralog.

## GOA rows (8)

- GO:0003841 IBA and IEA: ACCEPT (correct reaction; donor-definition mismatch noted, PAINT node spans bacteria).
- GO:0006654 IBA: ACCEPT (core process).
- GO:0005886 IEA: ACCEPT; GO:0016020 IEA: MODIFY to GO:0005886.
- GO:0006644 IEA, GO:0008654 IEA: MODIFY to GO:0006654.
- GO:0016746 IEA: MODIFY to GO:0003841 (true but entailed by the specific term).
- NEW: GO:0032153 cell division site (IDA, PMID:15743965), septal-membrane localization of the enzyme.

## OpenScientist attempts on `kgap-plsc-s-enantiomer-rate` (2026-12-07)

Three submissions were made after the service recovered. None returned a report, so
this gap stays **OPEN** with no run wired into the review.

- **Attempts 1 and 2** used the full hypothesis from the parked batch. Attempt 2
  ended with `openscientist: job did not finish within 7200s; job
  ecabf124-e017-4d28-834b-909e0d5596da has been cancelled`.
- **Attempt 3** narrowed the prompt to one question — whether the published
  coupled-system product ratio can establish any stereo-preference at all once the
  (S)-LPA concentration difference is accounted for — with active-site structure, the
  PlsC-family structural survey and the pathway-wide enantiomer arithmetic explicitly
  excluded, and `max_iterations=2` instead of 3. It ended identically: job
  `4f4aca5c-490a-4b82-96a2-de8ff6927a25`, cancelled at 7200s.

Two conclusions worth recording for anyone who returns to this gap.

1. **Breadth was not the binding constraint.** Attempt 3 was designed to test exactly
   that, by cutting the question to a single arithmetic check and halving the
   iteration budget. It timed out at the same point.
2. **There is no timeout headroom left.** 7200s is the maximum the client accepts
   (`OpenScientistParams.timeout` is bounded by `le=7200`), so a fourth attempt
   cannot be given more time, only a different question.

The reasoning recorded above stands on its own and does not depend on the unreturned
result: the (S)-LPA activity was never measured on a defined substrate, the one
quantitative comparison is confounded by the in situ supply difference, and so no
`NEW` annotation, core function or separate proposed term was made for the (S)
reaction. That remains the review's position.

### Correction: the 7200s cap was not the real ceiling, and attempt 3 used the wrong wrapper

The three attempts above were all submitted with `just gene-hypothesis-research`, a
plain run. That was a mistake, and this notes file had already recorded why: the
2026-11-26 outage entry says 29 of 100 listed jobs were `cancelled`, "which is the
signature of the client-side deadline cancelling queued work, so use the attach
wrapper's bounded poll rather than a plain run." That advice was not followed.

`scripts/openscientist_attach_job.py` states the mechanism plainly: "the provider's
normal timeout counts queue time and then cancels the job", and in `submit` mode the
job "is submitted normally but is still polled without the provider's own
deadline-and-cancel behaviour, so it can wait out a busy queue." Since the
server-side concurrency limit is about two and an unrelated campaign on the same API
key was holding both slots, the most likely reading of all three timeouts is that the
7200s was spent queued rather than working. Every attempt was cancelled at *exactly*
7200s, which is the signature of a deadline expiring rather than of an analysis
running out of road.

So the paragraph above headed "There is no timeout headroom left" is wrong as a
conclusion about this gap. 7200s is indeed the client's hard ceiling for a plain run
(`OpenScientistParams.timeout` is bounded by `le=7200`), but the attach wrapper does
not use that deadline at all: it polls under its own bound and never cancels, so
hitting the bound stops polling and leaves the job alive. The barrier was the wrapper
choice, not the question and not the available time.

A fourth submission was therefore made through
`openscientist_attach_job.py submit` with `OPENSCIENTIST_ATTACH_MAX_WAIT=14400`,
using the same narrowed attempt-3 prompt. Its outcome is recorded below when it
returns. The "breadth was not the binding constraint" finding above still stands on
its own evidence and is unaffected.

### Outcome of the attach-mode attempt: no report after 7.5 hours

The fourth submission did not return a report either, and this gap is left **OPEN**
with no run wired in. What it did establish is worth more than the gap itself.

Timeline, 2026-12-07/08 UTC. Submitted 19:27 through
`openscientist_attach_job.py submit`. Polled past 2h02m, which is the point at which
all three earlier plain-wrapper attempts were cancelled, and kept going. First poll
bound reached at 23:27 after 14400s; the wrapper stopped polling without cancelling
and printed the live job id. Re-attached by id at 23:28. A container restart killed
local polling at ~00:58; re-attached again at 01:00 with a 7200s bound, which expired
at 03:00. Total job age at that point about 7h35m with nothing returned.

Job ids, for anyone who wants to try retrieving them later: plsY
`6fd8df59-7160-4713-9bb7-34820805e200`, plsC
`9d37f0bb-c97e-4aa5-808a-4e38886a11a8`. Neither was ever cancelled by us, so they may
still exist server-side.

**What was established.** The provider's client-side deadline, not the question, is
what killed attempts 1 to 3: the same job under a wrapper that does not cancel ran
more than three times as long. That is a durable fact about the tooling and it
generalises to every gap in this campaign. What was *not* established is whether these
jobs were doing useful work for those 7.5 hours or had hung server-side. Three prior
campaign observations suggest hanging: the attach script's own docstring records a
session in which seven consecutive jobs were abandoned by hand at ~2h after the
server stopped returning reports; no successful run in this campaign took anything
near this long; and the service was already known to be degraded.

**Two cautions for whoever picks this up.**

1. **The documented stall test no longer discriminates.** The note above says "no
   output directory after ~2 hours means hung". That was calibrated when 2 hours was
   also the cancellation point, so the two coincided. Under the attach wrapper a job
   can legitimately sit with no directory well past 2 hours, and these did. Use
   process liveness and open sockets instead.
2. **The job-management API is denied to this key.** `GET /api/v1/jobs` returns 403
   for both the collection and a single job id, so the attach script's pairing check
   — which prints the server's record of the job so an operator can confirm the id
   matches the arguments — never ran, in any attempt. Pairing here rests only on
   provenance: each job id was read from that gene's own log. Listing this account's
   jobs worked at ~08:50 UTC on 2026-12-07, per the entry above, so the scope was lost
   during that day. Until it is restored, a job id taken from anywhere less direct
   than its own log cannot be verified, and a wrong one would file one hypothesis'
   report under another's name.

No annotation action in this review depends on the unreturned result.

### Correction, 2026-12-30: the report did return, and the gap is NARROWING

The section above closes with the gap left **OPEN** with no run wired in. That was
true when it was written, at 03:00 UTC on 2026-12-08 when local polling was abandoned,
and it is no longer true. The job outlived the polling and its report was retrieved
later the same morning.

`plsC-hypotheses/kgap-plsc-s-enantiomer-rate/openscientist.md` carries
`start_time: '2026-12-08T05:47:26.388893'` and `duration_seconds: 2.06`. A
2.06-second call cannot have performed the analysis, so this is a retrieval of the job
that was already finished server-side — the same job the section above lists as
possibly still alive — about 2h47m after polling stopped. The retrieval is the payoff
of the attach-wrapper investigation those paragraphs document: the job was never
cancelled, so it was still there to collect.

**The pairing caution in point 2 above is answered for this report, without the
job-management API.** The 403 on `GET /api/v1/jobs` leaves the job id unverifiable,
and a wrong id would file one hypothesis' report under another's name. That risk does
not arise here, because the report's own frontmatter records what it was run on:
`template_variables` gives `gene: plsC`, `uniprot_accession: O07584` and
`hypothesis_slug: kgap-plsc-s-enantiomer-rate`, with the hypothesis text quoted in
full. The report identifies itself; the id is not load-bearing.

The (S)-enantiomer rate gap in `plsC-ai-review.yaml` is therefore
`status: NARROWING`, not OPEN, and the run is wired in as
`file:BACSU/plsC/plsC-hypotheses/kgap-plsc-s-enantiomer-rate/openscientist.md`. The
closing sentence above — that no annotation action depends on the unreturned result —
still holds: no action changed, only the gap's status and its boundary.
