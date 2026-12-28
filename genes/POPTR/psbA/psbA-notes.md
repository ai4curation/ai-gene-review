# psbA notes

- Reviewed existing GOA annotations against `psbA-uniprot.txt` and GOA provenance.
- Core interpretation: Photosystem II D1 reaction center protein, a chloroplast thylakoid membrane subunit that binds PSII cofactors and supports light-driven water-plastoquinone oxidoreductase electron transfer.
- Main evidence source: [file:POPTR/psbA/psbA-uniprot.txt].

## Second look, 2026-12-22

- **Qualifiers restored.** The earlier review recorded GO:0010242 and GO:0016682 as `contributes_to`, but GOA says `enables`. The rows now carry GOA's value, and the correction is explicit.
- **Nine quotes were paraphrases.** All are replaced with verbatim text, and their entries were removed from `conf/local_quote_baseline.yaml`.
- **The oxygen-evolving reaction belongs to the complex.** GO:0010242 is now defined as the full reaction, 2 plastoquinone + 4 photons + 2 H2O = 2 plastoquinol + O2 (EC 1.10.3.9), and sits under GO:0016682. GOA asserts it with `enables`. The rows are `MODIFY`, paired with a `NEW` `contributes_to` row, the same pattern as human SDHB.
- **GOA and UniProt were refreshed.** The 10 GOA rows are the same terms as before; only dates changed. UniProt dropped its GO cross-references for GO:0016682 and GO:0009635 (response to herbicide); QuickGO still serves GO:0016682 and has no GO:0009635 row. Herbicides inhibit D1 at the QB site, so response to herbicide is not proposed.
- **Comparator check for the NEW binding rows.** QuickGO has no GO:0048038 (quinone binding) or GO:0030145 (manganese ion binding) row on P83755, P56761, P0A444, P09192 or D0VWR8. The same query returns GO:0030145 for E. coli sodA, so it can find a positive. The only binding terms the HAMAP rules for D1 and D2 emit are iron and chlorophyll binding. The rows are proposed because the subunit itself binds the ligand in the structure [PMID:36826741, PMID:24678671].
- **No GO-CAM applies.** A search of `gocams/` for the Arabidopsis accessions and locus codes (P83755, P56761, AtCg00020, AtCg00270) and for the photosystem II terms found no model.
- **No Populus experiment on D1 was found** in Europe PMC; the hits are plastid genome comparisons. The review rests on the family rule and on structures from other species.
