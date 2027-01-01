# pax3-b (Q0IH87) — curation notes

## Identity and homeolog

- UniProt Q0IH87 `PAX3B_XENLA`, gene symbol `pax3-b`, *Xenopus laevis* (NCBITaxon:8355).
- Xenbase cross-reference in the UniProt record: `DR Xenbase; XB-GENE-6252072; pax3.L.` — so this entry is the
  **L-subgenome** homeolog.
- The other homeolog is **pax3-a** (Q645N4, `XB-GENE-482744`, `pax3.S`), reviewed in `genes/XENLA/pax3-a/`.
- As with hes4 and foxd3, the `-a` / `-b` suffixes in UniProt do **not** encode the subgenome: for pax3 the
  `-b` entry is `.L`, for hes4 the `-b` entry is `.L`, but for foxd3 the `-b` entry is `.S`. Only the
  `DR Xenbase;` line settles it. See `projects/XENBASE.md`.

## Why this review was done as a pair with pax3-a

pax3 is one of the three reviewed *X. laevis* genes where **both** homeologs carry experimental GO rows
(the others being hes4 and foxd3). Both entries carry the same experimental rows from the same three
papers, because every published Xenopus Pax3 experiment uses **unsuffixed** reagents:

| row | pax3-b (this entry, `.L`) | pax3-a (`.S`) |
| --- | --- | --- |
| GO:0014029 IGI PMID:15691759 (with msx1) | yes | yes |
| GO:0014029 IMP PMID:17409353 | yes | yes |
| GO:0014034 IMP PMID:15843410 | yes | yes |
| GO:0014034 IGI PMID:15843410 (with zic1) | — | yes |
| GO:0008543 IGI PMID:15691759 (with fgf8) | yes | yes |
| GO:0016055 IGI PMID:15691759 (with a Wnt) | yes | yes |
| GO:0048785 IMP PMID:17409353 | yes | yes |
| GO:0005654 TAS Reactome R-XLA-9835813 | — | yes |

So the two entries differ only in two rows, neither of which reflects a homeolog-specific experiment: the
GO:0014034 IGI that GOA made on pax3-a only, and a Reactome nucleoplasm TAS that reaches pax3-a only.
This review therefore reaches the same verdicts as pax3-a throughout, which is also what the
project's remap file already records for Q0IH87.

## Verdicts and what they rest on

- **GO:0014029 neural crest formation ×2 → MODIFY** to `NTR neural plate border formation` **plus**
  `GO:0014034 neural crest cell fate commitment`. This is the remapping already recorded for Q0IH87 in
  `projects/NEURAL_CREST_FORMATION_OBSOLETION/remap/A_border_signalling.tsv`, and it matches pax3-a.
  Pax3 is a border specifier induced by Wnt and FGF8 through Msx1
  [source: PMID:15691759 "Msx1 and Pax3 are both required for neural crest formation, display overlapping but nonidentical activities, and that Pax3 acts downstream of Msx1"], and the requirement sits downstream of
  the border-inducing signals [source: PMID:17409353 "Pax3 is required for both NC and HG formation downstream of NPB-inducing signals"]. GO:0014029 is proposed for obsoletion because its definition describes forming
  the border region while its placement is under epithelial to mesenchymal transition.
- **GO:0014034 ×2 → ACCEPT.** Pax3 with Zic1 commits border cells to crest
  [source: PMID:15843410 "co-presence of Pax3 and Zic1 is essential for the initiation of neural crest differentiation"], and the pair directly activates the crest specifiers
  [source: PMID:24360906 "We demonstrated that the neural border specifiers Pax3 and Zic1 are direct upstream regulators of neural crest specifiers Snail1/2, Foxd3, Twist1, and Tfap2b."].
- **GO:0008543 FGF receptor signaling and GO:0016055 Wnt signaling, ×2 each → MARK_AS_OVER_ANNOTATED.**
  Pax3 is a transcriptional target and integrator of both signals, not a transducer. The genetic
  interactions are real, so these are not removals; the biology is carried by the border and crest terms.
  Mirrors pax3-a.
- **GO:0048785 hatching gland development ×2 → KEEP_AS_NON_CORE.** Well supported — Pax3 without Zic1
  promotes hatching gland fate [source: PMID:17409353 "Pax3 and Zic1 are necessary and sufficient to promote hatching gland and preplacodal fates, respectively, whereas their combined activity is essential to specify the neural crest"] — but an anamniote-specific border derivative rather than the conserved core.
- **GO:0045893 ISS → MODIFY** to GO:0045944, the Pol II-specific child, supported directly in frog
  [source: PMID:24360906 "These data show that Pax3 exerts a positive autoregulation on its own transcription and suggest new putative regulatory elements mediating this regulation."].
- **GO:0007399 nervous system development IBA → KEEP_AS_NON_CORE.** Node PTN001551336 is seeded by mouse,
  fly and zebrafish Pax/paired-class members; true but family-generic.
- **NEW GO:0001228** (DNA-binding transcription activator activity, Pol II-specific), IDA from
  PMID:24360906: EMSA on the snail2 element with a mutated-site control plus translation-independent
  activation of snail2 and pax3. The same NEW row sits on pax3-a; that paper is not among this entry's
  GOA references, so the activator activity is a genuine coverage gap on both homeologs.

## Checks and corrections made during this review

- The `supporting_entities` (WITH/FROM) lists were first drafted from the paralog's review and were wrong
  for six rows. They were regenerated from this gene's own `pax3-b-goa.tsv`; the GO:0005634 and GO:0006357
  IBA nodes in particular have different seed sets from pax3-a's (PTN002552508 here). Validation catches
  this, and the lesson is that WITH/FROM must always be read from the gene's own GOA file.
- All 13 publication quotes and all 7 UniProt quotes used here were verified verbatim before writing.
- `just backfill-record-sections` added `record_section` to the 5 UniProt quotes.
- `just validate XENLA pax3-b`: valid, with only the two standing `UV_NATIVE_TLS` warnings.

## Not done

- No deep-research file exists for this gene; the review rests on the cached publications, the UniProt
  record, and the pax3-a review's comparator work.
- PMID:15691759 and PMID:15843410 are abstract-only in the cache. PMID:17409353 and PMID:24360906 have
  full text. No source defects were raised: the two pathway-membership rows are judged over-annotations on
  biological grounds, not curation errors.
- UniProt records two splice isoforms for Q0IH87, with PMID:15843410 cited for isoform 2, but no GOA row
  on this entry is isoform-specific. Raised as a question rather than annotated.
