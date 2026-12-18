---
title: "GO term request: tetracycline destructase activity"
---

# GO new term request (draft): tetracycline destructase activity

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** Added 2026-12-14 from the
Rhea/rhea2go analysis ([ANNOTATION_GAIN.md](../ANNOTATION_GAIN.md#rhea-and-rhea2go)): UniProt already curates
the Rhea reaction on CARD entries, but no GO term carries it, so rhea2go cannot reach them. Not yet reviewed by
the CARD team.

- **Label:** tetracycline destructase activity
- **Definition:** Catalysis of the reaction: a tetracycline + NADPH + O2 + H+ = a (1S,10aS)-3-carbamoyl-1-(dimethylamino)-3,3a,4,6-tetrahydroxy-2,5-dioxo-1H,10aH,11H,11aH-cyclopenta[b]anthracene + CO + NADP+ + H2O, an FAD-dependent oxidation that contracts the A ring of a tetracycline and releases carbon monoxide.
- **Definition references:** RHEA:61564, PMID:28481346
- **Parent(s) (is_a):** GO:0016709 oxidoreductase activity, acting on paired donors, with incorporation or reduction of molecular oxygen, NAD(P)H as one donor, and incorporation of one atom of oxygen
- **Synonyms:** type 2 tetracycline destructase activity (EXACT)
- **Cross-references:** RHEA:61564 (a tetracycline); RHEA:61456 (7-chlorotetracycline); no EC number
- **Rhea and rhea2go:** RHEA:61564 and RHEA:61456 are on 3 CARD entries each (all reviewed: Tet(50), Tet(55), Tet(56)). rhea2go has no term for either.
- **ARO terms that would map to it:** ARO:3000036 tetracycline inactivation enzyme (recorded as a gap; see the tetracycline 11a-monooxygenase draft)
- **Example gene products:** UniProtKB:A0A059WYP6 (Tet(50), uncultured soil bacterium); UniProtKB:A0A0H4TXY1 (Tet(55)); UniProtKB:D3HKY4 (Tet(56), Legionella longbeachae)

## References

- PMID:28481346 — Plasticity, dynamics, and inhibition of emerging tetracycline resistance enzymes.

## Notes

Kept separate from the Tet(X) 11a-monooxygenase request because Rhea curates a different product (ring contraction with CO release, not 11a-hydroxylation). The 11a-monooxygenase draft therefore no longer lists "tetracycline destructase activity" as a synonym. If GO prefers one parent term for both, a grouping term "tetracycline monooxygenase activity" could hold the two as children.

PMIDs were checked against PubMed esummary titles, and Rhea ids, EC numbers and example entries against UniProt
release 2026_04 and Rhea on 2026-12-14. The absence of a GO term was checked by Rhea and EC xref and by name in
`go-edit.obo` (GO development version) on the same day. The parent terms are live in that file.
