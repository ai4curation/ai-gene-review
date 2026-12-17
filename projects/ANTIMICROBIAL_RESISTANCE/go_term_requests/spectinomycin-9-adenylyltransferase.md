---
title: "GO term request: spectinomycin 9-O-adenylyltransferase activity"
---

# GO new term request (draft): spectinomycin 9-O-adenylyltransferase activity

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** Added 2026-12-14 from the
Rhea/rhea2go analysis ([ANNOTATION_GAIN.md](../ANNOTATION_GAIN.md#rhea-and-rhea2go)): UniProt already curates
the Rhea reaction on CARD entries, but no GO term carries it, so rhea2go cannot reach them. Not yet reviewed by
the CARD team.

- **Label:** spectinomycin 9-O-adenylyltransferase activity
- **Definition:** Catalysis of the reaction: spectinomycin + ATP = 9-O-adenylylspectinomycin + diphosphate.
- **Definition references:** RHEA:63228, PMID:1659306
- **Parent(s) (is_a):** GO:0034068 aminoglycoside nucleotidyltransferase activity
- **Synonyms:** AAD(9) activity (NARROW); ANT(9) activity (NARROW); spectinomycin adenyltransferase activity (EXACT)
- **Cross-references:** RHEA:63228. No EC number: EC 2.7.7.47 (streptomycin 3''-adenylyltransferase, `GO:0009012`) is the streptomycin reaction only.
- **Rhea and rhea2go:** RHEA:63228 is on **16** CARD-cross-referenced UniProt entries (3 reviewed), the most frequent Rhea reaction on CARD entries without a GO term. rhea2go has no term for it.
- **ARO terms that would map to it:** ARO:3000218 aminoglycoside nucleotidyltransferase (ANT) (mapped to `GO:0034068`); the ANT(3'') and ANT(9) subfamilies
- **Example gene products:** UniProtKB:P0AG05 (AadA, Escherichia coli); UniProtKB:Q07448 (Spc / ANT(9)-Ia, Enterococcus faecalis); UniProtKB:P0A0D2 (Ant(9), Staphylococcus aureus)

## References

- PMID:1659306 — Cloning and nucleotide base sequence analysis of a spectinomycin adenyltransferase AAD(9) determinant from Enterococcus faecalis.

## Notes

AadA (ANT(3'')(9)) adenylylates both streptomycin (3''-OH; `GO:0009012`) and spectinomycin (9-OH); ANT(9) enzymes such as Spc act on spectinomycin only. The new term would sit beside `GO:0009012` under `GO:0034068`, so a bifunctional AadA gets both.

PMIDs were checked against PubMed esummary titles, and Rhea ids, EC numbers and example entries against UniProt
release 2026_04 and Rhea on 2026-12-14. The absence of a GO term was checked by Rhea and EC xref and by name in
`go-edit.obo` (GO development version) on the same day. The parent terms are live in that file.
