---
title: "GO term request: hygromycin-B 4-O-kinase activity"
---

# GO new term request (draft): hygromycin-B 4-O-kinase activity

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** Added 2026-12-14 from the
Rhea/rhea2go analysis ([ANNOTATION_GAIN.md](../ANNOTATION_GAIN.md#rhea-and-rhea2go)): UniProt already curates
the Rhea reaction on CARD entries, but no GO term carries it, so rhea2go cannot reach them. Not yet reviewed by
the CARD team.

- **Label:** hygromycin-B 4-O-kinase activity
- **Definition:** Catalysis of the reaction: hygromycin B + ATP = 4-O-phosphohygromycin B + ADP + H+.
- **Definition references:** RHEA:26064, EC:2.7.1.163, PMID:6318654
- **Parent(s) (is_a):** GO:0034071 aminoglycoside phosphotransferase activity
- **Synonyms:** hygromycin B phosphotransferase activity (BROAD); APH(4) activity (EXACT)
- **Cross-references:** EC:2.7.1.163; RHEA:26064
- **Rhea and rhea2go:** RHEA:26064 is on 1 CARD entry (reviewed: Hph). Neither rhea2go nor ec2go has a term for it.
- **ARO terms that would map to it:** ARO:3000114 aminoglycoside phosphotransferase (APH) (mapped to `GO:0034071`)
- **Example gene products:** UniProtKB:P00557 (Hph, Escherichia coli)

## References

- PMID:6318654 — Genetic and enzymatic basis of hygromycin B resistance in Escherichia coli.

## Notes

GO has `GO:0008904` hygromycin-B 7''-O-phosphotransferase activity (EC 2.7.1.119, the Streptomyces producer enzyme), which phosphorylates a different hydroxyl. The E. coli `hph` enzyme used as a selection marker is the 4-O-kinase.

PMIDs were checked against PubMed esummary titles, and Rhea ids, EC numbers and example entries against UniProt
release 2026_04 and Rhea on 2026-12-14. The absence of a GO term was checked by Rhea and EC xref and by name in
`go-edit.obo` (GO development version) on the same day. The parent terms are live in that file.
