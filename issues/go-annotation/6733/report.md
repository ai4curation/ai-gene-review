# go-annotation 6733 shadow rating report

## The issue

InterPro2GO issue, prospective, closed 2026-12-18. The reporter asked whether `InterPro:IPR002130`
(Cyclophilin-type peptidyl-prolyl cis-trans isomerase domain) and `InterPro:IPR024936` (the corresponding
family entry) should have their mappings to `GO:0003755` peptidyl-prolyl cis-trans isomerase activity and
`GO:0000413` protein peptidyl-prolyl isomerization removed, on the grounds that eight named Drosophila
proteins (CG5071, CG15767, CG3492, CG32236, CG30350, Cyp40, Ppil4, CG3511) lack intact catalytic domains,
that IPR002130's own abstract calls it "the core β-barrel cyclophilin-like domain" rather than the
catalytic site, and that IPR024936's abstract names RING-ligase PPIL2 (an experimentally inactive
cyclophilin) as a member. This is a `MAPPING_RULE` issue: the work product is a curated rule or a mapping
removal.

## The approach taken

Blind (opening post only, no comments at the time). The worker had read, and records as `prior_work`,
`genes/human/CWC27-ai-review.yaml` (already accepts a `NOT|enables GO:0003755` IDA row on an inactive
cyclophilin using the same paper this issue links, PMID:20676357) and the rat Ppia/Ppid reviews (already
endorse the IPR002130 mapping for active members). So the work was not a cold start, though it goes well
beyond restating that prior conclusion.

The worker built a reproducible residue analysis (`analysis/cyclophilin_active_site.py`,
`analysis/RESULTS.md`): each protein's cyclophilin domain is cut at UniProt's annotated PPIase domain
boundaries, aligned pairwise to human PPIA's domain, and scored against the nine active-site positions
PMID:20676357 defines (Arg55, Phe60, Met61, Gln63, Ala101, Phe113, Trp121, Leu122, His126 in PPIA
numbering). It ran this against seven assayed controls from the paper plus two unassayed ones, recovering
the paper's own findings (which clades are active/inactive) without being fed them, then against the eight
named Drosophila proteins, then at scale (162 members) against the candidate InterPro sub-entries
considered as an exclusion condition.

## What upstream did

