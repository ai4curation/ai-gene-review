# Shadow log: go-annotation 6733

InterPro2GO issue on IPR002130 and IPR024936, the cyclophilin-type
peptidyl-prolyl cis-trans isomerase domain and family entries.

## 2026-12-14 — blinding and what was read

The issue is prospective and still open. Read with
`just show-shadow-issue 6733 --as-of 2026-12-14T08:17:43Z`. At that snapshot the
thread held only the opening post, one label event and three assignment events:
no comments, so the shadow is **BLIND** in substance even though the snapshot was
taken at the thread level rather than opening-post-only.

The opening post asks, of two InterPro entries that map to `GO:0003755`
peptidyl-prolyl cis-trans isomerase activity and `GO:0000413` protein
peptidyl-prolyl isomerization, whether "the MF and BP terms need to be removed
from these entries". Its grounds are that eight named Drosophila proteins
(CG5071, CG15767, CG3492, CG32236, CG30350, Cyp40, Ppil4, CG3511) do not have
intact catalytic domains, that IPR002130 is described by InterPro as "the core
β-barrel cyclophilin-like domain" rather than as the catalytic domain, and that
IPR024936's own abstract says the family includes the inactive PPIL2.

The post links a PLoS Biology paper by DOI. That resolves to PMID:20676357,
which is cached here with full text and is already used in this repository's
CWC27 review, so the issue's own evidence was available to work from.

## Prior work in this repository, recorded before changing anything

`genes/human/CWC27/CWC27-ai-review.yaml` already adjudicates a `NOT|enables`
`GO:0003755` row on an inactive cyclophilin, accepting it on the strength of the
same paper (commit 8b87c39aea, 2026-10-15). That conclusion was read before this
work was done, so `saw_prior_work` is true. Six further reviewed cyclophilins
carry IEA rows citing IPR002130 (`genes/rat/Ppia`, `genes/rat/Ppid`,
`genes/human/PPIB`, `genes/yeast/CPR4`, `genes/yeast/CPR6`, `genes/yeast/CPR7`),
and none of those reviews questions the mapping. Both facts make the work less
independent than it looks and are recorded as `prior_work`.

## What was done

A reproducible residue analysis, `analysis/cyclophilin_active_site.py`, with its
write-up in `analysis/RESULTS.md`. Each protein's cyclophilin domain is cut out
at the PPIase domain boundaries UniProt annotates, then aligned to the domain of
human PPIA (P62937). The reference active site is the one the paper defines:
"The active site of the cyclophilin family includes the invariant catalytic
arginine (Arg55) and a highly conserved mixture of hydrophobic, aromatic, and
polar residues including Phe60, Met61, Gln63, Ala101, Phe113, Trp121, Leu122, and
His126" (PMID:20676357).

Two deliberate guards, both of which earned their place:

- **Register check.** A call is reported as unresolved unless the aligned window
  around it is gap-free on both sides. An earlier run that aligned the short PPIA
  reference against whole multi-domain proteins produced a confident "catalytic
  arginine retained" for four of the Drosophila proteins which the windows showed
  to be out of register. Those are now unresolved rather than retained.
- **Controls of known activity.** The paper assayed the human family, so the
  active and inactive members are known. They come out right, and the specific
  divergent residues the paper names — Tyr389 in PPIL2, Glu122 in SDCCAG-10 — fall
  out of the computation without being supplied to it. Active PPID carries His141
  at the Trp121 position, which is why histidine counts as tolerated there.

A first pass also mis-resolved CG5071 to Q9VBP7, an entry carrying the gene name
but only the B-box and RING part and no cyclophilin domain; the cyclophilin-
bearing entry is Q8IMS5.

## Diagnosis

**The complaint is right about most of the proteins and wrong about the
remedy.**

