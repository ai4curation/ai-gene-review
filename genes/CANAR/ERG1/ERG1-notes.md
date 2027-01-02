# CANAR ERG1 notes

## Scope

The review was seeded with `just fetch-gene CANAR ERG1 --uniprot-id
A0A2H1A7G3`. UniProt names this protein by its B8441 locus tag
`B9J08_02220`, so the accession was required to fetch the intended C. auris
squalene monooxygenase.

GOA has eight automated rows for the protein: a combined EC/UniRule/InterPro
`GO:0004506` squalene monooxygenase row, TreeGrafter rows for ER location and
ergosterol biosynthesis, a combined UniRule/SubCell `GO:0005789` ER membrane
row, InterPro `GO:0016020` membrane, ARBA `GO:0016125` sterol metabolism,
combined `GO:0016126` sterol biosynthesis, and FAD binding.

C. auris is absent from the current PAINT leaf-GAF inventory, so there are no
GO_REF:0000033 IBA rows to review for this gene. `just paint-losses CANAR
ERG1` reports that UniProt A0A2H1A7G3 is not a leaf of the cached PTHR10835
tree, so IRD/IKR losses cannot be assessed on this lineage.

## Literature

- No direct C. auris ERG1 biochemical, deletion, or localization paper was
  found in local PubMed/Web searches for `"Candida auris" ERG1`, `"Candida
  auris" squalene epoxidase`, `"Candida auris" terbinafine ERG1`, or the
  locus tag `B9J08_02220`.
- Ivanov et al. profiled C. auris transcription under aprepitant/itraconazole
  synergy and found ERG1 upregulated with other ergosterol genes, but this is
  drug-response context rather than direct ERG1 function evidence.
- Bing et al. reported upregulation of chromosome V ergosterol genes,
  including ERG1, in an experimentally evolved fluconazole-resistant isolate.
  This likewise supports pathway context but not a C. auris ERG1 assay.
- Direct activity evidence comes from characterized fungal orthologs: C.
  albicans ERG1 expression in S. cerevisiae increased squalene epoxidase
  activity [source: PMID:9161422 "overexpressing the C. albicans protein SE activity was 10-fold higher than the"]; a C. glabrata erg1 mutant accumulated the
  squalene precursor while lowering ergosterol [source: PMID:15215098 "caused accumulation of the squalene precursor"]; and extra A. fumigatus erg1 copies
  or an engineered ErgA substitution connect the Aspergillus ortholog to
  terbinafine resistance [source: PMID:15215099 "identified the gene responsible for TRB resistance as the A. fumigatus squalene"] [source: PMID:16801438 "a single mutation in the ergA gene is sufficient to confer TRB resistance in A. fumigatus"].

## Review decisions

- Accept squalene monooxygenase activity. C. auris has no PAINT IBA for ERG1,
  but A0A2H1A7G3 is in the same PTHR10835:SF0 subfamily as the reviewed
  C. albicans, C. glabrata, A. fumigatus, S. cerevisiae, and S. pombe enzymes.
- Accept both ER and ER membrane. The root ER term is informative and the
  fungal PTHR10835/SF0 enzymes are ER-membrane sterol enzymes. No direct
  C. auris microscopy or fractionation paper was found.
- Accept ergosterol biosynthetic process by TreeGrafter, and modify the broad
  sterol-metabolism and sterol-biosynthesis parents to the fungal
  ergosterol-biosynthesis process.
- Mark `GO:0016020` membrane as too general because ER membrane is retained.
  Keep FAD binding as a non-core cofactor annotation.

## Follow-up

The C. auris protein still needs a stable community gene symbol in the cached
source records. The GOA `SYMBOL` column and UniProt record both use
`B9J08_02220`; the review uses `ERG1` to match the conserved fungal ortholog
and squalene monooxygenase target class.
