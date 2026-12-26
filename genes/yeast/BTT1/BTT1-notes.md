# BTT1 notes

## Re-review, 2026-12-25

First notes file for this gene, written during the PANTHER PTHR10351 family re-review
(human BTF3, human BTF3L4, yeast EGD1, yeast BTT1). The review existed but had no history
record, which is why it was selected.

PMID:39426497 (Schilke et al. 2024, *Cell Stress and Chaperones*, "Functional similarities
and differences among subunits of the nascent polypeptide-associated complex (NAC) of
Saccharomyces cerevisiae") was fetched for this re-review. It is the most Btt1-specific
mechanistic paper available and the previous review did not cite it, relying on the Falcon
report's second-hand account of it. Full text is cached.

### Changes to annotation actions

- **Three `GO:0005515` rows: `MARK_AS_OVER_ANNOTATED` to `REMOVE`.** The protein-binding
  policy excludes that action for this term by name. Partners are now per row in
  `supporting_entities` (Caf130 in all three, plus Ccr4 and Yjr011c). Each reason states
  that the interactions are not disputed; the Caf130 association in particular is the
  paralog-defining feature of Btt1 and is carried by the CCR4-NOT row.

- **`GO:0005737` cytoplasm: `ACCEPT` to `TOO_GENERAL`, and cytoplasm dropped from
  `core_functions.locations`.** The old reason read "Although cytosol is more precise,
  cytoplasm is not misleading for this protein", which is accepting a term while arguing
  it is too general — the combination CLAUDE.md forbids — and `projects/CYTOPLASM.md`
  additionally forbids naming cytoplasm as a core location in a eukaryote. Both are fixed.

- **`GO:0015031` protein transport: `MODIFY` to `KEEP_AS_NON_CORE`.** The old row
  proposed `GO:0006613` as the replacement. That fails on two counts. The hierarchy:
  `GO:0006613` runs up through `GO:0006612`, `GO:0006605` protein targeting and
  `GO:0045184` establishment of protein localization — it is a sibling of protein
  transport, not a descendant, so this is not a refinement and `TOO_GENERAL` is also
  unavailable. The evidence: the row is a mapping from the UniProt keyword KW-0653
  Protein transport, and under the 2026-11-14 maintainer ruling `MODIFY` needs *this
  row's own* evidence for the deeper term. The companion EGD1 review reaches the same
  verdict on the same row.

- **`GO:0006613` rows (ARBA IEA and IGI): `ACCEPT` to `KEEP_AS_NON_CORE`, and the term
  dropped from `core_functions.directly_involved_in`.** Two reasons. The same evidence
  base is kept as non-core on EGD1 (in vitro targeting result, no in vivo translocation
  phenotype), and it made no sense for the process to be core on the minor paralog and
  peripheral on the major one. And the targeting experiments used NAC purified from
  wild-type cells, which is overwhelmingly the Egd1-containing heterodimer given the 20-
  to 100-fold abundance difference reported in PMID:39426497, so they do not test Btt1.

- **`GO:0030015` CCR4-NOT core complex: `KEEP_AS_NON_CORE` to `MODIFY` to `GO:0030014`
  CCR4-NOT complex.** This is a granularity correction with the term definition as the
  decisive evidence. `GO:0030015` is defined as "The core of the CCR4-NOT complex. In
  Saccharomyces the CCR4-NOT core complex comprises Ccr4p, Caf1p, Caf40p, Caf130p, Not1p,
  Not2p, Not3p, Not4p, and Not5p." — nine subunits, Btt1 not among them. PMID:18214544
  says in its abstract "Of the nine known members of the CCR4-NOT complex ... BTT1 ... was
  shown to be a tenth member of the CCR4-NOT complex, interacting through CAF130", i.e. a
  member of the complex that is explicitly not one of the core nine. PMID:39426497 shows
  the contact is made by a Btt1-specific segment just outside the globular domain, that it
  recruits CCR4-NOT to regulate RPL4 mRNA rather than making Btt1 a stoichiometric
  subunit, and that Caf130 exists only in the Saccharomycotina while Nacβ2 is confined to
  WGD yeasts. `GO:0030014` is the parent of the core term and is what the evidence
  supports. Generalising a term is the long-standing second use of `MODIFY` in the enum
  docstring ("sometimes terms can also be overly specific").

- **`GO:0051082` unfolded protein binding: `MODIFY` target changed from `GO:0043022`
  ribosome binding to `GO:0044183` protein folding chaperone.** The obsolete source term
  pointed at the nascent chain as substrate; the activity performed on it is assistance
  with early folding, which is what `GO:0044183` says. Ribosome binding is a different
  claim and is now a row of its own. `GO:0044183` is also the replacement the
  unfolded-protein-binding audit recorded for the NAC class and for EGD1
  (`projects/UNFOLDED_PROTEIN_BINDING.md`), so the two yeast beta paralogs now agree;
  the audit's gene checklist had grouped BTT1 under "Ribosome assembly", which looks like
  a mis-grouping given that it is a NAC subunit.

- **`NEW GO:0043022` ribosome binding.** Added, as for EGD1 and BTF3. PMID:16316984
  mapped the conserved RRK(X)nKK motif in beta-NAC and showed it is required for the whole
  complex to attach to ribosomes; PMID:39426497 states "including RRK (residues 24–26)
  previously demonstrated to be important for interaction with the ribosome" and built a
  Nacβ2RRK/AAA variant on that basis. Btt1 carries R24-R25-K26, the same positions as
  Egd1 (checked against the sequence). UniProt: "NAC associates with ribosomes via EGD1 or
  BTT1."

  A caveat worth recording: Schilke et al. found that cells expressing only
  Nacβ1RRK/AAA or Nacβ2RRK/AAA as the sole beta subunit grow as well as wild type, which
  they call unexpected. That bears on how much of NAC's physiological contribution depends
  on ribosome attachment, not on whether the binding occurs, so it does not undercut the
  MF; it is now a `suggested_questions` entry.

- **`GO:0051083` 'de novo' cotranslational protein folding: `ACCEPT` kept, reason
  rewritten.** PMID:26618777 shows alpha-beta-prime NAC does not fully substitute for the
  abundant heterodimer and that Btt1 only partly reduces aggregation; PMID:39426497 shows
  that expressed from the ADH1 promoter, Btt1 rescues the temperature-sensitive defect of
  cells lacking Nacα and Nacβ1. The limitation is quantitative, not qualitative, so the
  process term is right for Btt1 too.

### Fabricated Falcon quotes corrected

Seven `supporting_text` values cited `BTT1-deep-research-falcon.md` with paraphrases
beginning "Falcon identifies ..." / "Falcon places ..." / "Falcon highlights ..." rather
than the file's own words; all seven were in `conf/local_quote_baseline.yaml` and only
warned. They are replaced with verbatim quotations from the same file ("BTT1 encodes the
minor β subunit paralog of the nascent polypeptide‑associated complex (NAC) in budding
yeast", "Primary site of action: cytosolic ribosomes at/near the polypeptide exit
tunnel.", and the evidence-table sentence on Btt1 as part of ribosome-associated NAC), and
the substantive claims are additionally cited to primary papers. The Falcon file itself is
untouched. The baseline entries are now stale; pruning them needs a `conf/**` change,
which is out of scope for this content PR.

Also fixed: a folded-scalar line break that rendered as "nascent-polypeptide- associated"
in the `core_functions` description.

### The 2024 Btt1-specific picture, for the record

From PMID:39426497: Nacα and Nacβ1 are at least as abundant as ribosomes while Nacβ2 is
20- to 100-fold less abundant; Nacβ2 exists only in a subset of yeasts that underwent the
whole-genome duplication, and Caf130 only in the Saccharomycotina; the Nacβ2-Caf130
interaction (not Nacβ1) drives degradation of RPL4 mRNA when Acl4 is absent, and minimal
substitutions outside the globular domain abolish it. Read together with del Alamo et al.
2011, which found Btt1-associated NAC enriched on mRNAs encoding mitochondrial proteins,
the paralog looks like a low-abundance specialist built on a conserved NAC chassis. That
is the reading the `description` and `core_functions` now express.

### Review response, 2026-12-26

Same change as EGD1, for the same reason: the automated reviewer on PR #9817 pointed out
that `GO:0044183` is the foldase term and NAC-beta is an ATP-independent in-situ holdase.
The `GO:0051082` `MODIFY` replacement is now `{id: NTR, label: holdase chaperone activity}`
with a matching `proposed_new_terms` entry, `contributes_to_molecular_function: GO:0044183`
is dropped from `core_functions`, and a second `core_functions` entry carries
`proposed_molecular_function: holdase chaperone activity`. `qualifier: enables` added to
the `NEW GO:0043022` row.

For BTT1 the audit page is weaker evidence still than it is for EGD1: its checklist entry
is a bare `MODIFY` grouped under "Ribosome assembly", which is a mis-grouping for a NAC
subunit — Schilke et al. show the Caf130 link is CCR4-NOT recruitment to *RPL4* mRNA, not
carrier chaperoning of Rpl4 protein. The reviewer agreed with that reading. The PR body's
earlier description of this as "matching the NAC class decision" was therefore inaccurate
for BTT1 specifically, and has been corrected.

The second `core_functions` entry records what is specific to this paralog: Btt1 does the
holding less effectively than Egd1, largely because it is 20- to 100-fold rarer, and the
deficit is quantitative, since raising its expression rescues cells lacking the alpha and
beta-1 subunits.
