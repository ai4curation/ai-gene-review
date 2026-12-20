---
title: "GO term request: streptogramin A O-acetyltransferase activity"
---

# GO new term request (draft): streptogramin A O-acetyltransferase activity

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** This gap was not on the CARD team's list; it is recorded in the mapping file and included for completeness.

- **Label:** streptogramin A O-acetyltransferase activity
- **Definition:** Catalysis of the reaction: a streptogramin A antibiotic (e.g. virginiamycin M1, dalfopristin) + acetyl-CoA = O-acetyl-streptogramin A + CoA, acetylation of the secondary hydroxyl of the antibiotic.
- **Definition references:** PMID:11841212, PMID:12771141
- **Parent(s) (is_a):** GO:0016413 O-acetyltransferase activity
- **Synonyms:** virginiamycin acetyltransferase activity (EXACT); Vat activity (NARROW)
- **Cross-references:** EC:2.3.1.- (UniProt P26839 Vat and P50870 Vat(D) carry EC 2.3.1.-; no full EC number); no Rhea reaction found (Rhea searched for virginiamycin, 2026-11-27)
- **Rhea and rhea2go (2026-12-14):** no Rhea reaction; UniProt has only EC 2.3.1.- on Vat(D) P50870 and Vat(A) P26839 (both reviewed). A Rhea reaction is needed as well as the GO term. Vat(D) is reviewed in `genes/ENTFC/vatD`.
- **ARO terms that would map to it:** ARO:3000453 streptogramin vat acetyltransferase
- **Example gene products:** UniProtKB:P50870 (Vat(D), Enterococcus faecium); UniProtKB:P26839 (Vat(A), Staphylococcus aureus)

## References

- PMID:11841212 — Crystal structure of Vat(D): an acetyltransferase that inactivates streptogramin group A antibiotics.
- PMID:12771141 — Structural basis of Synercid (quinupristin-dalfopristin) resistance in Gram-positive bacterial pathogens.

## Notes

Not on the CARD team's list (which named Tet(X), Cfr, Lnu, Ere, Vgb, Arr and rifampin monooxygenase); included because the same gap is recorded in aro2go.sssom.yaml. Parent follows GO:0008811 chloramphenicol O-acetyltransferase activity.

All PMIDs, EC numbers and Rhea ids above were checked on 2026-11-27 (PubMed esummary titles; UniProt entries; Rhea search). GO ids were checked against the GO release used by `just validate-mappings`.
