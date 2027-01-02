# RBP4 (P02753) review notes

## Function summary

RBP4 is the plasma retinol-binding protein, a secreted lipocalin made mainly by
hepatocytes (also adipocytes). It binds one all-trans-retinol in its calyx and carries
it in blood as a 1:1 complex with transthyretin (TTR), which keeps the 21 kDa protein
from glomerular filtration. At target cells it docks to the receptor STRA6, which
moves retinol into the cell [source: PMID:17255476 "STRA6 binds to RBP with high affinity and has robust vitamin A uptake activity from the vitamin A-RBP complex"] [source: PMID:22665496 "The plasma membrane protein STRA6 transports vitamin A from its blood carrier retinol binding protein (RBP) into cells"]. RBP4 itself is a soluble carrier, not a membrane
transporter.

- Rbp4-null mice: low serum retinol, impaired vision at weaning, hepatic stores cannot
  be mobilized [source: PMID:10469643 "Retinol-binding protein (RBP) is the sole specific transport protein for retinol (vitamin A) in the circulation"]. The eye depends
  more than other tissues on RBP-bound retinol [PMID:12484775].
- Human loss of function (Ile41Asn/Gly74Asp compound heterozygotes; c.111+1G>A
  homozygotes): undetectable serum RBP, about one sixth of normal retinol, night
  blindness and RPE atrophy, iris coloboma, acne [PMID:9888420, PMID:10232633,
  PMID:23189188].
- Dominant missense RBP4 variants cause microphthalmia/anophthalmia: they lose
  retinol binding but bind STRA6 more tightly, blocking delivery from wild-type
  protein, including at the placenta [PMID:25910211].
- Developmental phenotypes in Rbp4-null mouse embryos (heart trabeculation, other
  organs) appear transiently or only on restricted maternal vitamin A diets
  [PMID:12663486, PMID:15994349]: indirect consequences of retinol supply.
- RBP4 as an adipokine that causes insulin resistance [PMID:16034410] is contested in
  humans [PMID:17003346].

## Review decisions (summary)

- Core: molecular carrier activity / all-trans-retinol binding; retinol transport;
  extracellular region (plasma).
- `retinol transmembrane transporter activity` rows modified to molecular carrier
  activity (STRA6 performs the membrane step).
- `retinoid metabolic process` / `retinol metabolic process` modified to retinol
  transport (RBP4 catalyses nothing).
- Eye development and embryonic retina morphogenesis kept as non-core (robust human and
  mouse genetics, but mediated through retinol supply).
- Other organ-development, immunoglobulin, gluconeogenesis, glucose homeostasis,
  gut-epithelium and rat expression-response rows marked as over-annotations of
  indirect retinoid-supply or adipokine effects.
- Bare protein binding rows (TTR from several species; HESX1 from BioPlex) removed as
  uninformative; the TTR interaction itself is real.
- Exosome HDA rows marked over-annotated (abundant plasma/urine protein).
- `response to retinoic acid` (IDA, PMID:571335) and `positive regulation of insulin
  secretion` (IMP, PMID:16034410) left UNDECIDED: the cached abstracts do not address
  these processes and the full texts were not available.
