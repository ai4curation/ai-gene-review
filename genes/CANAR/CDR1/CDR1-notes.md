# CANAR CDR1 notes

## Scope

The review was seeded with `just fetch-gene CANAR CDR1`. GOA has twelve rows
for this protein: eight InterPro, ARBA, or UniProt electronic rows for ABC
transporter activity, ATP binding/hydrolysis, membrane localization, and
transmembrane export; and four CGD IMP rows from Toepfer et al. covering
plasma membrane, membrane, ATP hydrolysis, and xenobiotic export.

Candida auris is absent from the current PAINT leaf-GAF inventory, so there are
no GO_REF:0000033 IBA rows to review for this gene. `just paint-losses CANAR
CDR1` reports that UniProt A0A2H1A768 is not a leaf of the cached PTHR19241
tree, so IRD/IKR losses cannot be assessed on this lineage.

## Automated research

`just deep-research CANAR CDR1 --provider falcon` failed because the installed
provider list only exposed `claude_code`. The fallback `perplexity-lite`
provider also mapped to unavailable `perplexity`. No provider-authored
deep-research file was created; the review is based on cached primary papers
and the local UniProt record.

## Literature

- Kim et al. deleted `CDR1` in the fluconazole-resistant clinical isolate Ci6684
  and observed an 8-fold decrease in fluconazole MIC [source: PMID:30696744 "deletion of CDR1 was sufficient to confer an 8-fold increase in the sensitivity of C. auris to fluconazole"].
- Rybak et al. independently deleted `CDR1` and `MDR1` in resistant and
  susceptible C. auris backgrounds and reported that CDR1 deletion lowered MICs
  for all clinically available triazoles, by as much as 128-fold in their
  strains [source: PMID:30718246 "MICs for all clinically available triazoles decreased as much as 128-fold in the CDR1 deletion strains"].
- Iyer et al. identified azoffluxin as a Cdr1 efflux inhibitor and showed that
  it synergized with fluconazole by raising intracellular fluconazole
  accumulation in C. auris [source: PMID:33353950 "increasing intracellular fluconazole accumulation through inhibition of the major multidrug efflux transporter Cdr1"].
- Toepfer et al. expressed hexahistidine-tagged C. auris Cdr1 in a sensitized
  Saccharomyces cerevisiae strain lacking major endogenous efflux pumps; the
  recombinant Cdr1 exported Nile Red, conferred resistance to all tested azoles,
  and had oligomycin-sensitive ATPase activity [source: PMID:36836283 "CauMdr1-6×His and CauCdr1-6×His function were confirmed by measuring glucose-induced efflux pump activity using Nile Red as a substrate"].
- A later inhibitor study found that clorgyline analogs M19 and M25 inhibited
  Nile Red efflux by recombinant C. auris Cdr1 and uncoupled its ATPase activity
  from substrate export [source: PMID:37367600 "M19 and M25 uncouple Cdr1 ATPase activity from the active transport of substrates"].

## Review decisions

- Keep ATP binding and ATP hydrolysis for the tandem ABC nucleotide-binding
  domains.
- Keep plasma membrane for the recombinant whole-cell efflux assay and UniProt
  SubCell mapping, while noting that direct native C. auris microscopy has not
  yet been done.
- Mark generic `membrane` as too general because plasma membrane is retained.
- Refine `ATPase-coupled transmembrane transporter activity` and `ABC-type
  transporter activity` to `GO:0008559` ABC-type xenobiotic transporter
  activity.
- Refine broad `transmembrane transport` to `GO:1990961` xenobiotic
  detoxification by transmembrane export across the plasma membrane, which this
  review also retains on the existing IEA and CGD IMP rows.
