# BRAF interaction evidence

On 2027-01-01 the IntAct PSICQUIC query for P15056 returned a MITAB 2.7
response with SHA-256 `efad86feb22a12d1673ff08795f29959802b3e3b924d80ffeb0df781c343cd51`.
Two independent downloads gave the same hash.

Run `python3 intact.py > current.tsv` from this directory and compare the
output with [intact.tsv](intact.tsv). The script prints the response digest
to standard error. IntAct evolves, so retain the dated extract for this review.

The 405 matching records preserve MITAB interaction identifiers, detection
methods, interaction types and negative flags. The join uses the exact PubMed ID
and single GOA IPI partner accession in either orientation with P15056.
It excludes compound partner fields. Every one of the 118 IntAct citations
in the review matched a non-negative record for its own publication and partner.
The 91 distinct cited identifiers include complexes expanded into several
pairs. Counts of pairs are not counts of independent experiments.

A proximity measurement alone leaves binding unresolved. Co-recovery supports
association, while direct-binding assays or role-specific experiments can
justify a narrower term. The extract does not establish variant identity or
physiological context. For those details see the publication assessments.
