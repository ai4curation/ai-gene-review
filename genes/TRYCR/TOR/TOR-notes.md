# TOR manual notes

## Literature

- `PMID:10366712` is the Schistosoma TOR discovery paper. The local cache is
  abstract-only; the abstract says Sh-TOR is in the surface tegumental plasma
  membrane and surface pits of adult schistosomes, predicts an extracellular N
  terminus from antibody recognition of transfected Sh-TOR, and says a T. cruzi
  homolog was isolated.
- `PMID:15611259` is the first CRIT/C2 mechanistic paper. It is mainly on
  human CRIT in the local abstract, but it establishes that C2 binds CRIT
  extracellular domain 1 and that the peptide blocks C3 convertase formation.
- `PMID:18781865` is the T. cruzi strain and overexpression paper. The abstract
  reports stage-restricted protein expression, increased classical- and
  lectin-pathway lysis resistance after Y-strain CRIT overexpression, no
  equivalent alternative-pathway resistance, and rescue of lytic activity by
  excess C2.
- `PMID:19783051` is the T. cruzi lectin-pathway paper. The abstract reports
  that infectious T. cruzi inhibits lectin-pathway activation and complement
  killing by expressing CRIT, that CRIT-derived peptides inhibit C2 binding to
  the T. cruzi surface, and that CRIT extracellular domain 1 inhibits MASP2
  cleavage of C2 and impairs C3 convertase formation.
- `Q5J7P3` is flagged as a fragment in UniProt, so the N-terminal boundary is
  unresolved and residue numbering for the extracellular C2-binding domain
  should be treated as provisional.
- The UniProt `CC:SUBCELLULAR LOCATION` note that places Q5J7P3 on the
  "surface tegumental plasma membrane" is likely a cross-species wording
  carryover from the Schistosoma TOR paper; T. cruzi has a plasma membrane but
  no tegument.

## GO term decisions

- TOR/CRIT gets `GO:0001848` complement binding rather than `GO:0004875`
  complement receptor activity. Despite the protein name, the GO receptor term
  is a signaling-receptor term; the T. cruzi data show C2 binding and
  complement inhibition, but not signal transmission into the parasite.
- `GO:0045959` and `GO:0001869` are added for the classical and lectin pathways.
  A more specific symbiont-mediated term is still missing. `GO:0141115`,
  symbiont-mediated suppression of host complement activation by inactivation
  of complement proteins, fits Leishmania GP63 cleavage of C3b but not TOR/CRIT
  blocking of C2 binding and C2 cleavage.
- The protein is a multi-pass plasma-membrane protein with an extracellular
  C2-binding N-terminal loop, so the whole gene product is annotated to
  `GO:0005886` plasma membrane rather than to `GO:0009897` external side of
  plasma membrane.

## PANTHER and PAINT

UniProt places Q5J7P3 in `PTHR12479:SF10`, near parasite TOR/CRIT proteins inside
the broader LAPTM/TOR family `PTHR12479`. The only PANTHER-derived GOA row is
the GO_REF:0000118 TreeGrafter `GO:0005765` lysosomal membrane row from
`PANTHER:PTN002647657`, and that location does not fit the characterized
surface complement inhibitor. A candidate PAINT request is recorded to ask
whether this family should separate the TOR/CRIT branch from lysosomal LAPTM
nodes and, if the Schistosoma/T. cruzi branch supports it, place plasma membrane
on TOR/CRIT instead.
