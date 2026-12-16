# Cyclophilin active sites and the IPR002130 / IPR024936 GO mappings

Analysis supporting the shadow work on go-annotation 6733, which asks whether
`InterPro:IPR002130` (Cyclophilin-type peptidyl-prolyl cis-trans isomerase
domain) and `InterPro:IPR024936` (Cyclophilin-type peptidyl-prolyl cis-trans
isomerase) should keep their InterPro2GO mappings to `GO:0003755` peptidyl-prolyl
cis-trans isomerase activity and `GO:0000413` protein peptidyl-prolyl
isomerization.

Reproduce with `uv run python cyclophilin_active_site.py`. Sequences, domain
boundaries and counts are fetched live; nothing here is hardcoded.

## Method

Each protein's cyclophilin domain is cut out using the PPIase domain boundaries
UniProt annotates on that entry, then aligned pairwise (global, BLOSUM62) to the
cyclophilin domain of human PPIA (P62937, domain 7..163). Aligning domain to
domain rather than domain to whole protein keeps the alignment in register for
the multi-domain members.

The reference active site is taken from PMID:20676357, which defines it as
"the invariant catalytic arginine (Arg55) and a highly conserved mixture of
hydrophobic, aromatic, and polar residues including Phe60, Met61, Gln63, Ala101,
Phe113, Trp121, Leu122, and His126".

Each call carries a register check: the ±4 aligned window must be gap-free on
both sides, otherwise the call is reported as **unresolved** rather than as a
loss, since a misaligned column is indistinguishable from a substitution.

The verdict is read in order: catalytic Arg55 unresolved or lost, then the
Trp121 gatekeeper unresolved or substituted by anything but His, and only then
the count of retained positions, where 7 of 9 or more is ACTIVE_SITE_INTACT and
fewer is ACTIVE_SITE_DEGRADED.

Controls are run alongside, so that a failure of the method as a whole would
show up as controls scoring wrongly rather than as a confident wrong answer
about the query set. Seven of them were assayed in PMID:20676357; human PPIL4 is
the paper's own prediction, and Drosophila Cyp1 is a reference fly cyclophilin
that the paper did not assay.

Every call, with each protein's InterPro cross-references, is in
`active_site_calls.json`; the IPR029488 subset is in `cfa97_subset_calls.json`.

## Controls behave correctly

| Protein | Status | Retained | Verdict |
|---|---|---|---|
| human PPIA (P62937) | active, assayed | 9/9 | ACTIVE_SITE_INTACT |
| human PPIB (P23284) | active, assayed | 9/9 | ACTIVE_SITE_INTACT |
| human PPID (Q08752) | active, assayed | 8/9 | ACTIVE_SITE_INTACT |
| human PPIF (P30405) | active, assayed | 9/9 | ACTIVE_SITE_INTACT |
| human PPIL2 (Q13356) | inactive, assayed | 7/9 | GATEKEEPER_DIVERGENT (Tyr389) |
| human CWC27 (Q6UX04) | inactive, assayed | 7/9 | GATEKEEPER_DIVERGENT (Glu122) |
| human PPIL6 (Q8IXY8) | inactive, assayed | 4/9 | GATEKEEPER_DIVERGENT (Tyr266) |
| human PPIL4 (Q8WUA2) | predicted inactive by the paper | 3/9 | CATALYTIC_ARG_LOST (Asn44) |
| Dmel Cyp1 (P25007) | not assayed in the paper | 9/9 | ACTIVE_SITE_INTACT |

PMID:20676357 reports that "Three cyclophilins neither bound cyclosporin nor
tetrapeptide: PPIL2, PPIL6, and SDCCAG-10", and that "they are, along with
PPIL4, the only isoforms that substitute the residue Trp121 with a non-histidine
residue". The alignment recovers exactly those substitutions, and the specific
residues the paper names — Tyr389 in PPIL2 and Glu122 in SDCCAG-10/CWC27 — come
out of the computation without being supplied to it. Active PPID carries His141
at the Trp121 position, which is why histidine is tolerated there.

All seven assayed controls score as the paper found them. Two consequences for
the question at hand. The active-site read is a usable proxy for catalytic
competence in this family. And the human cyclophilin class
is overwhelmingly catalytically active: the inactive members are a named
minority of four.

## The eight Drosophila proteins in the issue

| Gene | Accession | Domain | Retained | Verdict |
|---|---|---|---|---|
| CG5071 | Q8IMS5 | 517..675 | 0/9 | CATALYTIC_ARG_LOST (Gln565) |
| CG15767 | Q9W473 | 213..369 | 0/9 | CATALYTIC_SITE_UNRESOLVED |
| CG3492 | Q9W170 | 261..403 | 2/9 | GATEKEEPER_DIVERGENT (Ile361) |
| CG32236 | Q7KV46 | 238..383 | 0/9 | CATALYTIC_SITE_UNRESOLVED |
| CG30350 | A1Z7J3 | 223..354 | 0/9 | CATALYTIC_SITE_UNRESOLVED |
| Cyp40 | A4V1R6 | 18..182 | 4/9 | CATALYTIC_ARG_LOST (Lys73) |
| Ppil4 | Q9XYZ6 | 6..161 | 3/9 | CATALYTIC_ARG_LOST (Thr44) |
| **CG3511** | **Q7KVG0** | **480..635** | **9/9** | **ACTIVE_SITE_INTACT** |

