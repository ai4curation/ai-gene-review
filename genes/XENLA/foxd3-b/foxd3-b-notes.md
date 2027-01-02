# foxd3-b (Q9DEN3) — curation notes

## Identity and homeolog

- UniProt Q9DEN3 `FXD3B_XENLA`, gene symbol `foxd3-b`, *Xenopus laevis* (NCBITaxon:8355), 371 aa.
- Xenbase cross-reference in the UniProt record:
  [source: file:XENLA/foxd3-b/foxd3-b-uniprot.txt "Xenbase; XB-GENE-6252892; foxd3.S."] — so this entry is the
  **S-subgenome** homeolog.
- The other homeolog is **foxd3-a** (Q9DEN4, `XB-GENE-865691`, `foxd3.L`), reviewed in `genes/XENLA/foxd3-a/`.
- Note the suffix trap again: for foxd3 the `-b` entry is `.S`, while for pax3 and hes4 the `-b` entry is
  `.L`. The suffixes are UniProt's entry names, not subgenome labels. See `projects/XENBASE.md`.

## Why this review was done as a pair with foxd3-a

foxd3 is the third of the three reviewed *X. laevis* genes where both homeologs carry non-electronic GO
(hes4 and pax3 being the others). The division of evidence between the copies is the most lopsided of the
three, and is instructive:

| row | foxd3-b (this entry, `.S`) | foxd3-a (`.L`) |
| --- | --- | --- |
| GO:0003677 DNA binding IDA PMID:11335115 | yes | yes |
| GO:0045892 IDA PMID:11335115 | yes | yes |
| GO:0050768 neg. reg. neurogenesis IMP PMID:11335115 | yes | yes |
| GO:0014034 crest fate commitment | **ISS from Q9DEN4** | IMP PMID:11493569 |
| GO:0050769 pos. reg. neurogenesis | **ISS from Q9DEN4** | IMP PMID:11493569 |
| GO:0045892 IDA PMID:11493569, IMP PMID:17138566 | — | yes |
| GO:0005515 IPI, GO:0005634 IDA, GO:0001707 IMP (all PMID:17138566) | — | yes |

So this copy's only experimental rows all come from Pohl and Knöchel 2001, the paper that cloned it as
xFD-6'; everything from the other two Xenopus papers reaches it, if at all, as **ISS from its own homeolog**.

## The homeolog-to-homeolog ISS

Two rows here (GO:0014034, GO:0050769) are ISS annotations whose `WITH/FROM` is `UniProtKB:Q9DEN4`, i.e.
foxd3-a. That is a transfer between the two copies of one gene within one genome, not between species. It is
not an error — nothing restricts ISS to cross-species transfer, and because the published experiments used
unsuffixed FoxD3 constructs the evidence really does apply to both copies — but it is worth recording,
because:

1. it means the GO record contains no direct frog experiment for crest fate commitment on this entry; and
2. it propagates the donor's problems as well as its claims. The GO:0050769 donor row is judged an
   over-annotation in the foxd3-a review, so it is marked the same way here rather than being softened by
   the transfer.

This, and the parallel question of whether unsuffixed-reagent rows should be annotated to both copies or to
a gene-level entity, is raised in `suggested_questions` and belongs in the list for Xenbase.

## Verdicts and what they rest on

- **GO:0014034 neural crest cell fate commitment (ISS) → ACCEPT.** Core. FoxD3 is expressed in presumptive
  crest from the late gastrula, is sufficient to induce crest markers
  [source: PMID:11493569 "When overexpressed in the embryo and in ectodermal explants, FoxD3 induces expression of neural crest markers."], and is required for crest determination
  [source: PMID:11493569 "These data demonstrate that FoxD3 (or its closely related factor) is an essential upstream regulator of neural crest determination."].
- **GO:0045892 IDA → MODIFY** to GO:0000122. FoxD3 is a repressor
  [source: PMID:11335115 "By injections of VP16 and engrailed fusions we can demonstrate that FoxD3 acts as a negative transcriptional regulator"] of Pol II genes, including its own
  [source: PMID:11335115 "FoxD3 also inhibits its own expression, thereby acting in a negative autoregulatory loop."]; Pol II reporter repression is shown directly
  [source: PMID:17138566 "The results indicate that FoxD3 recruitment of Groucho corepressors is essential for the transcriptional repression"]. Same MODIFY as the three GO:0045892 rows on foxd3-a.
- **GO:0050768 negative regulation of neurogenesis (IMP) → MARK_AS_OVER_ANNOTATED.** A high-dose
  gain-of-function phenotype [source: PMID:11335115 "Ectopic overexpression of FoxD3 leads to an enlargement of the neural plate concomitant with a failure in neural crest formation"], indirect to FoxD3's actual work, and
  contradicted in sign by GO:0050769 on the same entry. Not removed: the phenotype is real and the full text
  was not available. Same verdict as foxd3-a.
- **GO:0050769 positive regulation of neurogenesis (ISS) → MARK_AS_OVER_ANNOTATED**, following the donor row.
- **GO:0009653 and GO:0030154 (IBA + IEA) → KEEP_AS_NON_CORE.** True but family-generic; `cell
  differentiation` is a particularly weak descriptor for a factor that maintains progenitors and restrains
  differentiation [source: PMID:21228004 "Foxd3 mediates a fate restriction choice for multipotent NC progenitors"].
- **The remaining IBA/IEA molecular-function and nucleus rows → ACCEPT.**
- **NEW GO:0001227** (DNA-binding transcription repressor activity, Pol II-specific), IDA from
  PMID:17138566: Gal4-UAS reporter repression via the eh1/GEH Groucho-recruiting motif, with
  [source: PMID:17138566 "No domains of FoxD3 were identified that were capable of activating reporter transcription"], corroborated by [source: PMID:17092955 "Engrailed-FoxD3, but not VP16-FoxD3, was identical to native FoxD3 in mesoderm-inducing activity"] and by the Gal4 assays of PMID:24252777. The same NEW row sits
  on foxd3-a. GO:0000981 is kept rather than replaced because zebrafish work suggests an earlier
  pioneer/activator phase.

## Checks and corrections made during this review

- The annotation rows, including every `supporting_entities` list, were generated directly from this gene's
  own `foxd3-b-goa.tsv` after the pax3-b mistake of copying WITH/FROM lists from the paralog.
- Reference titles were taken from the foxd3-a review and the cached publications, not written from memory;
  three titles drafted from memory were wrong and were replaced (PMID:17092955, PMID:24252777, PMID:21228004).
- Two `supporting_text` quotes carried over from foxd3-a were truncated mid-word and failed whole-word
  matching; they were completed from the cached sources. All 149 quotes across the three reviews in this
  batch now verify (`quote_check`).
- `just validate XENLA foxd3-b`: valid, with only the two standing `UV_NATIVE_TLS` warnings.

## Not done

- No deep-research file exists for this gene. foxd3-a has a Falcon deep-research file, which was not copied
  or re-run; its substantive points are cited here through the primary papers instead.
- Only PMID:17138566 has full text cached; the other five papers are abstract-only. No source defects were
  raised: the two neurogenesis rows are judged over-annotations on biological grounds, and the
  homeolog-to-homeolog ISS is raised as a question about annotation practice, not as an error.
- UniProt calls FoxD3 an essential upstream regulator of mesoderm induction on this entry
  (ECO:0000269|PubMed:11335115), but only foxd3-a carries a mesoderm formation annotation. No `NEW` row was
  proposed here: a non-core developmental role on transferred evidence is exactly the kind of claim `NEW`
  should not manufacture. Raised as a question.
