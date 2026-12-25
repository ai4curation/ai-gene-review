---
title: "GO term request: 16S rRNA (adenine(1408)-N(1))-methyltransferase activity"
---

# GO new term request (draft): 16S rRNA (adenine(1408)-N(1))-methyltransferase activity

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** Added 2026-12-14 from the
Rhea/rhea2go analysis ([ANNOTATION_GAIN.md](../ANNOTATION_GAIN.md#rhea-and-rhea2go)): UniProt already curates
the Rhea reaction on CARD entries, but no GO term carries it, so rhea2go cannot reach them. Not yet reviewed by
the CARD team.

- **Label:** 16S rRNA (adenine(1408)-N(1))-methyltransferase activity
- **Definition:** Catalysis of the reaction: adenosine(1408) in 16S rRNA + S-adenosyl-L-methionine = N(1)-methyladenosine(1408) in 16S rRNA + S-adenosyl-L-homocysteine + H+.
- **Definition references:** RHEA:42776, EC:2.1.1.180, PMID:17875999
- **Parent(s) (is_a):** GO:0106142 rRNA (adenine-N1-)-methyltransferase activity
- **Synonyms:** 16S rRNA m1A1408 methyltransferase activity (EXACT)
- **Cross-references:** EC:2.1.1.180; RHEA:42776
- **Rhea and rhea2go:** RHEA:42776 is on 2 CARD entries (both reviewed: KamB, NpmA). Neither rhea2go nor ec2go has a term for it.
- **ARO terms that would map to it:** ARO:3004272 16S rRNA methyltransferase (A1408) (mapped to the general `GO:0016433` for now)
- **Example gene products:** UniProtKB:A8C927 (NpmA, Escherichia coli); UniProtKB:P25920 (KamB, Streptoalloteichus tenebrarius)

## References

- PMID:17875999 — Novel plasmid-mediated 16S rRNA m1A1408 methyltransferase, NpmA, found in a clinically isolated Escherichia coli strain resistant to structurally diverse aminoglycosides.
- PMID:19589804 — Determination of the target nucleosides for members of two families of 16S rRNA methyltransferases that confer resistance to partially overlapping groups of aminoglycoside antibiotics.

## Notes

Previously noted on this page as "a natural ninth request". Once the term exists the ARO:3004272 row can move from `GO:0016433` to it.

PMIDs were checked against PubMed esummary titles, and Rhea ids, EC numbers and example entries against UniProt
release 2026_04 and Rhea on 2026-12-14. The absence of a GO term was checked by Rhea and EC xref and by name in
`go-edit.obo` (GO development version) on the same day. The parent terms are live in that file.