Notes on individual calls:

- **CG5071** resolves to Q8IMS5, not to the shorter entries carrying the same
  gene name: of the four, only Q8IMS5 cross-references IPR002130, while Q9VBP7
  and A0A0B4K7U6 carry only the B-box and RING part and so never receive the
  mapping. Q8IMS5 is a RING-plus-cyclophilin protein, the architecture of human
  PPIL2, one of the three experimentally inactive human cyclophilins.
- **Ppil4** substitutes the catalytic arginine with threonine, matching its human
  ortholog, of which the paper says "Additionally, PPIL4 does not possess the
  otherwise strictly conserved Arg55 (there is an asparagine at the equivalent
  position), so it is not surprising that this isoform does not show activity
  against standard substrates."
- **Cyp40** substitutes the catalytic arginine with lysine (Lys73) and the
  gatekeeper with asparagine (Asn140), in a window that is in register. Its human
  ortholog PPID retains Arg75 and is active, so this is a lineage-specific
  divergence rather than a family-wide one.
- **CG15767, CG32236 and CG30350** are too divergent for the alignment to place
  the catalytic arginine reliably, so no call is made there. Their gatekeeper
  positions do resolve and are substituted in all three (Val327, Val342, Val326),
  with arginine replacing His126 in each. CG32236 and CG30350 are members of
  IPR029488 Hemingway/CFA97, a cilia and sperm-flagellum family.
- **CG3511 contradicts the issue's premise.** Its domain matches PPIA at all nine
  active-site positions (Arg525, Phe530, Met531, Gln533, Ala571, Phe583, Trp591,
  Leu592, His596). The issue states that "None of the listed fly genes/proteins
  have intact catalytic domains"; for this protein that is not what the sequence
  shows.

So seven of the eight are catalytically compromised, which is the substance of
the complaint, but the list is not uniform and one member looks like a competent
enzyme.

## Where the annotations actually come from

QuickGO, checked 2026-12-14. The query form was validated against a positive
control first (UniProtKB:P62937 with GO:0003755 returns 8 annotations), because
a malformed QuickGO query returns a clean and entirely false absence.

| Accession | GO:0003755 row | Source cited |
|---|---|---|
| Q8IMS5 CG5071 | IEA GO_REF:0000002 | InterPro:IPR002130 |
| Q9W170 CG3492 | IEA GO_REF:0000002 | InterPro:IPR002130 |
| Q7KV46 CG32236 | IEA GO_REF:0000002 | InterPro:IPR002130 |
| A1Z7J3 CG30350 | IEA GO_REF:0000002 | InterPro:IPR002130 |
| A4V1R6 Cyp40 | IEA GO_REF:0000120 | InterPro:IPR002130, EC 5.2.1.8 |
| Q9XYZ6 Ppil4 | IEA GO_REF:0000120 | InterPro:IPR002130, EC 5.2.1.8, UniRule UR001029760 |
| Q7KVG0 CG3511 | IEA GO_REF:0000120 | ARBA00028383, InterPro:IPR002130, EC 5.2.1.8 |
| Q9W473 CG15767 | not returned | query returned no result object; unresolved |

Three findings here bear directly on the requested fix.

1. **No row cites IPR024936.** Every one of these annotations is sourced from
   IPR002130. Among the human cyclophilins, IPR024936 is carried by PPIA, PPIH
   and PPIL3 and not by PPIL2, CWC27, PPIL6 or PPIL4, and none of the eight
   Drosophila proteins carry it. Removing GO:0003755 from IPR024936 would
   therefore change none of the annotations complained of, while affecting 37,435
   UniProtKB members whose checkable representatives are all active enzymes.
2. **Three of the seven rows are not InterPro2GO rows at all.** Cyp40, Ppil4 and
   CG3511 carry GO_REF:0000120, the UniProt automatic pipeline, which cites
   EC 5.2.1.8 and, for Ppil4, a UniRule as well. Editing interpro2go would not
   remove them. Only four rows (CG5071, CG3492, CG32236, CG30350) are
   GO_REF:0000002 rows that the requested change would actually reach.
3. **The GO:0000413 half of the complaint is not visible in GOA.** The mapping
   `IPR002130 > GO:0000413` is present in the interpro2go file, but no protein in
   the issue carries GO:0000413, and across all of GOA the term has roughly 50
   annotations, none with evidence code ECO:0000256. The automatic mapping
   appears to produce no annotations at all, so whatever is done to it changes
   nothing in the data. It is not a candidate for removal on the merits either:
   the process term is true of an active cyclophilin, so it belongs under the
   same restriction as GO:0003755, not under a withdrawal.

## No signature separates active from inactive cyclophilins

The obvious remedy would be to move the terms to a more specific entry. The
candidates do not work:

