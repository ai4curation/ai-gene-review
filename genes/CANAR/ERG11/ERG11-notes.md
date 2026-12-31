# CANAR ERG11 notes

## Scope

The review was seeded with `just fetch-gene CANAR ERG11`. GOA has seven IEA
rows for this protein: three InterPro-derived P450/cofactor molecular-function
rows, one UniProt EC row for sterol 14-demethylase activity, one ARBA row for
ergosterol biosynthesis, one UniProt SubCell row for generic membrane
localization, and one InterPro-derived paired-donor oxidoreductase parent.

Candida auris is absent from the current PAINT leaf-GAF inventory, so there are
no GO_REF:0000033 IBA rows to review for this gene. `just paint-losses CANAR
ERG11` reports that UniProt A0A2H4QC40 is not a leaf of the cached PTHR24304
tree, so IRD/IKR losses cannot be assessed on this lineage.

## Automated research

`just deep-research-falcon CANAR ERG11 --fallback perplexity-lite` failed
because the installed provider list only exposed `claude_code`. The fallback
provider mapped to unavailable `perplexity`. No provider-authored deep-research
file was created; the review is based on cached primary papers and the local
UniProt record.

## Literature

- Chowdhary et al. surveyed 350 Indian C. auris isolates and found Erg11 Y132
  or K143 substitutions in most of the sequenced fluconazole-resistant strains,
  while wild-type ERG11 genotypes appeared in low-MIC isolates [source: PMID:29325167 "ERG11 sequences of C. auris exhibited amino acid substitutions Y132 and K143 in 77%"].
- Healey et al. cloned C. auris ERG11 alleles into a low-copy Saccharomyces
  cerevisiae expression plasmid and showed that the Y132F and K143R alleles,
  but not I466M, Y501H, or clade polymorphisms alone, elevate fluconazole and
  voriconazole MICs [source: PMID:30082281 "S. cerevisiae that expressed C. auris Erg11-Y132F or Erg11-K143R exhibited elevated MICs to fluconazole"].
- Toepfer et al. expressed wild-type C. auris Erg11, Erg11-Y132F, and
  Erg11-K143R in a sensitized S. cerevisiae platform lacking background drug
  efflux pumps; the C. auris enzymes complemented deletion of S. cerevisiae
  ERG11, the mutant alleles reduced fluconazole/voriconazole susceptibility,
  and purified CauErg11 preparations supported azole type-II binding
  measurements. The authors described CauErg11 as an essential contributor to
  sterol biosynthesis [source: PMID:36836283 "CauERG11-6×His and its Y132F and K143R mutants complemented deletion of the native S. cerevisiae ERG11"] [source: PMID:36836283 "an essential contributor to sterol biosynthesis"].
- The exact CYP51 molecular function is supported directly for Candida orthologs:
  purified C. albicans CaCYP51 bound lanosterol and eburicol in substrate-binding
  assays [source: PMID:20625155 "bound the CYP51 substrates lanosterol and eburicol"],
  and C. glabrata ERG11 promoter shutoff depleted ergosterol while accumulating
  lanosterol and 4,14-dimethylzymosterol [source: PMID:11600353 "large amounts of lanosterol and 4,14-dimethylzymosterol were accumulated"].

## Review decisions

- Accept the EC-derived `GO:0008398` sterol 14-demethylase row and the ARBA
  `GO:0006696` ergosterol biosynthetic process row. C. auris has no PAINT IBA
  for ERG11, but the exact activity is supported by a CYP51-specific InterPro
  hit on the C. auris protein, UniProt EC/Rhea prediction, C. auris ERG11
  complementation of S. cerevisiae ERG11 deletion, and close-Candida ortholog
  evidence.
- Modify generic InterPro `monooxygenase activity` and paired-donor
  `oxidoreductase activity` rows to the exact sterol 14-demethylase activity.
  Their GOA WITH/FROM evidence uses generic P450 signatures, but the C. auris
  UniProt record also carries the CYP51-specific `IPR050529` hit and recombinant
  CauErg11 complements an ERG11 deletion.
- Keep heme binding and iron ion binding as true but less-informative cofactor
  statements: the heme iron enables the CYP51 reaction, but the core molecular
  function is sterol 14-demethylase activity.
- Keep the current generic `membrane` row because C. auris Erg11 has a predicted
  N-terminal transmembrane helix and UniProt maps the entry to membrane. Do not
  assert ER membrane yet: fungal ERG11 orthologs support that expectation, but
  the C. auris GOA row's own evidence is only the generic UniProt membrane
  prediction and direct native ER localization remains to be shown.
- Do not propose a `response to drug`-type biological-process term from the azole
  resistance literature. Erg11 is the azole target, and its Y132F/K143R
  substitutions show target engagement and altered drug susceptibility rather than
  a normal Erg11 role in executing a drug-response process.
