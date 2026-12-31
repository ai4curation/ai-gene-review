# GOA rows with a missing GO shorthand

## ECO:0007744 (added 2026-11-07)

QuickGO can return an annotation with an ECO identifier but a null `goEvidence`.
The CACAO A5FI22 / GO:0042953 / PMID:40050408 row supplies ECO:0007744,
"combinatorial computational and experimental evidence used in manual assertion".
This is a statement about that source row, not a claim that every annotation
with this ECO identifier lacks a GO shorthand. The existing LAMBD/stf cache
contains the same ECO identifier with an explicit EXP value, which is retained.

On 2026-11-07, neither ECO's direct nor derived GAF mapping file, nor GO's
ECO usage constraints, contained ECO:0007744. Their exact snapshots are in
`analysis/goa_eco_only_import/review-followup/`. We therefore do not manufacture
an EXP, IMP or ISS source code from another gene's row. Revisit the fallback
when an authoritative mapping or corrected source row becomes available.

The fetcher preserves the ECO identifier in `ECO ID` and the missing shorthand
as an empty `GO EVIDENCE CODE` cell. Null display/sort fields, including date
and GO ID, serialize as empty cells without raising during sorting. The shared
`source_evidence_code` helper strips whitespace, prefers a supplied GO shorthand,
and otherwise preserves the supplied ECO identifier. The validator, seeder and
raw-TSV readers use this helper; no downloaded TSV is rewritten.

The schema explicitly accepts ECO:0007744. Its generated Python enum member is
`EvidenceType.ECOCOLON0007744`. Unknown ECO values still fail schema validation.
Strict matching and repeat seeding retain the literal source identifier, including
its qualifier and reference, rather than silently changing annotation payloads.

For reporting and evidence-support policy, the shared experimental category
includes ECO:0007744 because its definition explicitly includes experimental
evidence. Literature selection, target experimental coverage, orphan-curated
counts and tabular method classification therefore retain it. A broad EXP
compliance rule also applies to this experimental component; this is a coarse
policy category, not an ECO-to-GAF equivalence or an inference of IDA/IMP.
Exports still retain the literal evidence identifier alongside the method group.
The tabular export retains its established `EXP` method label for explicit EXP
rows. Other existing method labels are unchanged; ECO:0007744 receives the
`Experimental` method group without changing its evidence identifier.

Sources checked on 2026-11-07:

- [QuickGO annotation response for A5FI22](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=A5FI22&includeFields=goName&includeFields=taxonName&includeFields=name&limit=200)
- [OLS ECO:0007744 record](https://www.ebi.ac.uk/ols4/api/ontologies/eco/terms?obo_id=ECO:0007744)
- [ECO direct GAF mapping](http://purl.obolibrary.org/obo/eco/gaf-eco-mapping.txt)
- [ECO derived GAF mapping](http://purl.obolibrary.org/obo/eco/gaf-eco-mapping-derived.txt)
- [GO ECO usage constraints](https://github.com/geneontology/go-site/blob/master/metadata/eco-usage-constraints.yaml)

## ECO:0000312 (added 2026-12-25)

A second ECO identifier reaches a GOA file the same way. The yeast RAD54
(`UniProtKB:P32863`) `GO:0000724` row, assigned by SGD and citing PMID:32502392,
arrives as ECO:0000312, "imported information used in manual assertion", with the
`GO EVIDENCE CODE` cell empty. As with ECO:0007744, this is a statement about the
source rows observed, not a claim that every annotation carrying this ECO
identifier lacks a GO shorthand.

The schema accepts ECO:0000312; its generated Python enum member is
`EvidenceType.ECOCOLON0000312`. `src/ai_gene_review/evidence.py` deliberately
leaves it out of both the experimental and the literature sets (it is absent from
`EXPERIMENTAL_EVIDENCE_CODES`, from which `LITERATURE_EVIDENCE_CODES` is derived):
unlike ECO:0007744, whose definition
explicitly includes experimental evidence, "imported information" asserts nothing
about how the claim was established, so it earns neither category.

Checked on 2026-12-25, against the same four sources used for ECO:0007744:

- QuickGO returns the row with `evidenceCode` ECO:0000312 and `goEvidence` null,
  confirming the empty cell is upstream and not a fetcher artifact.
- OLS gives the label "imported information used in manual assertion".
- ECO's direct GAF mapping (48 lines) does not contain ECO:0000312.
- ECO's derived GAF mapping (1449 lines) does not contain ECO:0000312.
- GO's ECO usage constraints (323 lines) do not contain ECO:0000312.

So no EXP, IMP or ISS shorthand can be derived for it either, and the literal
identifier is retained. Revisit if an authoritative mapping appears.

Sources checked on 2026-12-25:

- [QuickGO annotation response for P32863 / GO:0000724](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P32863&goId=GO:0000724&limit=100)
- [OLS ECO:0000312 record](https://www.ebi.ac.uk/ols4/api/ontologies/eco/terms?obo_id=ECO:0000312)
- [ECO direct GAF mapping](http://purl.obolibrary.org/obo/eco/gaf-eco-mapping.txt)
- [ECO derived GAF mapping](http://purl.obolibrary.org/obo/eco/gaf-eco-mapping-derived.txt)
- [GO ECO usage constraints](https://github.com/geneontology/go-site/blob/master/metadata/eco-usage-constraints.yaml)

## Test coverage

Tests cover null sorting, whitespace fallback and explicit-code precedence,
end-to-end seeding/schema/strict matching/idempotence, unknown-value rejection,
experimental literature/coverage/counts/export classification and compliance.
`tests/test_gene_review_datamodel_current.py` keeps the generated pydantic
datamodel in step with `gene_review.yaml`, so an enum addition here cannot leave
`EvidenceType` describing something the schema no longer says.
