- 2026-11-29: Provider deep research was unavailable for the MMP PTHR10201
  split; `just deep-research-falcon human MMP2 --fallback perplexity-lite`
  reported only `claude_code` as available and wrote no provider-branded
  research file. Continue this review from the fetched UniProt and GOA records,
  GOA-seeded publication cache, Reactome records, PTHR10201 PAINT files, and
  manually fetched primary PMIDs.
- 2026-11-29: MMP2 is the gelatinase-A member of the split. The secreted ECM
  gelatinase/collagenase function is core; the UniProt-cited cytoplasmic,
  mitochondrial and nuclear pools are noncanonical, and the ComplexPortal
  `GO:1905049` row misplaces a TIMP2 inhibition-of-proMMP2-activation assay on
  the inhibited MMP2 product.

## 2026-12-29 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

MMP2 carried 41 substantive negatives — 35 `MARK`, 6 `REMOVE`. Unlike the other genes in this pass,
**some of them are right**, and the useful work was separating those from the rest.

### 30 rows marked for a missing *human* paper

The dominant reason was a variant of "the Ensembl Compara row transfers the term from rat Mmp2 and no
cached human source supports it". The absence of a cached human paper is a gap in our own files, not
evidence against an annotation. The rodent side holds:

- **All 28 projected terms audited have an experimental rat RGD donor** (IDA, IMP or IEP from a named
  study), none resting on another prediction. Nearly every donor title names MMP-2 or gelatinase A
  outright — "MMP-2 regulates rat ventral prostate development in vitro" [PMID:20108352], "Matrix
  metalloproteinase-2 contributes to tumor necrosis factor alpha induced apoptosis" [PMID:16857167],
  "Traumatic brain injury induced matrix metalloproteinase2 cleaves CXCL12α" [PMID:27614125].
- **Sequence**: a BLOSUM62 global alignment of the UniProt sequences gives rat Mmp2 (P33436)
  **95.2% identity over 662 aligned columns** with a single 2-residue indel, mouse (P33434) 95.6%.

*Methodological note.* My first identity estimate was a naive ungapped position-by-position count,
which returned **67%** — an artefact of the one indel putting the sequences out of register. That
number looks like a finding and is not one. Ungapped counting is only valid when the lengths match
exactly (as for CFL1 and LEP this week); otherwise align.

### Where the review was right — Reactome types its MMP catalysts as serine proteases

The five `GO:0004252` **serine-type endopeptidase activity** rows (#27–#31) are a genuine catalytic-class
error, and tracing them found the source. MMP2 is EC **3.4.24.24**, peptidase family **M10A**, with a
catalytic `Zn(2+)` site at residue 102 and the active site at 404. Querying the Reactome model shows
the error is Reactome's own, not a downstream mapping artefact — the `CatalystActivity` object on
"Autocatalytic activation of proMMP2" is literally named:

> serine-type endopeptidase activity of MMP2(67-660) [extracellular region]

and the same class appears on "serine-type endopeptidase activity of **MMP2,3,7,10,11**" and on
"serine-type endopeptidase activity of **Elastin-degrading extracellular proteinases**". One modelling
convention across Reactome's matrix metalloproteinase catalysts, so the correction belongs upstream and
covers more genes than this one. `CONFIRMED` `WRONG_TERM` → `REPOINT` to `GO:0004222`. In every one of
those reactions MMP2 *is* the catalyst; only the class is wrong.

A **wrong-gene suspicion on #27 was raised and dropped**. Its paper [PMID:17428795] attributes the
metalloproteinase-dependent arm of EphB2 shedding to **ADAM10**, and reports the other arm "insensitive
to metalloproteinase inhibitor GM6001" — which looked like mis-attribution to MMP2. Reactome's
independent curation settles it the other way (below). The removal rests on the catalytic class alone
and does not need the gene question.

### `GO:1905049` — MMP2 is what is inhibited

[PMID:21839835]: "we tested the feasibility of **inhibiting activation of proMMP-2** by exogenous
inhibitors, which block the binding between PEX and TIMP-2"; C-TIMP-2 "inhibited proMMP-2 activation in
a concentration-dependent manner". The negative regulator is **TIMP2**; MMP2 is the metallopeptidase
being regulated, appearing mainly as the catalytically dead E404A bait. MMP2's one recorded inhibitory
activity — the PEX fragment — is "anti-angiogenic and anti-tumor … inhibits cell migration" through
integrin binding, not metallopeptidase inhibition. `PROBABLE` `WRONG_GENE_PRODUCT` → `REPOINT` to
TIMP2. `REMOVE` stands.

### Where reading the Reactome *participants* reversed the call

`GO:0048013` ephrin receptor signaling pathway (#127/#128) was marked because "the cached Reactome
pathway is a top-level EPH/ephrin receptor-signaling record and does not identify a direct MMP2
catalytic or scaffold role". Querying the pathway rather than its summary: `R-HSA-2682334` lists
**MMP2 (P08253) and MMP9 (P14780)** among its participants and contains the reaction `R-HSA-3928657`
— display name **"MMP2,9 cleave EPHB"**. MMP2 performs a step of the pathway. This is precisely the
failure mode the project guidance names: *"a Reactome event summary does not name the gene (check the
participant list, including complexes and sets)"*.

### Three `TOO_GENERAL`, and one considered and declined

`GO:0006979` response to oxidative stress (descendant `GO:0042542` retained), and the cytokine chain
`GO:0034097` → `GO:0071345` → `GO:0071347`, where the first two are retained ancestors of the third.
All ancestry verified against the current ontology, all `involved_in`.

`GO:0043065` positive regulation of apoptotic process was **considered and kept**: `GO:1903378` is a
retained descendant, but positive regulation of apoptosis is a respectably specific and informative
claim rather than a vague stimulus class, the project asks that `TOO_GENERAL` be used sparingly, and
the descendant concerns a different death modality in a different injury model. `GO:0007565` female
pregnancy was likewise kept against the retained `GO:0061450` trophoblast cell migration: those are two
different assertions, not one claim at two precisions.

### Outcome

32 `KEEP_AS_NON_CORE`, 3 `TOO_GENERAL`, 6 `REMOVE` standing (all six now carrying `source_defects`,
which they previously lacked entirely).

### Two pre-existing warnings, left alone

`just validate` reports `[107] GO:0030163 protein catabolic process TOO_GENERAL but no more specific
term is asserted` and `Inconsistent review actions for term GO:0008237: MODIFY (IDA); TOO_GENERAL
(IEA)`. Both concern rows outside this audit and are **unchanged by it** — verified by restoring the
original file and re-running, which gives the identical 4 warnings. (An earlier single baseline run had
reported only 2; comparing against one reading of the validator is unreliable, so re-run the original
file rather than trusting a remembered count.) The `GO:0008237` pair is a real tension in the rules:
#90 is an IDA whose own evidence supports `GO:0004222`, so `MODIFY` fits it, while #91 is an IEA that
stops at the general term by construction, so `TOO_GENERAL` fits it — and the consistency check wants
one action. That is a question about the consistency rules, not about these verdicts, and is left for
a separate pass.
