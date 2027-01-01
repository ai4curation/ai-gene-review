# DNAJC27 (RBJ / RABJS) research notes

## Identity
- UniProt Q9NZQ0 (DJC27_HUMAN), 273 aa. HGNC:30290. Synonyms RABJS, RBJ. "Rab and DnaJ domain-containing protein".
- Chimeric protein: N-terminal Ras/Rab-like small-GTPase (P-loop NTPase) domain + C-terminal J domain (residues 217-273). Member of the RJL family (Ras-related + J-domain-like).

## Function
- GTPase that can activate the MEK/ERK pathway and induce cell transformation when overexpressed; may act as a nuclear scaffold for MAPK1/ERK2.
  [source: file:human/DNAJC27/DNAJC27-uniprot.txt "GTPase which can activate the MEK/ERK pathway and induce cell transformation when overexpressed. May act as a nuclear scaffold for MAPK1..."] (UniProt FUNCTION (by similarity to mouse Q8CFP6))
- RBJ mediates nuclear entrapment of MEK1/MEK2 and prolongs ERK1/2 activation, promoting gastrointestinal carcinogenesis.
  [source: PMID:24746703 "Nucleus-localized RBJ interacts with MEK/ERK and prolongs the duration of MEK/ERK activation."]
- Interacts directly with MAPK1 (N-terminal region 1-18 required) and with MAP2K1/MEK1 in GTP-bound form (UniProt SUBUNIT).

## GTPase caveat (important)
- The RJL family lacks the conserved catalytic glutamine that coordinates GTP hydrolysis in canonical Ras-superfamily GTPases.
  [source: PMID:14980719 "RJLs lack classical membrane targeting signals and the conserved glutamine residue that coordinates GTP hydrolysis in other proteins from the Ras superfamily."]
- UniProt reference [5] is annotated "IDENTIFICATION, AND POSSIBLE LACK OF GTPASE ACTIVITY." So GTP binding is supported but catalytic GTPase activity is doubtful — the IBA/IEA "GTPase activity" annotations are likely over-annotations; "GTP binding" is on firmer ground.

## J domain / Hsc70
- The C-terminal J domain is predicted to recruit Hsc70/HSP70.
  [source: PMID:14980719 "chordate orthologues are chimeras fused to 'J' domains in their C-terminal, suggesting that these proteins recruit Hsc70 to specific sites in the cell."]
- Original cloning ref (Chen et al. 2002, submitted) titled "a unique Rab GTPase containing a J domain that interacts with Hsc70." However, no detailed experimental characterization of canonical HSP70 co-chaperone (ATPase-stimulating) activity for human DNAJC27 is established.

## Localization
- Nucleus (by similarity to mouse; ISS). IEA also cytoplasmic vesicle (ARBA) and organelle membrane — weakly supported / generic.
- Tissue enhanced in testis (HPA); overexpressed in GI cancers (PMID:24746703).

## Interactome
- TFCP2 (Q12800) is the only curated IPI partner, from two large interactome screens (PMID:25416956 Y2H proteome map; PMID:32296183 HuRI binary interactome). Bare protein binding; not clearly tied to RBJ's MEK/ERK function.

## GO annotation review reasoning
- GTP binding (IEA, InterPro) — ACCEPT (P-loop, GTP-binding motifs present; KW GTP-binding).
- GTPase activity (IBA/IEA) — likely over-annotated given lack of catalytic glutamine; MARK_AS_OVER_ANNOTATED.
- nucleus (ISS/IEA) — ACCEPT (functionally relevant; nuclear MEK/ERK scaffold).
- positive regulation of ERK1 and ERK2 cascade (IEA from mouse ortholog) — ACCEPT/core; this is the best-characterized function.
- cytoplasmic vesicle / organelle membrane (IEA ARBA) — weakly supported, KEEP_AS_NON_CORE or over-annotated.
- protein binding (IPI, TFCP2) — KEEP_AS_NON_CORE (uninformative bare term).
- Core MF: this protein is best described as a J-domain GTP-binding scaffold acting in MEK/ERK signaling. No clean MF GO term beyond GTP binding; for biological process, positive regulation of ERK1/ERK2 cascade is core.

## 2026-12-25 — re-review pass for PANTHER family PTHR47981

