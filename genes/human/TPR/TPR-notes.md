# TPR manual notes

TPR/P12270 is the only reviewed human member of PTHR18898. The critical direct papers are the Hase/Cordes and Frosst/Gerace nuclear-basket localization series, the Krull immuno-EM paper, the retained-intron RNA export papers from Coyle and Rajanala, and the mitotic checkpoint papers on MAD1/MAD2 and dynein.

The Reactome-derived GO:0005654 nucleoplasm rows are event-compartment TAS annotations. Their cached summaries describe transport reactions, viral-host transport events, RANBP2 SUMOylation events, or a disease event, not direct soluble-nucleoplasm localization of TPR.

PMID:22401879 is unrelated to TPR; it is a dietary-fiber review and is only present as the reference on one GOA nuclear-periphery row.

PMID:9864356 expressed Tpr constructs to map localization and function: full-length Tpr caused nuclear poly(A)+ RNA
accumulation and similarly affected cells when domains localized to the NPC/nuclear interior, while "expression of these
proteins did not appear to affect nuclear import." The same abstract supports the nuclear-membrane context because an
NH2-terminal domain was sufficient for nucleoplasmic NPC association.

PMID:11952838 generated antibody-reconstituted Tpr-less nuclei in mammalian interphase cells. The abstract says major NPC
components, SV40 T-NLS import and HIV Rev NES export were not affected, but poly(A)+ RNA accumulated in SC35-positive clusters;
that supports mRNA export/dynamics rows while leaving the GOA NOT nuclear-matrix-organization row unresolved.

PMID:20407419 shows the sign of the heterochromatin GO row directly: RNAi-mediated Tpr loss "allowed condensing chromatin
to occur all along the NE's nuclear surface" so TPR establishes heterochromatin exclusion zones rather than positively
regulating heterochromatin formation.

PMID:22253824 tested the retained-intron CTE export pathway and found that TPR localization to the NPC is needed for TPR-mediated
regulation of unspliced RNA export; it is useful for the CTE RNA-export and NPC-localization rows but does not support a
NOT protein-import verdict.

The nuclear-envelope and nuclear-membrane rows mix direct TPR papers with later NPC-scaffold papers that are abstract-only
locally. PMID:7798308 localized the rat Tpr homolog to NPCs but assigned it to the cytoplasmic side; PMID:9024684, PMID:11514627,
PMID:11839768, PMID:12802065 and PMID:15229283 corrected TPR to the nucleoplasmic NPC/nuclear basket. PMID:17098863 and
PMID:24315095 do not mention TPR in their cached abstracts, so those rows are kept only because the NE/NPC location is independently
established by the direct TPR literature and the abstracts are insufficient to prove a curator error.

## 2026-12-25 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

TPR is third in this corpus by number of negative verdicts on a human review once bare `GO:0005515`
is excluded (55 rows). Unlike the ZC3H12A case audited the same day, most of its reasons were
already specific and evidence-backed; the audit changed 44 of the 55 verdicts and left 8 untouched,
and the changes cluster in two places.

**The 38 Reactome nucleoplasm rows (`GO:0005654`, TAS).** These were all marked over-annotated on
the ground that a Reactome event compartment is not a row-specific localisation assay. Reactome does
assign a compartment to every participant of every event, so the 38 rows are one claim repeated once
per reaction — but repetition by convention is not the same as a false claim, and this one is
supported: endogenous TPR "occurs in a punctate pattern at the NE and in apparently discrete foci
throughout the nuclear interior" and GFP-TPR shows "both the NE and discrete intranuclear foci and
in a diffuse intranuclear pattern" [PMID:11839768]; PMID:11952838 describes TPR as part of an
intranuclear filament extending into the nucleoplasm. Checked against the current ontology,
`GO:0005654` is **not** an ancestor of `GO:0005643` nuclear pore, `GO:0044615` nuclear pore nuclear
basket or `GO:0034399` nuclear periphery (those sit under the nuclear envelope and the nuclear
lumen), so `TOO_GENERAL` does not apply: nucleoplasm is a separate, coarser location claim, not one
the accepted rows already entail. All 38 are now `KEEP_AS_NON_CORE`.

