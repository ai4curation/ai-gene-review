# NAIP (human, Q13075) — curation notes

Target of the INNATE_IMMUNITY project, cytosolic-sensor batch. 30 GOA rows reviewed
plus one proposed row. These notes are the journal for that review; the adjudicated
rows and their evidence live in `NAIP-ai-review.yaml`.

## Why this gene is awkward: two literatures under one symbol

Human NAIP carries two largely disjoint bodies of work, and the GO record holds both
without reconciling them.

**1995–2008, NAIP as an IAP.** NAIP was found as the gene partly deleted in spinal
muscular atrophy and named for an apoptosis-inhibitory activity
[source: PMID:8552191 "Recently, we isolated a candidate gene, encoding neuronal apoptosis inhibitor protein (NAIP), for SMA."].
It is the
founding member of the BIR-domain IAP family and the source of the
`GO:0043066 negative regulation of apoptotic process`,
`GO:0043524 negative regulation of neuron apoptotic process` and
`GO:0007399 nervous system development` rows, several of them TAS from the
positional-cloning papers of that era.

**2010–, NAIP as the NLRC4 inflammasome's ligand receptor.** NAIP binds the conserved
type-III-secretion needle and inner-rod proteins and flagellin, and one ligand-loaded
NAIP nucleates oligomerisation of autoinhibited NLRC4
[source: PMID:21918512 "Similarly, CprI is specifically recognized by human NAIP, the sole NAIP family member in human."].
This is the source of the `GO:0016045 detection of bacterium`,
`GO:0042742 defense response to bacterium`, `GO:0072557 IPAF inflammasome complex` and
`GO:0070269 pyroptotic inflammatory response` rows.

### How the split was resolved

The inflammasome-receptor role is the core function and the apoptosis work is not
removed. CLAUDE.md is explicit that an experimental row is not deleted because a newer
framing exists, and the 2001–2003 IDA rows
(`GO:0043066`, `GO:0010804 negative regulation of tumor necrosis factor-mediated signaling pathway`,
`GO:0046330 positive regulation of JNK cascade`, all PMID:11865055 / PMID:11896143) are
real assays that no later paper contradicts. They are kept as `KEEP_AS_NON_CORE`:
precise enough as written, peripheral to what NAIP does in the inflammasome.
`GO:0007399 nervous system development` is `MARK_AS_OVER_ANNOTATED` — a 1995
positional-cloning TAS about the SMA locus, not an assay of NAIP in neurodevelopment.

## The caspase-inhibitor rows: the main finding

Two rows assert that NAIP inhibits cysteine proteases, and neither rests on NAIP:

- `GO:0004869 cysteine-type endopeptidase inhibitor activity` (IBA, GO_REF:0000033)
- `GO:0043027 cysteine-type endopeptidase inhibitor activity involved in apoptotic process`
  (IEA, GO_REF:0000002 — the InterPro2GO mapping from the NAIP family signature)

Both are `MARK_AS_OVER_ANNOTATED`. The reasoning is in the row `reason` fields; in
short, caspase inhibition in the IAP family is done by the BIR2/BIR3 linker segments and
the IBM groove of XIAP, and the NAIP BIR domains are divergent in exactly those
positions. The direct-inhibition claim for NAIP has not been reproduced on the human
protein. `GO:0042981 regulation of apoptotic process` is marked `TOO_GENERAL` on all
three of its rows, because the review asserts the specific negative-regulation term
beneath it.

The InterPro2GO case is worth raising upstream rather than only here: one signature
asserts direct caspase-inhibitor activity across the whole family, including the mouse
Naip2/5/6 inflammasome receptors where it has never been tested. That is the shape of
problem CLAUDE.md's `rules/curated/` mechanism exists for — a mapping right for some
members and wrong for others, with a paralogue or taxon condition available to separate
them. Recorded as a `suggested_questions` entry, not acted on here.

## enables versus contributes_to

NAIP is a subunit of a complex, so each activity row was tested by asking which entity
performs the step:

- **NAIP's own**: ligand binding and detection. The binding site is on NAIP alone and
  reconstitutes with purified protein, so the relation is `enables`. This is why
  `GO:0038187 pattern recognition receptor activity` is proposed as a `NEW` row —
  NAIP binds the PAMP and that binding initiates the response, which is both halves of
  the term's definition, and no NAIP-family member in human or mouse currently carries
  it. The comparator check is recorded in full on the row, including the positive
  control that shows the query can return hits (285 annotations across human and mouse;
  AIM2, mouse Nlrp1b and TLR5 all carry the term in the same role).
- **The complex's**: caspase-1 activation. `GO:0140608 cysteine-type endopeptidase
  activator activity` therefore appears in `core_functions` under
  `contributes_to_molecular_function`, never as NAIP's own molecular function.

## Localisation

`GO:0005737 cytoplasm` carries two rows and they are deliberately treated differently,
which the action-consistency check reports as a warning. The split follows the cytoplasm
policy rather than contradicting it: the ISS row is propagated and so stops at cytoplasm
by construction, which the policy says is never a `MODIFY` case, so it is `TOO_GENERAL`;
the NAS row's own cited evidence places inflammasomes in the cytosol, which the policy
says *is* the `MODIFY` case, so it is refined to `GO:0005829`. Cytosol is what appears in
`core_functions.locations`; cytoplasm never does.

`GO:0016323 basolateral plasma membrane` (ISS) is `MARK_AS_OVER_ANNOTATED` — NAIP has no
transmembrane segment and the donor annotation does not establish a membrane pool for the
endogenous human protein.

`GO:0046456 icosanoid biosynthetic process` (NAS) is `MARK_AS_OVER_ANNOTATED`: it is a
complex-level annotation propagated to every subunit of the ComplexPortal entry, and
NAIP performs no step of icosanoid biosynthesis. Whether there is a convention for
marking a complex-level annotation that should not descend to subunits is recorded as a
question for curators.

## Provenance of the research used

Provider deep research is in `NAIP-deep-research-claude-code.md` (claude_code provider,
2026-12-24). The openscientist provider was attempted first and produced nothing in this
container. All 11 PMIDs cited by the GOA rows are cached under `publications/`; four
carry full text, and quotes taken from the remaining abstract-only entries are marked as
such rather than presented as full-text reads.

## PAINT and phylogeny

`just paint-losses human NAIP` reports no IRD or IKR on this lineage, so no IBA row here
is withdrawn by a PAINT loss. `NAIP-phylo.yaml` was generated and consulted for the IBA
rows. Four IBA rows are accepted (`GO:0016045`, `GO:0042742`, `GO:0070269`,
`GO:0072557`): they sit on the inflammasome-receptor function and are not disputed, so
no tree-evidence quotation is required for them. The one IBA row that is overruled,
`GO:0004869`, is the caspase-inhibitor claim discussed above, and its tree evidence is
quoted on the row itself.
