---
title: "GO term request: aminoglycoside 4'-nucleotidyltransferase activity"
---

# GO new term request (draft): aminoglycoside 4'-nucleotidyltransferase activity

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** Added 2026-12-14 from the
Rhea/rhea2go analysis ([ANNOTATION_GAIN.md](../ANNOTATION_GAIN.md#rhea-and-rhea2go)): UniProt already curates
the Rhea reaction on CARD entries, but no GO term carries it, so rhea2go cannot reach them. Not yet reviewed by
the CARD team.

- **Label:** aminoglycoside 4'-nucleotidyltransferase activity
- **Definition:** Catalysis of the reaction: an aminoglycoside with a 4'-hydroxyl (such as kanamycin A, amikacin, tobramycin, neomycin B) + a nucleoside triphosphate = the 4'-nucleotidylated aminoglycoside + diphosphate.
- **Definition references:** RHEA:83671, PMID:6090428
- **Parent(s) (is_a):** GO:0034068 aminoglycoside nucleotidyltransferase activity
- **Synonyms:** ANT(4') activity (EXACT); kanamycin nucleotidyltransferase activity (BROAD); aminoglycoside 4'-adenylyltransferase activity (NARROW)
- **Cross-references:** RHEA:83667, RHEA:83671, RHEA:83675, RHEA:83679, RHEA:83683, RHEA:83687 (ATP with amikacin, kanamycin A, neomycin B, paromomycin, ribostamycin, tobramycin) and RHEA:83691–RHEA:83743 (other NTPs and dNTPs); no EC number
- **Rhea and rhea2go:** 20 Rhea reactions on 1 CARD entry (reviewed: Knt). rhea2go has no term for any of them.
- **ARO terms that would map to it:** ARO:3000218 aminoglycoside nucleotidyltransferase (ANT) (mapped to `GO:0034068`); the ANT(4') subfamily
- **Example gene products:** UniProtKB:P05058 (Knt, Bacillus sp.)

## References

- PMID:6090428 — Enzymatic and nucleotide sequence studies of a kanamycin-inactivating enzyme encoded by a plasmid from thermophilic bacilli in comparison with that encoded by plasmid pUB110.

## Notes

Rhea curates one reaction per substrate and nucleotide; a single GO term with all of them as narrowMatch xrefs is the usual pattern.

PMIDs were checked against PubMed esummary titles, and Rhea ids, EC numbers and example entries against UniProt
release 2026_04 and Rhea on 2026-12-14. The absence of a GO term was checked by Rhea and EC xref and by name in
`go-edit.obo` (GO development version) on the same day. The parent terms are live in that file.
