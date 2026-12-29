---
title: "GO term request: streptothricin N-acetyltransferase activity"
---

# GO new term request (draft): streptothricin N-acetyltransferase activity

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** Added 2026-12-14 from the
Rhea/rhea2go analysis ([ANNOTATION_GAIN.md](../ANNOTATION_GAIN.md#rhea-and-rhea2go)): UniProt already curates
the Rhea reaction on CARD entries, but no GO term carries it, so rhea2go cannot reach them. Not yet reviewed by
the CARD team.

- **Label:** streptothricin N-acetyltransferase activity
- **Definition:** Catalysis of the reaction: streptothricin F + acetyl-CoA = N(beta)-acetylstreptothricin F + CoA + H+, acetylation of the beta-amino group of the beta-lysine residue of a streptothricin antibiotic.
- **Definition references:** RHEA:57000, PMID:3624064
- **Parent(s) (is_a):** GO:0008080 N-acetyltransferase activity
- **Synonyms:** streptothricin acetyltransferase activity (EXACT); nourseothricin acetyltransferase activity (NARROW)
- **Cross-references:** RHEA:57000; no EC number
- **Rhea and rhea2go:** RHEA:57000 is on 2 CARD entries (both reviewed: Sta, Sat-1/Sat-2). rhea2go has no term for it.
- **ARO terms that would map to it:** the streptothricin acetyltransferase (SAT) family, recorded as a GO gap in `aro2go.sssom.yaml`
- **Example gene products:** UniProtKB:P08457 (Sta, Streptomyces lavendulae); UniProtKB:P13018 (Sat-1/Sat-2, Escherichia coli)

## References

- PMID:3624064 — Purification and biochemical characterization of streptothricin acetyltransferase coded by the cloned streptothricin-resistance gene of Streptomyces lavendulae.

## Notes

Closes one of the gap rows that had no draft. The `nat`/`sat` gene is also the widely used nourseothricin selection marker.

PMIDs were checked against PubMed esummary titles, and Rhea ids, EC numbers and example entries against UniProt
release 2026_04 and Rhea on 2026-12-14. The absence of a GO term was checked by Rhea and EC xref and by name in
`go-edit.obo` (GO development version) on the same day. The parent terms are live in that file.