**The eight REMOVE verdicts on experimental rows.** Three were reversed, three kept with a source
defect added, one reclassified:

- `GO:0010793` NOT regulation of mRNA export from nucleus (IMP PMID:22253824) → **ACCEPT**. The
  earlier verdict said the negation "contradicts the paper". The cached full text says the opposite:
  Figure 2 is titled "Depletion of Tpr has no significant effect on cellular protein transport and
  mRNA export." The paper's positive result is confined to unspliced, CTE-containing and
  intron-retaining transcripts, which the review accepts on its `GO:0046832` rows — a sibling branch,
  not a descendant of `GO:0010793`.
- `GO:0046825` NOT regulation of protein export from nucleus (IMP PMID:22253824) → **ACCEPT**, same
  figure, plus "indicating that Tpr does not play any role in RRE-Rev dependent export of unspliced
  RNA".
- `GO:0006611` NOT protein export from nucleus (IMP PMID:11952838) → **ACCEPT**. The abstract states
  that in Tpr-less nuclei "the nuclear import of SV40 T-NLS substrates and the nuclear export of HIV
  Rev NES-substrates were not affected", which is also the basis of the two NOT protein-import rows
  this review already accepts. Substrate-specific later reports (huntingtin fragments, ERK2) do not
  overturn a tested negative; that is what a NOT annotation is for.
- `GO:0034399` nuclear periphery (IDA PMID:22401879) → **KEEP_AS_NON_CORE**. The reference is
  certainly wrong — PMID:22401879 is "The health benefits of dietary fiber" — but five sibling IDA
  rows and an IEA row carry the same location and are kept, so removing this one deletes a true claim
  over a mis-keyed citation. The source defect is retained, with the resource corrected from
  `GOA_EBI` to `UNIPROT` (the row's assigned_by group) and the request softened from `DELETE_ROW` to
  `CHECK`.
- `GO:0005868` cytoplasmic dynein complex (IDA PMID:20133940) → **MARK_AS_OVER_ANNOTATED**. The
  paper reports association with dynein and dynactin; the term is defined by a homodimeric dynein
  heavy chain core, so `part_of` over-states it. Recorded as a `WRONG_QUALIFIER` check, with
  `GO:0070840` dynein complex binding named as the term that fits the reported interaction.
- `GO:0006404` RNA import into nucleus (IDA PMID:9864356) → REMOVE **stands**, now with a
  `WRONG_TERM` check: the cited phenotype is nuclear accumulation of poly(A)+ RNA on TPR
  over-expression, i.e. an export block, and `GO:0006404` means import from the cytoplasm.
- `GO:0006606` protein import into nucleus (TAS PMID:7798308) → REMOVE **stands**, now with an
  `OUTDATED_STATEMENT` request to PINC: the same entry carries two later experimental
  `NOT|involved_in` rows for this term, and a term plus its negation may not stand together.
- `GO:0031072` heat shock protein binding (IDA PMID:17897941) → REMOVE **stands**, now with a
  `WRONG_TERM` check: the partner is HSF1, the heat shock transcription *factor*, while the term is
  "Binding to a heat shock protein".

**A consequence that had to be faced.** Accepting the `NOT GO:0046825` row makes the entry's
`involved_in GO:0046827` ISS row (from the rat ortholog UniProtKB:F1MA98) a formal inconsistency,
since `GO:0046827 is_a GO:0046825`. The gene's own IMP negation is the stronger evidence, so that ISS
row moves from `KEEP_AS_NON_CORE` to `MARK_AS_OVER_ANNOTATED` and the pair is reported as a source
defect. Its previous reason cited PMID:11952838 as supporting "selected protein-export defects",
which that paper's abstract does not report — it reports the opposite.

**Mechanical note.** This review shared `supported_by` items and lists between rows through YAML
anchors (17 item anchors with 108 aliases, 2 list anchors with 6 aliases). Editing one row's block
would have changed every row that aliased it, so each alias was first written out as a copy, with
the loaded data checked to be identical before and after. That is why the diff is larger than the
verdict changes alone.