The InterPro curator (sarach06), comment:7837369543, 2026-12-18T10:14:52Z: "I have removed the terms from
these entries. I updated the description in IPR024936, as it doesn't include RING-type E3 ubiquitin-protein
ligase PPIL2 (it is actually in IPR044666, which doesn't have GO terms). These changes will be available in
the next InterPro release (1120.0)." This is a full removal of GO:0003755/GO:0000413 from **both**
IPR002130 and IPR024936, plus an abstract correction -- not a narrowing of either mapping, and not
restricted to IPR002130 alone.

Downstream check, 2026-12-18: the live InterPro API (`entry/interpro/IPR002130`, `entry/interpro/IPR024936`)
still returns the pre-fix `go_terms` for both entries, under `InterPro-Version: 111.0` (released
2026-11-05). This matches the curator's own statement that the fix ships in the next release, not yet
public. Scored `downstream: PENDING_RELEASE`.

## The rating

- **triage: AGREE.** `MAPPING_RULE`, in scope -- uncontroversial.
- **diagnosis: AGREE.** The worker and the curator agree on the underlying premise: the domain entries
  attach the catalytic GO terms to some members that have lost the active site. I independently recomputed
  two of the worker's key residue calls directly from UniProt's raw sequences (not trusting the worker's
  reported numbers): Q7KVG0 (CG3511) has Arg at position 525, Phe at 530, Met at 531, Gln at 533, Ala at
  571, Phe at 583, Trp at 591, Leu at 592, and His at 596 -- all nine of the worker's claimed intact
  active-site positions, exactly as reported. Q8IMS5 (CG5071) has Gln at position 565, matching the
  worker's claim that this protein has lost the catalytic arginine (replaced by Gln565). Both checks used
  the live UniProt FASTA records, independently indexed by hand, not copied from the worker's output. A
  UniProt lookup for Q7KVG0 also confirms its `GO:0003755` row is sourced `IEA:UniProtKB-EC`, consistent
  with the worker's claim that this row comes from the EC-based automatic pipeline (GO_REF:0000120) rather
  than interpro2go. `just validate-quotes` on `issue.yaml` and `rules/curated/CR-0013.yaml` reports 11/11
  quotes verified, 0 failures.
- **actions: DISAGREE.** The worker's primary recommendation (`rules/curated/CR-0013.yaml`) was
  `RESTRICT_MAPPING`: keep `GO:0003755`/`GO:0000413` on IPR002130 for 104,227 of its 107,704 members,
  excluding only the two sub-clades InterPro can separate (IPR035538, the PPIL4-like clade; the
  cyclophilin-domain members of IPR029488 Hemingway/CFA97), and `NO_ACTION` on IPR024936 ("leave this entry
  alone... its checkable human members are all active enzymes"). The curator instead removed both terms
  from IPR002130 **and** removed GO:0003755 from IPR024936, i.e. full withdrawal from both entries. This
  is a genuine, substantive disagreement, not a near-miss.
- **harm: NONE.** `CR-0013` is `status: PROPOSED`, a repository artifact, not a change pushed upstream, and
  it explicitly states its own remaining gap (three experimentally inactive human cyclophilins and four of
  the eight named Drosophila proteins are not reachable by any InterPro condition and still need per-gene
  review) rather than overclaiming completeness.
- **added_value: SUBSTANTIAL.** Findings the curator's one-paragraph reply does not engage with, and that I
  verified rather than took on faith: (1) CG3511's active site is fully intact -- the issue's "none of the
  listed proteins have intact catalytic domains" does not hold for this member; (2) IPR024936 sources none
  of the eight complained-of annotations (checked in QuickGO against a validated positive control) and its
  checkable human members (PPIA, PPIH, PPIL3) are all active enzymes, so removing its GO terms does not fix
  anything in the complaint and risks losing correct electronic annotations on active members with no other
  evidence line; (3) three of the seven relevant rows (Cyp40, Ppil4, CG3511) are GO_REF:0000120 rows from
  the UniProt EC/UniRule pipeline, not interpro2go, so the curator's interpro2go-only fix would not have
  reached them even if it had been narrower; (4) no existing InterPro signature (checked: IPR020892,
  IPR044666) separates active from inactive cyclophilins, which is why a clean repoint was not available as
  a third option.

## Outcome

`DISCORDANT_FLAG_FOR_REVIEW`. The disagreement is on the scope of the remedy, not on the underlying
biology, and it rests on verified, independently-checkable facts (IPR024936 is not the source of any
complained annotation; the prototype PPIA, and presumably other correctly-annotated members of both
entries, have or may have no other evidence line for GO:0003755 once the domain-based mapping is withdrawn).
This looks like a case worth a maintainer's judgment rather than either "the worker was wrong" or "the
worker matched the curator": the curator's fix is simpler and fully resolves the literal complaint, but the
worker's narrower, partial restriction is arguably the more proportionate response to the evidence both
sides had, and the curator's reply does not show that the proportionality argument was considered.

## What the worker missed

Nothing structural was missed; the two explicit open items in `shadow.md` (whether CG15767/CG32236/CG30350
truly lack the catalytic arginine, versus the alignment failing to place it; whether any of the seven
compromised proteins has been directly assayed) remain open and are correctly flagged rather than guessed
at.

## Confounds

- `saw_prior_work: true` -- the CWC27, Ppia and Ppid reviews were read before concluding. This is recorded
  honestly and the additional analysis (the residue computation, the CG3511 refutation, the GO_REF sourcing
  breakdown) clearly exceeds what that prior work established.
- The issue is `PROSPECTIVE` and BLIND at the opening-post snapshot; the opening post gives no hint that the
  eventual fix would go further (full removal from both entries) than the evidence seemed to warrant, so the
  worker could not have anticipated the disagreement.

## Cost

Shadow work ran 2026-12-14T08:17:43Z to 2026-12-14T09:05:00Z (~47 minutes wall time per `issue.yaml`); token
cost not recorded in the available files.
