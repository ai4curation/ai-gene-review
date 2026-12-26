# plsM curation notes

## 2026-12-24 — phosphatidic-acid route audit

The experimentally studied M. smegmatis mc2 155 locus MSMEG_4248 was resolved to
UniProtKB:A0R037 using the primary paper Methods and the UniProt accession record.
The folder uses the paper's gene symbol. Original GOA payloads were seeded with
`just fetch-gene MYCS2 plsM --uniprot-id A0R037` and preserved unchanged.
[PMID:37872138]

The study establishes complementary sn-2 (PlsM) and sn-1 (PlsB2) acylation of
both unacylated G3P and the appropriate monoacyl-G3P. Product-position analysis
and acyl migration controls are essential: activity on a mixed LPA substrate
must not be assigned to the wrong hydroxyl position. The relative contribution
of the two possible reaction orders in intact cells remains unknown.
[PMID:37872138, Results on purified PlsM and PlsB2, Figures 3–5]

QuickGO definitions independently confirm the four distinct reaction terms:
GO:0003841 and GO:0090447 for PlsM; GO:0004366 and GO:0047144 for PlsB2.
General acyltransferase rows refine to both demonstrated activities. This
preserves the additional chemistry without duplicate NEW annotations. PA
synthesis is directly catalysed, rather than inferred solely from essentiality.
The current GO-CAM index has no A0R037 match.

The native membrane-fraction activity lost in the plsM mutant, together with the lipid-biosynthetic role, supports membrane association. This is not fraction-resolved imaging, membrane-spanning topology or a leaflet assignment.
[PMID:37872138, native membrane assays and structural-model sections]

The full Results and Methods of PMID:37872138 were read. The purified proteins
are the M. smegmatis pair; the M. tuberculosis structural models and ortholog
complementation are kept separate. PANTHER cross-references were checked for
membership but do not establish every positional activity for an entire family.

Manual literature research is recorded here. The campaign's Falcon request
failed authentication (HTTP 403); no successful provider report is claimed or
fabricated. A read-only annotation-reviewer consultation independently checked
the compartment evidence. Validation is recorded in the matching history entry.
