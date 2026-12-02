# AFR1 notes

## Scope

- Current record: UniProt `J9VME1`, FungiDB `CNAG_00730`, Cryptococcus
  neoformans H99.
- AFR1 was prioritized after the Candida calcineurin/TOR/chitin synthase target
  genes because it is the major Cryptococcus ABC efflux pump for azole
  resistance.
- The current GOA record contains no PAINT/IBA rows; this review rests on the
  Basso et al. heterologous transport assays, the Chang et al. H99 deletion
  phenotypes, UniProt/ARBA exact-function transfer, and InterPro2GO domain
  rows.

## Evidence read

- `PMID:25630649` is abstract-only in the local cache. The abstract directly
  states that C. neoformans AFR1 cDNA expression in S. cerevisiae increased
  azole MICs, reduced intracellular tritiated fluconazole, and made
  ATP-dependent fluconazole transport detectable in post-Golgi vesicles.
- UniProt curates `PMID:25630649` as experimental support for Afr1 cell-membrane
  localization; that stable record was used rather than an uncached full-text
  GFP-localization paraphrase.
- `PMID:29378705` is also abstract-only locally. Its abstract is enough to show
  that AFR1 is the major efflux pump in the representative C. neoformans H99 and
  C. gattii R265 strains, because deleting AFR1 sharply reduced resistance to
  three xenobiotics and three triazoles.

## Deep Research

- `just deep-research CRYN9 AFR1 --provider perplexity` could not run because
  the local deep-research client only exposed `claude_code` in this workspace.
  I recorded the focused literature check here instead of creating a manual
  provider-named file.

## Review Decisions

- Accept direct and ARBA `GO:0140394` ABC-type azole transporter activity as a
  specific core molecular-function row, add `GO:0008559` ABC-type xenobiotic
  transporter activity for the non-azole substrate range, and keep `GO:0045117`
  plus `GO:1990961` as the azole and plasma-membrane xenobiotic export process
  rows.
- Accept ATP binding, ATP hydrolysis, generic ABC-type transporter activity, and
  ATPase-coupled transmembrane transporter activity as correct conserved ABC
  pump properties, while using exact azole and broader xenobiotic transporter
  terms to cover the core substrate range.
- Accept plasma membrane from the Basso et al. localization and the UniProt
  SubCell/ARBA row.
- Mark `GO:0016020` membrane and `GO:0055085` transmembrane transport as
  correct but too general because GOA already carries plasma membrane and azole
  transmembrane transport.
