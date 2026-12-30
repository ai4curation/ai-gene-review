# plsY (yneS, BSU18070; UniProt Q45064) — review notes

Part of projects/LIPID_DIVIDE.md (Part B, acyltransferases that accept both enantiomers).

## Sources and search record (2026-11-02)

- No deep-research provider key was available, so no `plsY-deep-research-<provider>.md` was generated.
- `just mod-description-deep-research BACSU plsY` was run: skipped, "no MOD provider configured for organism 'BACSU'".
- PubMed searches: "Palyzová glycerol phosphate enantiomers phospholipids bacteria" (4 hits; PMID:35767906 is the
  2022 J Chromatogr A paper cited by Rieche et al. as Palyzova et al. 2022); "Bacillus subtilis essential genes
  Kobayashi 2003" (PMID:12682299).
- Newly cached: PMID:35767906 (abstract only), PMID:12682299 (abstract only; gene lists are in the full text, not cached).
- Read: PMID:42286214 (Rieche 2026, full text), PMID:17645809 (Yoshimura 2007, full text), PMID:17557823
  (Paoletti 2007, abstract), PMID:19282621 (Hara 2008, abstract), the UniProt record, and the PTHR10434 PAINT
  file (for the plsC comparison).
- Not cached / not read: García-Domínguez & Devos 2026 (PMID:42965973); Palyzová et al. 2025 (PG stereoisomers in
  B. tequilensis, cited by Rieche); Lu et al. 2006/2007 (S. pneumoniae PlsY biochemistry).

## Function: acyl-phosphate:G3P acyltransferase (first acylation)

- PlsY is the GPAT of the PlsX/PlsY pathway: PlsX converts acyl-ACP to acyl-phosphate, and PlsY transfers the acyl
  group to the sn-1 position of G3P to give LPA [source: PMID:17557823 "plsY (yneS) (acyl-phosphate:glycerol-phosphate acyltransferase)"].
- Acyl donor specificity in B. subtilis membranes: [source: PMID:17557823 "PlsY was an acylphosphate-specific acyltransferase"].
- Genetic loss of activity: [source: PMID:19282621 "Membrane fractions from B. subtilis cells catalyzed palmitoylphosphate-dependent acylation of [14C]-labeled G3P to synthesize [14C]-labeled LPA, whereas those from DeltaplsY cells did not."] and [source: PMID:19282621 "The results indicate unequivocally that PlsY is an acyl-phosphate dependent GPAT."]
- In vivo block: [source: PMID:17645809 "no phospholipids were detectable in yneS-ts cells following a shift to the restrictive temperature"]; [source: PMID:17557823 "The inactivation of PlsY also blocked phospholipid synthesis"].
- Essentiality: the IPTG-dependent yneS strain YNESp fails to grow when depleted, and B. subtilis has no plsB
  [source: PMID:17645809 "Both plsX and yneS are essential for 1-acyl-G3P synthesis"]; [source: PMID:17645809 "our results demonstrate in vivo that the PlsX/Y pathway is essential for the growth of bacteria lacking plsB"].
  E. coli plsB rescues plsY repression [source: PMID:19282621 "growth arrests after repression of either a plsY homologue or a plsX homologue were overcome by expression of E. coli plsB"].
- G3P is a physiologically limiting substrate in vivo: the yneS-ts phenotype is suppressed by raising intracellular
  G3P (glpD loss, or G3P/glycerol in the medium) [source: PMID:17645809 "supplementation of the growth medium (LB) with 0.1% (w/v) G3P, or glycerol, complemented the yneS-ts phenotype"]. This is the only in vivo substrate evidence for
  either enantiomer, and it concerns G3P.
- Regulation: inhibited by acyl-CoA (UniProt, ECO:0000269 PMID:17557823). Two-hybrid suggests PlsX–PlsY
  association [source: PMID:19282621 "Two-hybrid examinations suggested that PlsY is associated with PlsX"] — not used for a
  GO term (protein-binding policy).

## Location

