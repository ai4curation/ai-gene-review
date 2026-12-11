# P43152 manual deep research

Automated Falcon/Perplexity deep research was unavailable in this checkout, so this file records the manual literature search used for the P43152 review.

## Search summary

- Queried `P43152`, `HPRT_LEIDO`, `LDBPK_210980`, `LdBPK_210980`, `Leishmania donovani hypoxanthine-guanine phosphoribosyltransferase`, and `Leishmania donovani HGPRT glycosome`.
- The original cloning paper is PMID:8577321. Its abstract reports cloning the 211-aa `hgprt` open reading frame, complementing hypoxanthine and guanine phosphoribosylating deficiencies in Escherichia coli, and purifying recombinant enzyme that accepts hypoxanthine and guanine but not adenine or xanthine.
- PMID:9430693 directly localizes L. donovani HGPRT to the glycosome by confocal and immunoelectron microscopy and shows that the C-terminal Ser-Lys-Val signal is required for this targeting.
- PMID:9235951, PMID:16597468, and PMID:16603734 establish the redundant purine-salvage genetics: `hgprt` single-null mutants remain viable, but combined HGPRT/XPRT loss makes purine acquisition unsustainable unless the adenine aminohydrolase route is chemically bypassed.

## Curation interpretation

P43152 is a bona fide HGPRT with two phosphoribosyltransferase activities: hypoxanthine to IMP and guanine to GMP. The guanine activity is real, but PMID:16603734 argues against making the `GO:0032263 GMP salvage` process core because "all exogenous purines are funneled to hypoxanthine and/or xanthine by L. donovani". The exact molecular-function rows should be accepted, the exact GMP-salvage process should be kept as non-core, and obsolete or broad purine-salvage process rows should be reviewed against the `GO:0032264 IMP salvage` core.

A 2026-12-09 QuickGO query of the `GO:0032264 IMP salvage` is_a/part_of ancestor set did not return `GO:0046100 hypoxanthine metabolic process`. `GO:0046100` is true for HGPRT's hypoxanthine substrate flux, but `GO:0032264` is a lateral exact-process term rather than its formal GO descendant.

Live broad terms such as `GO:0006177 GMP biosynthetic process` can be marked `TOO_GENERAL` when they are correct but uninformative relative to a specific kept row; obsolete rows such as `GO:0006166 purine ribonucleoside salvage`, `GO:0006178 guanine salvage`, and `GO:0043101 purine-containing compound salvage` need `MODIFY` or `MARK_AS_OVER_ANNOTATED` because a retired GO class cannot be kept.

The direct L. donovani localization paper supersedes the PTHR43340 cytosol transfer for this taxon. `GO:0005737 cytoplasm` is true only as a broad ancestor of `GO:0020015 glycosome`; `GO:0005829 cytosol` is contradicted by exclusive glycosomal targeting.
