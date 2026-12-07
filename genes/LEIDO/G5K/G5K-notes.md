# G5K curation notes

## 2026-12-06

- `just fetch-gene LEIDO G5K` created the review seed, the UniProt and GOA files, and cached PMID:29777624 from PMC as full text. I did not re-fetch any existing publication cache.
- `just deep-research LEIDO G5K --provider perplexity` could not run because this checkout exposes only the `claude_code` deep-research provider. I treated the failed run as a provider unavailability, not a reason to create a fake provider file, and used this notes file plus `G5K-deep-research-manual.md` for manual synthesis.

## Evidence synthesis

- Sienkiewicz, Ong and Fairlamb biochemically characterized recombinant *L. donovani* G5K and showed that it is a bona fide glutamate 5-kinase, not the alternative aspartokinase that had been suggested as a possible assignment. The direct IDA rows for `GO:0004349` and `GO:0055129` are therefore core and should be kept.
- The enzyme is ATP-dependent: the coupled kinase assay followed ATP conversion to ADP, ATP was varied as a substrate, and GTP, CTP and UTP did not substitute as phosphate donor. The broad InterPro `GO:0005524` ATP-binding row is true for this substrate-binding activity.
- Size-exclusion chromatography measured the purified enzyme near the mass expected for a tetramer. `GO:0042802` identical protein binding is therefore supported, but it is an assembly property of the catalytic enzyme, not a second core molecular activity.
- The attempted second-allele deletion was suggestive but not conclusive for essentiality. I used that result to motivate a suggested question and experiment, not to add a growth or viability GO process.
- The PMID:29777624 biochemical study varied MgCl2/free Mg2+ in the purified LdG5K kinase assay, and the UniProt record curates Mg(2+) as an `ECO:0000269` cofactor from that paper. The metal cofactor merits a `NEW` `GO:0000287` magnesium ion binding row, but not a separate core molecular function.
- Candidate IBA scope query, not an asserted PAINT/GOA defect: A0A0R6Y3I5 already receives PANTHER/TreeGrafter-derived GO_REF:0000118 and GO_REF:0000120 electronic rows for cytosol, glutamate 5-kinase activity and L-proline biosynthetic process, so only the GO-Central IBA evidence code is absent. Check whether this UniProt accession and taxon are in scope for GO-Central IBA export before filing any upstream PAINT/GOA request.
