# Shadow log: go-annotation 6749

Review of annotations to `GO:0160233` valine sensor activity, before a proposed obsoletion.

**Blinding:** PARTIAL. The thread was read as of the time in `thread_snapshot_at`. It held the opening
post and one comment with a recommendation for every experimental row. Our agreement on those four
rows is therefore a check of the recommendations, not an independent finding. The issue was open.

**Not consulted:** the linked ontology ticket, the report the comment mentions, and the full text of
PMID:39567688, PMID:15347674, PMID:26080397, PMID:26746851 and PMID:30770470 (our copies are
abstracts).

## Conclusion

The term should go, and so should all four HDAC6 rows from PMID:39567688. No replacement is needed.

## The paper

PubMed marks PMID:39567688 as a retracted publication and links the notice, PMID:42527612. The notice
on the journal site cites doubts about the source data for the γH2AX counts and about similarities
between blot images. The editors no longer have confidence in the data.

We searched Europe PMC and PubMed for HDAC6 with valine sensing. The hits were reviews that cite the
paper, one commentary on it (PMID:39919716), and unrelated papers. None reports a separate test of
valine binding.

## The four human rows

| Row on Q9UBN7 | Evidence | Is the claim still supported? | Disposition |
|---|---|---|---|
| `GO:0160233` valine sensor activity | IDA | No | Remove |
| `GO:0033558` protein lysine deacetylase activity | IMP | Yes: PMID:24882211, PMID:30770470 and others | Remove this row; the term stays |
| `GO:0005634` nucleus | IDA | Yes: PMID:24882211, PMID:26080397, PMID:30770470 | Remove this row; the term stays |
| `GO:0005737` cytoplasm | IDA | Yes: PMID:12024216 and others | Remove this row; the term stays |

In the HDAC6 gene review, the action on each row judges the claim. The last three rows therefore keep
the same action as the other rows for their term, and each carries a `source_defects` entry that asks
for the row to be deleted.

## The transferred rows

QuickGO listed 72 rows to the term on 2027-01-01: the human IDA, two ISS, two ISO and 67 IEA, on 69
proteins. The thread counts 12 non-experimental rows. We do not know which set it counted.

The paper placed valine binding in the SE14 repeat and called that repeat primate-specific. It also
says that mouse HDAC6 does not respond to valine. An independent paper from 2004 had already reported
that the mouse protein has no such repeat
[source: PMID:15347674 "unlike its orthologs from Caenorhabditis elegans, Drosophila, and mouse, human HDAC6 possesses a tetradecapeptide repeat domain"].

`analysis/valine_sensor_rows.py` counts windows that match the repeat consensus in each protein.
Human HDAC6 is the control and gives seven, the number UniProt records.

| Proteins | Count | Repeat-like windows |
|---|---|---|
| Primate | 19 | 5 to 7 |
| Not primate | 50 | 0 to 3 |

Mouse and rat have none. The count depends on the matching threshold (7 of 9 fixed positions), and a
single match may be chance, so it separates the two groups but does not date the repeat. On the
paper's own account, the 50 non-primate proteins should never have received the term.

## Text that could bring the claim back

UniProt still gives the valine claim as fact, with no reference except the retracted paper:

- HDAC6 (Q9UBN7): function, subcellular location and domain comments. These are recorded as source
  defects in the gene review.
- TET2 (Q6N021): a modification comment that names HDAC6 as a valine sensor that deacetylates TET2.

The list of retracted papers that GO uses for GORULE:0000022 was downloaded on 2026-06-10, before the
retraction. We confirmed that PMID:39567688 is not in it. Three other retracted papers that we looked
up as a control are.

## Found along the way

`GO:0007026` negative regulation of microtubule depolymerization on human HDAC6 is an ISS row from
mouse, which cites PMID:12486003. That paper shows that HDAC6 promotes depolymerization
[source: PMID:12486003 "HDAC6 overexpression prompted their induced depolymerization"].
`GO:0031117` is the right term, for both the human and the mouse row.

## What remains

- Other rows in the HDAC6 review that predate this work were not re-reviewed, apart from the cytoplasm rows.
- No TET2, mouse or rat review was changed.
