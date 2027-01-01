# CDK4 interaction evidence

The [MITAB extract](intact.tsv) contains 262 assay records from IntAct
PSICQUIC for P11802 retrieved on 2027-01-01. Each match requires the same
publication and single GOA IPI partner in either orientation. All 126
IntAct citations in the review match a non-negative record in the table.
They cite 102 different interaction IDs because complexes can yield several
partner pairs. These are not counts of independent experiments.

Run `python3 intact.py > current.tsv` here to compare the current release
with the extract. Two downloads returned the same raw response SHA-256
`fe23f2bb7a85a090705827177602345592df122518df6db0e2c3b3f5c719ecfd`.
The script prints the digest on standard error and stops at the page limit.
Changes in live data may change the digest or extracted rows.

The method and type columns distinguish proximity, complex association,
kinase assays and direct interaction. A phosphorylation experiment can
support substrate engagement without demonstrating stable binding. The
extract does not resolve the constructs or establish physiological relevance.
Use the publication and partner together to locate each assay.
