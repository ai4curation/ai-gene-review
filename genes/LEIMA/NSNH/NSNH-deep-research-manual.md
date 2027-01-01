# Manual deep research for Leishmania major NSNH

Automated deep research with the requested Perplexity provider was unavailable
in this environment; the installed `deep-research-client` exposed only the
`claude_code` provider, which cannot run without `agentapi`.

## Identity

- UniProtKB:P83851 (`IUNH_LEIMA`) is L. major non-specific nucleoside
  hydrolase, gene symbol `NSNH`.
- The reviewed record carries EC 3.2.2.2 for inosine + water = hypoxanthine +
  D-ribose and EC 3.2.2.3 for uridine + water = D-ribose + uracil.
- UniProt places P83851 in `PTHR12304:SF4`, the uridine nucleosidase subfamily
  of the IU-NH family.

## Literature findings

- Shi, Schramm and Almo cloned the full-length L. major nucleoside hydrolase
  cDNA, expressed the enzyme in E. coli, purified it to >95% homogeneity, and
  identified it as a nonspecific nucleoside hydrolase that recognizes inosine
  and uridine as favored substrates while retaining significant activity toward
  all naturally occurring purine and pyrimidine nucleosides.
- The same paper solved a 2.5-A structure and found a Ca(2+) ion in the active
  site coordinated by Asp-10, Asp-15, Thr-126 and Asp-241.
- The measured natural-substrate preference was inosine > uridine >> adenosine
  and guanosine > cytidine, with relative kcat values 100, 27, 0.5, 0.5 and
  0.3 respectively.

## PAINT note

The Pseudomonas aeruginosa `nuh` review records that PAINT node PTN000266727 in
PTHR12304 is seeded by the L. major nonspecific nucleoside hydrolase Q4QDN1 for
both `GO:0008477` purine nucleosidase activity and `GO:0045437` uridine
nucleosidase activity. P83851 has the same PANTHER subfamily as Q4QDN1 but is
not itself a PANTHER 19.0 leaf in the local tree, so the reviewed record has no
IBA rows to evaluate.
