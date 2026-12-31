---
title: "GO term request: rifampicin phosphotransferase activity"
---

# GO new term request (draft): rifampicin phosphotransferase activity

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** Added 2026-12-14 from the
Rhea/rhea2go analysis ([ANNOTATION_GAIN.md](../ANNOTATION_GAIN.md#rhea-and-rhea2go)): UniProt already curates
the Rhea reaction on CARD entries, but no GO term carries it, so rhea2go cannot reach them. Not yet reviewed by
the CARD team.

- **Label:** rifampicin phosphotransferase activity
- **Definition:** Catalysis of the reaction: rifampicin + ATP + H2O = 21-phosphorifampicin + AMP + phosphate + 2 H+.
- **Definition references:** RHEA:56304, EC:2.7.9.6, PMID:24778229
- **Parent(s) (is_a):** GO:0016781 phosphotransferase activity, paired acceptors
- **Synonyms:** rifampin phosphotransferase activity (EXACT); RPH activity (EXACT)
- **Cross-references:** EC:2.7.9.6; RHEA:56304
- **Rhea and rhea2go:** RHEA:56304 is on 1 CARD entry (reviewed: Rph). Neither rhea2go nor ec2go has a term for it.
- **ARO terms that would map to it:** the rifampin phosphotransferase family, recorded as a GO gap in `aro2go.sssom.yaml`
- **Example gene products:** UniProtKB:A0A059WGE7 (Rph, Streptomyces sp.)

## References

- PMID:24778229 — A rifamycin inactivating phosphotransferase family shared by environmental and pathogenic bacteria.

## Notes

Closes one of the gap rows that had no draft. A pyruvate phosphate dikinase-like enzyme: the beta-phosphate of ATP goes to the antibiotic and the gamma-phosphate to water, hence the paired-acceptors parent (EC 2.7.9).

PMIDs were checked against PubMed esummary titles, and Rhea ids, EC numbers and example entries against UniProt
release 2026_04 and Rhea on 2026-12-14. The absence of a GO term was checked by Rhea and EC xref and by name in
`go-edit.obo` (GO development version) on the same day. The parent terms are live in that file.
