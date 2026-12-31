# pncA (P21369) curation notes

- Context: reviewed as a representative member of MODULE:nad_biosynthesis_salvage
  (L-aspartate de novo and salvage routes to NAD+).
- Sources: UniProt entry (pncA-uniprot.txt), GOA annotations (pncA-goa.tsv), the cached
  publications cited in the review, and the OpenScientist report
  (pncA-deep-research-openscientist.md), which was used only for literature triage.
- Many cached publications are abstract-only or title-only; where the evidence behind
  an experimental row could not be seen, the row was accepted only when the function
  is independently established, and the reason says so.
- Decisions on general terms (cytoplasm, NAD+ biosynthetic process, parent activity
  terms) follow the "correct but general is MODIFY" rule, using descendants already
  supported for this protein.

## 2026-12-31 audit of rejected rows

GO:0004040 amidase activity (IEA): over-annotated -> TOO_GENERAL. It is the direct parent of the
accepted GO:0008936 nicotinamidase activity, so it is true of PncA. The weak point is the evidence
of the row (pyrazinamide hydrolysis), and TOO_GENERAL judges the term, not the evidence.
