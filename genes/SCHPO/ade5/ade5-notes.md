# ade5 (SPCC569.08c, UniProt Q9UUK7) notes

Fetch: correct accession fetched (PUR3_SCHPO, Q9UUK7, 207 aa). Naming traps: S. pombe ade5 = GAR transformylase = ortholog of S. cerevisiae ADE8 (genes/yeast/ADE8); UniProt lists "ade8" as a synonym [source: file:SCHPO/ade5/ade5-uniprot.txt "Name=ade5; Synonyms=ade8; ORFNames=SPCC24E4.01, SPCC569.08c;"] while PomBase ade8 (SPBC14F5.09c) is a different gene. S. cerevisiae ADE5,7 corresponds to S. pombe ade1.

## Evidence
- [source: file:SCHPO/ade5/ade5-uniprot.txt "SIMILARITY: Belongs to the GART family. {ECO:0000305}."]; catalytic reaction RHEA:15053; active site 122.
- No S. pombe experimental annotations in GOA; no cached S. pombe literature.

## Decisions
- Core MF GO:0004644, BP GO:0006189, cytoplasm (IBA; the PomBase GO-CAM uses cytosol).
- Adenine biosynthetic process ISO MODIFIED to GO:0006189 (same as genes/yeast/ADE8).
- PomBase also uses ade5 in GO-CAM 6870555700003085 (pteridine/folate metabolism, cytosolic) as a 10-formyl-THF consumer.


## 2026-12-13 Single-organism IBA distance review (Batch K)

- Generated `ade5-phylo.yaml` (`PANTHER 19.0`, `PTHR43369:SF2`) and added `propagation_review` and tree summaries across all three GOA `IBA` rows (`GO:0004644`, `GO:0005737`, `GO:0006189`).
- Marked the single-seed `R1` Tier 7 LUCA `GO:0005737` (`cytoplasm`) `IBA` at `PTN000055290` from *E. coli* `PurN` (`UniProtKB:P08179`; 39% identity, 0 duplications) as `TOO_GENERAL` (`TERM_SCOPING_PROBLEM` / `GRANULARITY_MISMATCH`) alongside a `NEW` `ISS` `GO:0005829` (`cytosol`) row from 1:1 Ascomycota ortholog *S. cerevisiae* `ADE8` (`SGD:S000002816`, 47% identity), matching `ADE8` and `BNA2` under the propagated-row cytoplasm policy (`EUK_MODIFY_PROPAGATED`), updating `core_functions[0].locations` to `GO:0005829`, and noting explicitly that PomBase GO-CAM `663d668500001911` `occurs_in: GO:0005829` is a curator granularity judgment on the same `PTN000055290|UniProtKB:P08179` `ECO:0000318` inference rather than independent localization data.
- Replaced the `DR:InterPro`-only UniProt quote on `GO:0004644` `IEA` with `CC:SIMILARITY` (`uniprot_quote_dr_family_only`).