- Polytopic integral membrane protein: five predicted TM helices (UniProt FT TRANSMEM, ECO:0000255); "a membrane
  protein around 200 amino acids long" [PMID:17645809]. Activity resides in the membrane fraction [PMID:19282621].
  B. subtilis is a monoderm, so membrane = plasma membrane. Rieche: "Although PlsY is located in the membrane"
  [PMID:42286214].

## Stereochemistry (the lipid-divide question)

- In vitro, detergent: BsPlsY and EcPlsY acylate G1P and G3P at similar levels [source: PMID:42286214 "Remarkably, the addition of glycerol 3-phosphate, as well as glycerol 1-phosphate, resulted in the substantial production of LPA, with only minor differences in quantities over time."] [source: PMID:42286214 "it appears there is no major preference of either PlsY enzyme for G3P/G1P as substrate"].
- In vitro, liposome-reconstituted (closer to native): G3P clearly preferred, and more so for the Bacillus enzyme
  [source: PMID:42286214 "However, the levels of (R)-LPA (containing a G3P lipid backbone) were significantly higher compared to the levels of (S)-LPA, a difference that was not observed for the enzyme in detergent"] [source: PMID:42286214 "Again, the levels of produced (R)-LPA were significantly higher than (S)-LPA, but to a much lesser extent as for the Bacillus enzyme."] (for EcPlsY). No kinetic constants were measured [source: PMID:42286214 "proper kinetic analysis is required"].
