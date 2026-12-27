---
title: "GO term request: streptomycin 6-adenylyltransferase activity"
---

# GO new term request (draft): streptomycin 6-adenylyltransferase activity

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** Added 2026-12-14 from the
Rhea/rhea2go analysis ([ANNOTATION_GAIN.md](../ANNOTATION_GAIN.md#rhea-and-rhea2go)): UniProt already curates
the Rhea reaction on CARD entries, but no GO term carries it, so rhea2go cannot reach them. Not yet reviewed by
the CARD team.

- **Label:** streptomycin 6-adenylyltransferase activity
- **Definition:** Catalysis of the reaction: streptomycin + ATP = 6-O-adenylylstreptomycin + diphosphate.
- **Definition references:** RHEA:63236, PMID:17609790
- **Parent(s) (is_a):** GO:0034068 aminoglycoside nucleotidyltransferase activity
- **Synonyms:** ANT(6) activity (EXACT); AadK activity (NARROW)
- **Cross-references:** RHEA:63236 (ATP); RHEA:69540 (GTP); RHEA:69544 (streptidine); no EC number
- **Rhea and rhea2go:** RHEA:63236, RHEA:69540 and RHEA:69544 are on 1 CARD entry (reviewed: AadK). rhea2go has no term for them.
- **ARO terms that would map to it:** ARO:3000218 aminoglycoside nucleotidyltransferase (ANT) (mapped to `GO:0034068`); the ANT(6) subfamily
- **Example gene products:** UniProtKB:P17585 (AadK, Bacillus subtilis)

## References

- PMID:17609790 — Rescue of the streptomycin antibiotic activity by using streptidine as a "decoy acceptor" for the aminoglycoside-inactivating enzyme adenyl transferase.
- PMID:15984036 — Molecular recognition of aminoglycoside antibiotics by bacterial defence proteins: NMR study of the structural and conformational features of streptomycin inactivation by Bacillus subtilis aminoglycoside-6-adenyl transferase.

## Notes

Distinct from `GO:0009012` (3''-adenylylation by AadA): ANT(6) modifies the streptidine 6-hydroxyl.

PMIDs were checked against PubMed esummary titles, and Rhea ids, EC numbers and example entries against UniProt
release 2026_04 and Rhea on 2026-12-14. The absence of a GO term was checked by Rhea and EC xref and by name in
`go-edit.obo` (GO development version) on the same day. The parent terms are live in that file.