Re-read alongside human RAB7A and mouse Rab7, which are in the same PANTHER family.
The review's scepticism about transferred Rab function was already right; the changes
sharpen the evidence behind it and fix one policy breach.

### The catalytic glutamine, checked rather than quoted

PMID:14980719's statement that RJLs lack "the conserved glutamine residue that
coordinates GTP hydrolysis" was taken on trust. It is now verified directly against the
two UniProt sequences:

- RAB7A (P51149), switch II: **W62-D63-T64-A65-G66-Q67**. Gln67 is the catalytic
  glutamine; UniProt records it as a mutagenesis site, and Q67L is the standard
  constitutively active RAB7A allele.
- DNAJC27 (Q9NZQ0), structurally equivalent motif: **F70-D71-M72-A73-G74-H75**. The
  DxxG box is intact; the glutamine is **histidine**.

This matters because "lost the catalytic residue" is the cheapest claim in annotation
review and the one most often wrong. Here it holds. The site is recorded in
machine-checkable form as `catalytic_gln` in
`interpro/panther/PTHR47981/PTHR47981-review.yaml`, anchored on RAB7A's own numbering,
with RAB7A and mouse Rab7a as positive controls (Q67) and DNAJC27 as the negative
control (H75). The GTPase-activity row keeps MARK_AS_OVER_ANNOTATED, which remains the
right tier: GTP *binding* is supported by explicit UniProt binding-site features, so the
annotation is not simply false.

### The family placement explains where the bad annotation comes from

**The two sources disagree, and the disagreement is the finding.** `just validate-families`
reported it as unresolved, which is what prompted checking:

- **PANTHER 19.0's own classification files** place Q9NZQ0 in **PTHR24073:SF269**, a
  subfamily whose official name is *DNAJ HOMOLOG SUBFAMILY C MEMBER 27*, in the
  DRAB5-RELATED family. PANTHER has already given the protein its own correctly named
  home, outside the Rab family.
- **UniProt's PANTHER cross-reference** — and the InterPro-derived member inventory cached
  at `interpro/panther/PTHR47981/PTHR47981-entries.csv` — still read
  **PTHR47981:SF20, "RAS-RELATED PROTEIN RAB-7A"**, the same subfamily as S. cerevisiae
  YPT7, Drosophila Rab7 and Dictyostelium rab7A.

The committed member index keeps both (`Q9NZQ0  PTHR24073:SF269  PTHR47981:SF20`), and
per CLAUDE.md a member matching either source passes with a warning rather than being
"fixed" to one of them. No override row was added to
`interpro/panther/panther-members-overrides.tsv`: that is a shared single file, and this
PR owns no slice of it.

An earlier draft of this note asserted that the two sources agreed. They do not, and the
correction matters, because the stale cross-reference is the most plausible route by which
a Rab GTPase-activity mapping reached this protein:

- DNAJC27 and mouse Dnajc27 are **not leaves of the PANTHER 19.0 reference tree** for
  PTHR47981 (436 leaves; checked directly in the release sqlite). So PAINT never
  propagates to them, and `just phylo human DNAJC27` correctly reports no IBA rows.
- The exposure is instead family- and subfamily-level *electronic* mapping, which is how
  GO:0003924 arrived under GO_REF:0000120 — keyed to a family assignment PANTHER itself no
  longer makes.

The family review therefore scopes GO:0003924 **FAMILY_WIDE** (every protein PANTHER's own
files place in PTHR47981 is a Rab GTPase, and all twelve reviewed members keep the
activity) with DNAJC27 as a **member exception**, rather than as the RESIDUE_DETERMINED
assessment a first draft used. RESIDUE_DETERMINED was premised on SF20 genuinely mixing
hydrolysing and non-hydrolysing members, and the member index showed that premise to be
wrong about the one protein it rested on. The residue site `catalytic_gln` survives the
change and DNAJC27 remains its negative control.

### Changed rows