- In vivo observation (Řezanka lab only): G1P and G3P detected in B. subtilis and other Gram-positives, and "the
  presence of both enantiomers in the glycerol backbone of some molecular species of PG was revealed"
  [PMID:35767906]. The 4:1 G3P:G1P ratio in that abstract refers to the glycerol phosphates detected, not explicitly
  to the PG backbone; Rieche summarise it as 4:1 to 3:1 for membrane backbones. Abstract only; method details (and
  whether headgroup glycerol was excluded — PG's headgroup glycerol is itself sn-1-linked) could not be checked
  beyond "enzymatic cleavage by phospholipase C". Not independently replicated by another group.
- Inference by Rieche: [source: PMID:42286214 "As in this microorganism, PlsY is its sole GPAT, the observed in vivo heterochirality is in line with our in vitro observations."]. "In line with" is not a demonstration.
- G1P source: B. subtilis AraM/EgsA is the only known G1PDH; it supplies G1P for heptaprenylglyceryl phosphate (PcrB).
  Rieche note G1P biosynthesis routes are incompletely known [source: PMID:42286214 "At present, there is no other mechanism of G1P biosynthesis known"]. No araM knockout or overexpression has been tested for PG backbone chirality.

### Judgement (in vivo vs promiscuity)

Applying the ENZYME_SPECIFICITY tiers: G1P acylation by BsPlsY is not noise-level (near G3P levels in detergent),
so it is not the REMOVE tier. But its physiological use is unshown: (1) the membrane-reconstituted assay shows a
significant G3P preference for the Bacillus enzyme, (2) the only in vivo substrate evidence (yneS-ts suppression)
is for G3P, (3) the in vivo heterochirality rests on one lab's abstract-level report, and (4) the G1P pool feeding
PlsY is unidentified. The logical chain "G1P-backbone PG exists + PlsY is the sole GPAT → PlsY acylates G1P in
vivo" is sound if premise 1 holds, and it is the most parsimonious explanation, but premise 1 is unreplicated.

Decision: propose a GO term (acyl-phosphate glycerol-1-phosphate acyltransferase activity) because GO cannot
currently record even the direct in vitro result (an IDA-quality observation for two orthologs), but do NOT put it
in core_functions and do NOT add a NEW annotation. Record the in vivo question as a BIOLOGY knowledge gap. If an
araM/G1P-dependence experiment confirms G1P-backbone lipids pass through PlsY, the term would become a genuine
secondary (KEEP_AS_NON_CORE-level) function.

## GOA rows (5)

- GO:0043772 IEA (UniRule): ACCEPT, matches the experimentally established reaction.
- GO:0005886 IBA and IEA: ACCEPT (5 TM helices; activity in membrane fraction; monoderm).
- GO:0008654 IEA, GO:0006644 IEA: MODIFY to GO:0006654 phosphatidic acid biosynthetic process (PlsY catalyses the
  first acylation on the way to PA; precise process supported by knockouts).

## OpenScientist attempt log, 2026-11-26/27 (gap not wired)

The first knowledge gap here — whether PlsY acylates sn-glycerol 1-phosphate in the
living cell — was submitted to OpenScientist three times as
`kgap-plsy-g1p-in-vivo` and produced no report. The gap is therefore still
unwired, and this note exists so the attempt is not silently repeated.

- Attempt 1 (2026-11-26 ~18:50): killed as collateral when the session worker
  restarted at ~20:20. Not a job fault. The two genes submitted alongside it,
  ASPFU/hmg2 and BRUMA/bma-ben-1, had already completed and their reports survived
  the restart intact.
- Attempt 2 (20:20): ran 2 h 07 m with no output directory ever created, past its
  own `--param timeout=7200`, and was killed.
- Attempt 3 (22:28): ran 2 h 00 m with no output directory, same signature, killed.

Two hangs in a row on the same prompt, while eight other genes submitted through
the identical wrapper in the same session completed in 30–50 minutes, suggested at
the time that the cause was specific to this prompt or gene. **That attribution was
wrong and is withdrawn.** A later batch (BACSU/plsC, CHLRE/MITH1, CANAL/CYB5,
submitted 2026-11-27 00:32) hung identically, all three reaching 2 h 01 m with no
output directory. The last OpenScientist report to arrive in this campaign was
BRUMA/bma-ben-1 at 2026-11-26 19:52:41; every submission after that time has
returned nothing. As of 2026-11-27 04:38 that is **six runs across five genes over
8 h 45 m**: plsY twice, then plsC, MITH1 and CYB5 together, then a single plsC
canary launched at 02:37 purely to detect recovery, which also reached 2 h 01 m with
no output directory. Since 256 runs had succeeded before the cutoff, the cause is the
submission path or the remote service, not this gene. A fourth plsY attempt was not
made, and it would not have helped.

Probing stopped after the canary. Each attempt costs about two hours of wall clock
and returns nothing, so the trigger for resuming should be the service being fixed,
not elapsed time. Two of the three stranded batch-63 gaps were instead addressed by
local reproducible sequence analysis, which is recorded in
`genes/CANAL/CYB5/CYB5-bioinformatics/` and `genes/CHLRE/MITH1/MITH1-bioinformatics/`;
both gaps correctly remain OPEN. The plsC gap was not amenable to that, since it turns
on published kinetics and an in-situ-substrate confound rather than on sequence.

Operational notes for whoever picks this up:

- The attach wrapper cannot give up. `_poll_until_done` is patched to poll without a
  deadline and `_cancel_job` is a no-op, so when a remote job ends or hangs the
  wrapper keeps polling indefinitely and the local process stays alive at ~0% CPU.
  Near-zero local CPU is normal for every run and is *not* a stall signal.
- The usable stall test in this campaign is the output directory: every successful
  run created `GENE-hypotheses/<slug>/` when it wrote its report, so no directory
  after ~2 hours means hung.
- The hypothesis text used is preserved in the session scratchpad as `hyp_plsY.txt`;
  it asks for PlsY's Km for each glycerophosphate enantiomer set against the measured
  cellular pools, to test whether the heterochiral lipid fraction is supply-limited
  rather than specificity-limited. That framing is worth keeping on a retry; the
  carried-forward numbers are the ~6 µM G1P pool and 4:1 enantiomer ratio established
  by the `kgap-egsa-ara-operon-coupling` run on BACSU/egsA.
- **The service recovered on 2026-12-07.** The outage recorded above had a clean
  cutoff after 2026-11-26 19:52:41, and the note above says the resume trigger is a
  repair rather than elapsed time, so it was checked rather than assumed. Listing the
  account's jobs on 2026-12-07 at ~08:50 UTC returns 69 completed of 100 listed, with
  completions throughout that morning (jobs created 06:03 and 07:05 finishing 06:46 to
  08:09), so jobs are being accepted and returning reports again. Two cautions before
  relaunching this gap. The server-side concurrency limit is about two, and both slots
  were taken by an unrelated disease-template campaign on the same API key (one
  running, one queued), so submissions now will sit in the queue behind it; and 29 of
  the 100 listed jobs are `cancelled`, which is the signature of the client-side
  deadline cancelling queued work, so use the attach wrapper's bounded poll rather
  than a plain run. The four gaps parked by the outage (BACSU plsY, BACSU plsC,
  CHLRE MITH1, CANAL CYB5) are still OPEN and their hypothesis texts and launch
  commands were preserved for one-line resubmission.

## OpenScientist attempts on `kgap-plsy-g1p-in-vivo` (2026-12-07)

Three submissions were made after the service recovered. None returned a report, so
this gap stays **OPEN** with no run wired into the review.

- **Attempts 1 and 2** used the full hypothesis preserved from the parked batch:
  PlsY's Michaelis constants for each glycerophosphate enantiomer set against the
  measured cellular pools, plus the downstream committing step and the lipid-ratio
  consistency check. Attempt 2 ended with `openscientist: job did not finish within
  7200s; job ac0b9f63-a08e-4b5d-8048-af921ff780b4 has been cancelled`.
- **Attempt 3** narrowed the prompt to the Km-versus-pool comparison alone, with the
  downstream enzyme, the committing step and the lipid-ratio arithmetic explicitly
  excluded, and `max_iterations=2` instead of 3. It ended identically: job
  `d9b42f16-4ee4-49c4-ab7f-aa9ad3cbc385`, cancelled at 7200s.

Two conclusions worth recording for anyone who returns to this gap.

1. **Breadth was not the binding constraint.** Attempt 3 was designed to test exactly
   that, by cutting the question to a single arithmetic comparison and halving the
   iteration budget. It timed out at the same point, so the cost sat somewhere other
   than the number of sub-questions asked.
2. **There is no timeout headroom left.** 7200s is the maximum the client accepts
   (`OpenScientistParams.timeout` is bounded by `le=7200`), so a fourth attempt
   cannot be given more time, only a different question. The recipe injects
   `--param timeout=7200` already.

The framing remains the right one for a later attempt: the carried-forward numbers
are a ~6 µM glycerol-1-phosphate pool out of a ~30 µM combined pool at a 4:1 ratio of
the 3-phosphate to the 1-phosphate enantiomer, established by the
`kgap-egsa-ara-operon-coupling` run on BACSU/egsA. No annotation action in this review
depends on the unreturned result: the in vivo status of the glycerol-1-phosphate
reaction was already recorded as unresolved, and nothing here changes it.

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
true when it was written, at 03:00 UTC on 2026-12-08 when local polling was
abandoned, and it is no longer true. The job outlived the polling and its report was
retrieved later the same morning.

`plsY-hypotheses/kgap-plsy-g1p-in-vivo/openscientist.md` carries
`start_time: '2026-12-08T05:47:14.335409'` and `duration_seconds: 1.26`. A 1.26-second
call cannot have performed the analysis, so this is a retrieval of the job that was
already finished server-side — the same job the section above lists as possibly still
alive — about 2h47m after polling stopped. The retrieval is the payoff of the
attach-wrapper investigation those paragraphs document: the job was never cancelled,
so it was still there to collect.

**The pairing caution in point 2 above is answered for this report, without the
job-management API.** The 403 on `GET /api/v1/jobs` leaves the job id unverifiable,
and a wrong id would file one hypothesis' report under another's name. That risk does
not arise here, because the report's own frontmatter records what it was run on:
`template_variables` gives `gene: plsY`, `uniprot_accession: Q45064` and
`hypothesis_slug: kgap-plsy-g1p-in-vivo`, with the hypothesis text quoted in full.
The report identifies itself; the id is not load-bearing.

The glycerol-1-phosphate-in-vivo gap in `plsY-ai-review.yaml` is therefore
`status: NARROWING`, not OPEN, and the run is wired in as
`file:BACSU/plsY/plsY-hypotheses/kgap-plsy-g1p-in-vivo/openscientist.md`. The second
gap in that file, on the source of sn-glycerol 1-phosphate, is a different question
and remains `OPEN`. The closing sentence above — that no annotation action depends on
the unreturned result — still holds: no action changed, only the gap's status and its
boundary.