| Entry | Inactive members present | Active members absent |
|---|---|---|
| IPR020892 (conserved site, PROSITE PS00170) | PPIL2, CWC27 | CG3511, Cyp40 |
| IPR044666 (Cyclophilin A-like) | PPIL2, CWC27 | — |
| IPR035538 (PPIL4-like cyclophilin domain) | none beyond the PPIL4 clade | — |

IPR020892 is neither necessary nor sufficient: it is carried by the two
experimentally inactive cyclophilins PPIL2 and CWC27, and is missing from
CG3511, whose active site is fully intact. IPR044666 has the same problem.
Only IPR035538 is clean, and it covers just the PPIL4 clade.

IPR029488 Hemingway/CFA97 is a family of 3,465 members; its human members
(CFAP97, CFAP97D1, CFAP97D2) carry no cyclophilin domain at all, so the entry is
not about cyclophilins. Its intersection with IPR002130 is 162 members, among
them CG32236 and CG30350.

## Which proteins CR-0013 reaches

Read from each entry's UniProt InterPro cross-references on 2026-12-15. The rule
fires on IPR002130 unless IPR035538 or IPR029488 is also present.

| Protein | Activity | IPR002130 | IPR035538 | IPR029488 | Rule fires |
|---|---|---|---|---|---|
| Dmel Ppil4 (Q9XYZ6) | compromised | yes | yes | no | no |
| Dmel CG32236 (Q7KV46) | compromised | yes | no | yes | no |
| Dmel CG30350 (A1Z7J3) | compromised | yes | no | yes | no |
| Dmel CG5071 (Q8IMS5) | compromised | yes | no | no | yes |
| Dmel Cyp40 (A4V1R6) | compromised | yes | no | no | yes |
| Dmel CG3492 (Q9W170) | compromised | yes | no | no | yes |
| Dmel CG15767 (Q9W473) | compromised | yes | no | no | yes |
| Dmel CG3511 (Q7KVG0) | intact | yes | no | no | yes |
| human PPIL2 (Q13356) | inactive, assayed | yes | no | no | yes |
| human CWC27 (Q6UX04) | inactive, assayed | yes | no | no | yes |
| human PPIL6 (Q8IXY8) | inactive, assayed | yes | no | no | yes |
| human PPIL4 (Q8WUA2) | predicted inactive | yes | yes | no | no |
| human PPIA, PPIB, PPID, PPIF | active, assayed | yes | no | no | yes |

So the rule removes the term from three of the seven compromised fly proteins
and from PPIL4, keeps it on every active control and on CG3511, and still
assigns it to four compromised fly proteins and to all three experimentally
inactive human cyclophilins.

## The IPR029488 exclusion, scored in full

The exclusion was first argued from two members, CG32236 and CG30350. The
script now scores every member of IPR002130 and IPR029488. Of the 162, 161
carry one PPIase domain and were aligned; A0A212EX06 carries none.

| Position | Placed in register | Active residue kept | Substituted |
|---|---|---|---|
| Trp121 gatekeeper (Trp or His tolerated) | 144 | 0 | 144 |
| His126 | 151 | 36 | 115 |
| Arg55 (catalytic) | 123 | 110 | 13 |

Every placed gatekeeper is substituted, most often by Thr (42), Gln (39) or Val
(36), and no member scores ACTIVE_SITE_INTACT. The catalytic arginine, by
contrast, is mostly kept. So the subset is excluded on the gatekeeper: the
position PMID:20676357 uses to separate the inactive human isoforms from the
active ones. The His126 substitution seen in the two fly proteins is not shared
by the whole subset.

## Membership counts

UniProtKB, fetched 2026-12-14.

| Query | Members |
|---|---|
| IPR002130 | 107,704 |
| IPR002130 minus IPR035538 minus IPR029488 | 104,227 |
| IPR002130 and IPR035538 | 3,315 |
| IPR002130 and IPR029488 | 162 |
| IPR024936 | 37,435 |

IPR002130 is a domain entry whose only InterPro child is IPR035538, the
inactive PPIL4-like clade. IPR024936 is a family entry with no children.

## Conclusion

The complaint is right about most of the proteins and wrong about the remedy.
Removing GO:0003755 and GO:0000413 from a 107,704-member domain entry, and
GO:0003755 from a 37,435-member family entry, in order to correct four
InterPro2GO rows on Drosophila proteins, would strip the correct annotation from
the whole cyclophilin enzyme class, human PPIA included, which carries both
entries alongside its own IDA evidence for the activity. The proportionate fix
is to restrict rather than remove: keep the mapping for IPR002130 outside the
two excludable subsets, and ask InterPro for child entries covering the
remaining divergent clades (the PPIL2-like RING-plus-cyclophilin proteins,
the CWC27-like and PPIL6-like clades, and the fly CG3492/CG15767 group), since
no existing signature separates them. That is
recorded as `rules/curated/CR-0013.yaml`.

Not established here: whether any of the seven compromised Drosophila proteins
has been assayed, and whether the catalytic arginine is genuinely absent from
CG15767, CG32236 and CG30350, which a profile alignment rather than a pairwise
one would settle. The IPR029488 exclusion does not depend on that column.
