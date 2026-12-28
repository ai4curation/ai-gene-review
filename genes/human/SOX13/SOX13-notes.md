# SOX13 review notes

Manual SOXD review for PTHR45789. Automated deep research through the Perplexity
recipe was unavailable in this checkout, so the review uses the fetched GOA rows,
the cached SOX13 UniProt record, cached publications, Reactome summaries, the
PTHR45789 member inventory, and the existing TCF7 and SOX-family reviews.

Key evidence:

- PMID:10871192 directly supports the SOX13 DNA-binding and localization rows:
  "Recombinant SOX13 protein bound to the SOX consensus DNA motif AACAAT" and
  human pancreatic islet staining was "mostly cytoplasmic"; the mouse pancreas
  signal was both nuclear and cytoplasmic.
- PMID:20028982 shows direct SOX13-HHEX binding and the Wnt/TCF regulatory
  consequence: "Hhex is able to block the SOX13-dependent repression of Wnt/TCF
  activity by displacing SOX13 from the SOX13 x TCF1 complex."
- PMID:17218525 is a mouse immune paper. It supports the TCF1/Wnt connection and
  gamma-delta T-cell differentiation: Sox13 transgenic mice showed that "this
  transcription factor promotes gammadelta T cell development while opposing
  alphabeta T cell differentiation."
- PMID:26525805 is a mouse oligodendrocyte paper. Sox13 binds the same myelin
  gene promoter sites as Sox5 and Sox6 in vitro but Sox13 deletion alone "did
  not interfere with oligodendroglial development"; it is therefore kept as a
  plausible non-core transferred row, not used as the main SOX13 function.
- PMID:10198172 only mapped human SOX13 while characterizing mouse Sox-13
  structure and promoter fragments, so the old anatomical-structure
  morphogenesis TAS row is too broad for that evidence.

Row-level decisions:

- Accept SOX13 as a nuclear, sequence-specific Pol II DNA-binding repressor and
  accept the direct negative regulation of Wnt/TCF transcriptional output.
- Keep gamma-delta T-cell, oligodendroglial, brown-fat, homodimerization, and
  cytoplasmic rows as non-core.
- Remove all bare GO:0005515 rows under the generic protein-binding policy,
  while capturing the TCF1 and HHEX interactions in the Wnt/TCF core-function
  evidence.
- Mark broad anatomical morphogenesis and PAINT cell fate commitment as
  over-annotated; the SOX13 evidence supports specific immune, Wnt, neural, and
  adipocyte contexts instead.
