---
title: "GO term request: phosphatidylethanolamine:lipid A phosphoethanolamine transferase activity"
---

# GO new term request (draft): phosphatidylethanolamine:lipid A phosphoethanolamine transferase activity

Draft for the geneontology/go-ontology new-term-request template. **Not filed.** Added 2026-12-14 from the
Rhea/rhea2go analysis ([ANNOTATION_GAIN.md](../ANNOTATION_GAIN.md#rhea-and-rhea2go)) and the EptA review
(`genes/ECOLI/eptA`). Not yet reviewed by the CARD team.

- **Label:** phosphatidylethanolamine:lipid A phosphoethanolamine transferase activity
- **Definition:** Catalysis of the transfer of phosphoethanolamine from a phosphatidylethanolamine to the 1-phosphate or the 4'-phosphate of lipid A, releasing a 1,2-diacyl-sn-glycerol.
- **Definition references:** EC:2.7.8.43, RHEA:46896, RHEA:46900, PMID:17362200
- **Parent(s) (is_a):** GO:0016780 phosphotransferase activity, for other substituted phosphate groups (a sibling of `GO:0043838`)
- **Synonyms:** lipid A phosphoethanolamine transferase activity (EXACT); EptA activity (NARROW); MCR activity (NARROW); PmrC activity (NARROW)
- **Cross-references:** EC:2.7.8.43; RHEA:46896 (1-phosphate); RHEA:46900 (4'-phosphate); RHEA:46904 (second addition, 1,4'-bis product)
- **Rhea and rhea2go (2026-12-14):** RHEA:46900 is on 2 CARD entries (both reviewed: MCR-1, MCR-2). rhea2go has no term for any of the three reactions, and ec2go has only the broad EC 2.7.8.- (`GO:0016780`). EptA P30845 has EC 2.7.-.- and no Rhea reaction (a UniProt-side gap as well).
- **ARO terms that would map to it:** ARO:3004112 phosphoethanolamine transferase conferring colistin resistance (currently mapped to `GO:0043838`; see Notes)
- **Example gene products:** UniProtKB:P30845 (EptA, Escherichia coli K-12); UniProtKB:A0A0R6L508 (MCR-1, Escherichia coli); UniProtKB:A0A1C3NEV1 (MCR-2, Escherichia coli)

## References

- PMID:17362200 — Lipid A modification systems in gram-negative bacteria.
- PMID:20384697 — Activation of PmrA inhibits LpxT-dependent phosphorylation of lipid A promoting resistance to antimicrobial peptides.
- PMID:27655155 — Structure of the catalytic domain of the colistin resistance enzyme MCR-1.
- PMID:15795227 — A phosphoethanolamine transferase specific for the outer 3-deoxy-D-manno-octulosonic acid residue of Escherichia coli lipopolysaccharide. Identification of the eptB gene and Ca2+ hypersensitivity of an eptB deletion mutant. (the source of `GO:0043838`; cited to show that term is the Kdo enzyme)

## Notes

`GO:0043838` phosphatidylethanolamine:Kdo2-lipid A phosphoethanolamine transferase activity is defined from
EptB (PMID:15795227; synonym "EptB"), which modifies the outer Kdo residue of the LPS core, not a lipid A
phosphate. Its reaction is the one Rhea curates as RHEA:24698 (Kdo2-lipid A → 7-O-phosphoethanolamine on the
outer Kdo) and RHEA:46908 (the Kdo2-lipid IVA analogue), both **EC 2.7.8.42**; EptA and MCR are **EC 2.7.8.43**.
GO:0043838 has no EC or Rhea xref today, so adding RHEA:24698/RHEA:46908 and EC 2.7.8.42 to it would be a
separate, straightforward xref request. EptA and the MCR enzymes modify the lipid A 1- and 4'-phosphates, so they need this sibling term,
and `GO:0043838` should **not** receive RHEA:46900 or EC 2.7.8.43. An earlier version of
[GO_TERM_REQUESTS.md](../GO_TERM_REQUESTS.md) proposed exactly that xref; this draft replaces it.

Consequence for this project: the aro2go row `ARO:3004112` → `GO:0043838` (CARD-reviewed, confidence 0.9) and
the 79 `GO:0043838` candidates it produces in the annotation-gain report point at the EptB term. The row should
move to this term once it exists; until then it is flagged in the row's comment.

Existing reviews that assert `GO:0043838` for lipid A phosphoethanolamine transferases and need a follow-up
revisit (not changed here, to keep this PR to its own slice):

- `genes/ECOLX/mcr-1` (`NEW` row and `core_functions.molecular_function`)
- `genes/ECOLX/mcr2`, `genes/AERME/mcr-3`, `genes/SALSP/mcr-4` (each: a `NEW` row, `core_functions.molecular_function`, and `proposed_replacement_terms: [GO:0043838]` on two `MODIFY` rows, which are outgoing requests to repoint `GO:0016772`/`GO:0016776` onto the wrong term)
- `genes/PSEPK/PP_0024` (annotation fine at `GO:0016780`, but its `reason` text calls `GO:0043838` the lipid A-specific activity)

PMIDs were checked against PubMed esummary titles, and Rhea ids and EC numbers against Rhea on 2026-12-14. The
absence of a GO term was checked by Rhea and EC xref and by name in `go-edit.obo` on the same day.
