# NSNH manual notes

## Literature

- `PMID:10409664` is the primary L. major NSNH enzymology and structure paper.
  The local cache is abstract-only. It reports cloning, overexpression in E.
  coli, purification to >95% homogeneity, nonspecific nucleoside hydrolase
  activity, preferred inosine and uridine substrates, weaker activity on
  adenosine, guanosine and cytidine, a 2.5-A crystal structure with a
  calcium-bound active site, and nanomolar inhibition by iminoribitol
  transition-state analogs.

## GO term decisions

- `GO:0047724` inosine nucleosidase activity, `GO:0045437` uridine nucleosidase
  activity and `GO:0008477` purine nucleosidase activity are accepted as core
  activities. Inosine is the best natural substrate, uridine is also favored,
  and the enzyme retains weaker but real activity against the other assayed
  purine nucleosides.
- `GO:0005509` calcium ion binding is accepted because the crystal structure
  found Ca(2+) in the active site.
- `GO:0006218` uridine catabolic process is proposed because NSNH hydrolyses
  uridine to uracil and D-ribose, with uridine the second-best natural substrate
  in the published kinetic comparison.
- `GO:0016799`, hydrolase activity hydrolyzing N-glycosyl compounds, is true
  but too general beside the accepted nucleosidase descendants.
- `GO:0043101`, obsolete purine-containing compound salvage, is modified to
  `GO:0006152` purine nucleoside catabolic process. QuickGO marks GO:0043101
  obsolete and does not return a live replacement or consider target; QuickGO
  also marks `GO:0006166` purine ribonucleoside salvage obsolete. The live
  purine nucleotide/ribonucleotide salvage terms describe later nucleotide
  production rather than NSNH's direct reaction, so the direct inosine hydrolysis
  step is best captured as catabolism to hypoxanthine and ribose.

## PANTHER and PAINT

UniProt places P83851 in `PTHR12304:SF4`, the uridine nucleosidase subfamily of
the inosine-uridine-preferring nucleoside hydrolase family. The local PANTHER
19.0 tree does not contain P83851, so `just phylo LEIMA NSNH` cannot inspect
where it would sit. The unreviewed UniProt L. major record Q4QDN1 has the same
subfamily and the same VEuPathDB locus (`LMJF_18_1580`) and is a PAINT seed for
`GO:0008477` and `GO:0045437` at PTN000266727. A PAINT question is recorded to
ask whether these IBAs should also reach the reviewed P83851 record.