Right about the proteins: seven of the eight are catalytically compromised.
CG5071 replaces the catalytic arginine with glutamine, Ppil4 with threonine
(matching its human ortholog, of which the paper says "Additionally, PPIL4 does
not possess the otherwise strictly conserved Arg55"), and Cyp40 with lysine.
CG3492, CG15767, CG32236 and CG30350 all substitute the Trp121 gatekeeper, which
is the position the paper makes diagnostic.

Wrong about one protein: **CG3511 (Q7KVG0) matches PPIA at all nine active-site
positions.** The post's "None of the listed fly genes/proteins have intact
catalytic domains" is not what the sequence shows for this member, which InterPro
also classifies as Cyclophilin A-like.

Wrong about the remedy, on three independent grounds:

1. **Scale.** IPR002130 has 107,704 UniProtKB members and IPR024936 has 37,435.
   Both are carried by human PPIA, the prototype, which has its own IDA evidence
   for the activity and an EC number. Removing the terms to correct four
   InterPro2GO rows would strip the correct annotation from the cyclophilin
   enzyme class.
2. **IPR024936 is not the source.** Checked in QuickGO against a validated
   positive control: every one of the eight proteins receives `GO:0003755` citing
   IPR002130, and none cites IPR024936. Among the human cyclophilins IPR024936 is
   carried by PPIA, PPIH and PPIL3, all active, and by none of PPIL2, CWC27,
   PPIL6 or PPIL4 — the opposite of what the entry's quoted abstract implies.
   Removing the term from it would change nothing complained of.
3. **Only four of the seven rows are InterPro2GO rows.** Cyp40, Ppil4 and CG3511
   carry `GO_REF:0000120`, the UniProt automatic pipeline, citing EC 5.2.1.8 and,
   for Ppil4, a UniRule. Editing interpro2go would not remove them.

A fourth observation, minor: the `GO:0000413` half of the complaint is not
visible in the data. The mapping exists in interpro2go, but no protein in the
issue carries the term, and across GOA it has roughly 50 annotations, none with
evidence code `ECO:0000256`, so whatever is done to that mapping changes nothing
in practice. It is not a candidate for withdrawal on the merits either: the
process term is true of an active cyclophilin, so it belongs under the same
restriction as `GO:0003755`.

The natural alternative remedy — repoint the terms to a more specific entry —
does not work either. `IPR020892`, the conserved-site entry built on PROSITE
PS00170, is carried by the experimentally inactive PPIL2 and CWC27 and is absent
from the fully intact CG3511; `IPR044666` Cyclophilin A-like is likewise carried
by PPIL2 and CWC27. **No existing InterPro signature separates catalytically
competent from incompetent cyclophilins.**

## What we propose

Restrict rather than remove: `rules/curated/CR-0013.yaml` keeps `GO:0003755` and
`GO:0000413` for IPR002130 while excluding the two sub-groups InterPro can
separate — IPR035538, the PPIL4-like clade that lost the catalytic arginine
(3,315 members), and the cyclophilin-domain members of IPR029488 Hemingway/CFA97
(162 members, containing CG32236 and CG30350). The rule keeps 104,227 of 107,704
members and drops 3,477.

The rule is deliberately partial, and the gap is stated in it: CG5071, Cyp40,
CG3492 and CG15767 cannot be excluded by any condition, because no signature
separates them from active members, and the rule still assigns the activity to
the three experimentally inactive human cyclophilins PPIL2, CWC27 and PPIL6.
Closing that needs new InterPro child entries for the PPIL2-like, CWC27-like,
PPIL6-like and CG3492-like clades, which is a request to InterPro rather than
something a mapping condition can express. Until then those seven annotations
remain wrong and belong in per-gene reviews.

The IPR029488 exclusion was first argued from CG32236 and CG30350 alone. Scored
across all 162 members, the Trp121 gatekeeper is placed for 144 and substituted
in every one, while the catalytic arginine is mostly kept, so the exclusion
stands on the gatekeeper.

Leave IPR024936 alone.

## What remains

- Per-gene reviews for the four proteins the rule does not reach. Not started;
  none of the eight has a gene folder here.
- Whether the catalytic arginine is genuinely absent from CG15767, CG32236 and
  CG30350 is unresolved: pairwise alignment does not place that column in
  register, and a profile alignment against Pfam PF00160 would settle it. The
  IPR029488 exclusion no longer depends on it.
- Whether any of the seven compromised proteins has been assayed was not
  investigated; the verdicts rest on sequence plus the human orthologs' measured
  activity.
