---
title: "GO term request: 16S rRNA (guanine(1405)-N(7))-methyltransferase activity"
---

# GO new term request (draft): 16S rRNA (guanine(1405)-N(7))-methyltransferase activity

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** Added 2026-12-14 from the
Rhea/rhea2go analysis ([ANNOTATION_GAIN.md](../ANNOTATION_GAIN.md#rhea-and-rhea2go)): UniProt already curates
the Rhea reaction on CARD entries, but no GO term carries it, so rhea2go cannot reach them. Not yet reviewed by
the CARD team.

- **Label:** 16S rRNA (guanine(1405)-N(7))-methyltransferase activity
- **Definition:** Catalysis of the reaction: guanosine(1405) in 16S rRNA + S-adenosyl-L-methionine = N(7)-methylguanosine(1405) in 16S rRNA + S-adenosyl-L-homocysteine.
- **Definition references:** RHEA:42772, EC:2.1.1.179, PMID:20722735
- **Parent(s) (is_a):** GO:0070043 rRNA (guanine-N7-)-methyltransferase activity
- **Synonyms:** 16S rRNA m7G1405 methyltransferase activity (EXACT); ArmA/Rmt methyltransferase activity (NARROW)
- **Cross-references:** EC:2.1.1.179; RHEA:42772
- **Rhea and rhea2go:** RHEA:42772 is on **11** CARD entries (3 reviewed: RmtB, RmtC, Sgm). Neither rhea2go nor ec2go has a term for it.
- **ARO terms that would map to it:** ARO:3004271 16S rRNA methyltransferase (G1405) (mapped to the general `GO:0070043`)
- **Example gene products:** UniProtKB:Q76G15 (RmtB, Serratia marcescens); UniProtKB:Q33DX5 (RmtC, Proteus mirabilis); UniProtKB:Q7M0R2 (Sgm, Micromonospora zionensis)

## References

- PMID:20722735 — RmtC introduces G1405 methylation in 16S rRNA and confers high-level aminoglycoside resistance on Gram-positive microorganisms.
- PMID:19589804 — Determination of the target nucleosides for members of two families of 16S rRNA methyltransferases that confer resistance to partially overlapping groups of aminoglycoside antibiotics.

## Notes

Acquired ArmA/Rmt enzymes and the producer-self-protection enzymes (Sgm, GrmA, Kgm) methylate N7 of G1405 in the A site, giving pan-resistance to 4,6-disubstituted 2-deoxystreptamine aminoglycosides. GO has site-specific 16S rRNA methyltransferase terms for other positions (e.g. `GO:0036308` G1516) but none for G1405.

PMIDs were checked against PubMed esummary titles, and Rhea ids, EC numbers and example entries against UniProt
release 2026_04 and Rhea on 2026-12-14. The absence of a GO term was checked by Rhea and EC xref and by name in
`go-edit.obo` (GO development version) on the same day. The parent terms are live in that file.