- **Both bare `GO:0005515` protein binding rows: KEEP_AS_NON_CORE → REMOVE.** Required by
  `protein_binding_policy.py`, which permits only MODIFY, REMOVE or UNDECIDED and applies
  to rows touched during re-review; `just validate` was warning on both. Removal does not
  say the DNAJC27–TFCP2 interaction is false. MODIFY was considered: TFCP2 is a
  transcription factor, so `GO:0008134` transcription factor binding is the literal
  reading of the hit — but two Y2H hits from the same consortium with no follow-up
  biology are not enough to assert a new functional claim, so REMOVE is the honest call.
- **Two `NEW` molecular-function rows added**, to carry the information the removed rows
  should have carried: `GO:0031434` mitogen-activated protein kinase kinase binding
  (MAP2K1/MEK1) and `GO:0051019` mitogen-activated protein kinase binding (MAPK1/ERK2).
  Both are what UniProt's curated SUBUNIT statements say in so many words, by similarity
  from mouse Q8CFP6 where the interactions were shown experimentally [PMID:24746703].

  Comparator check, since `NEW` needs one. For GO:0031434, a QuickGO query by term id and
  taxon returned 15 human annotations including KSR1 and KSR2 — the canonical MEK
  scaffolds — plus MAPK8IP1/JIP1, TRIB1–3, PIN1, TAOK2 and DAB2IP. For GO:0051019, 46
  annotations including DIRAS1 by IPI, which is a Ras-family small GTPase in structurally
  the same position as DNAJC27, plus MAP3K7IP1/TAB1. So a small-GTPase-fold protein that
  directly binds a MAP kinase is annotated this way as a matter of course, and the absence
  on DNAJC27 is a gap rather than a decision. The queries were confirmed able to return
  positives before any conclusion was drawn from them — a clean negative from a malformed
  QuickGO call is indistinguishable from a real absence, and the term-name-filter failure
  mode described in CLAUDE.md was deliberately avoided by querying on `goId`.

  Neither proposed term is an ancestor or descendant of the other or of anything DNAJC27
  already carries: they are siblings under `GO:0019901`, which the gene does not have.
- **A second `core_functions` entry** for the MEK scaffold, with `GO:0031434` as its
  molecular function. The existing GTP-binding entry stays — the protein really is a
  GTP-loaded switch — but binding the kinase, not binding GTP, is what it does to the
  pathway, and the partner information had nowhere else to live after the bare
  protein-binding rows went.

### Why `GO:0005078` MAP kinase scaffold activity was not proposed

Added after PR review raised it, and worth recording because the omission looked odd:
both `core_functions` descriptions use the word "scaffold" while the MFs attached to them
are GTP binding and MAP-kinase-kinase binding, and UniProt's FUNCTION text reads almost
like the term's definition ("May act as a nuclear scaffold for MAPK1… leading to enhanced
ERK1/ERK2 signaling"). The term is live (checked against QuickGO `/complete` on
2026-12-26: `MAP kinase scaffold activity`, MF branch, not obsolete).

Three things argue against proposing it, and they are why the two binding terms are the
conservative choice:

- Its definition requires binding "multiple kinases of the MAPKKK cascade, and also
  upstream signaling proteins, permitting those molecules to function in a coordinated
  way" — simultaneous, coordinated engagement. Nothing available shows MEK1 and ERK2 held
  on one RBJ molecule at once, as opposed to each bound in separate experiments.
- UniProt hedges the scaffold reading with "May".
- The evidence is `ECO:0000250`, curated similarity from mouse Q8CFP6 — good enough for a
  binding claim, thin for an activity claim about assembly.

`GO:0031434` and `GO:0051019` say exactly what was observed and no more. If a ternary
RBJ–MEK–ERK complex is ever shown, `GO:0005078` becomes the better term and should
replace both.

### Left alone

`GO:0005525` GTP binding stays ACCEPT. Its support is UniProt `FT BINDING` features
carrying ECO:0000250 (by similarity from the mouse ortholog) — curated inference, not an
ARBA rule, not ECO:0000313 submitter import, not ProtNLM — so it is legitimate support
under the UniProt-quote rules. `GO:0005634` nucleus stays ACCEPT (the nucleus is not one
of the five root organelle terms the organelle policy covers, and it is the functionally
relevant compartment here). `GO:0031410` cytoplasmic vesicle stays
MARK_AS_OVER_ANNOTATED — an ARBA prediction from generic Rab-family membership, which the
family-placement finding above now explains.
