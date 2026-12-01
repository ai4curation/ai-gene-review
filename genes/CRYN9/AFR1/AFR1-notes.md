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
- The full text of `PMID:25630649` also localized GFP-tagged C. neoformans and
  C. gattii Afr1/Afr2/Mdr1 proteins mostly to the S. cerevisiae cell surface;
  that sentence is used with `full_text_unavailable` because the local PMC
  fetcher was blocked from caching the body text.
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

- Accept direct and ARBA `GO:0140394` ABC-type azole transporter activity as the
  core molecular function, with `GO:0045117` as its logical biological-process
  consequence.
- Accept ATP binding, ATP hydrolysis, generic ABC-type transporter activity, and
  ATPase-coupled transmembrane transporter activity as correct conserved ABC
  pump properties, while using the exact azole transporter term as the core
  activity.
- Accept plasma membrane from the Basso et al. localization and the UniProt
  SubCell/ARBA row.
- Mark `GO:0016020` membrane and `GO:0055085` transmembrane transport as
  correct but too general because GOA already carries plasma membrane and azole
  transmembrane transport.
