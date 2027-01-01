# psbD notes

- Reviewed GOA against `psbD-uniprot.txt` and `psbD-goa.tsv`.
- Core interpretation: Photosystem II D2 reaction-center protein needed for stable PSII assembly and light-driven water-plastoquinone electron transfer.
- Main evidence source: [file:POPTR/psbD/psbD-uniprot.txt].

## Second look, 2026-12-22

- **D2 gets its own role.** The earlier text described D2 in the same terms as D1. D2 holds QA and supplies no ligand to the manganese cluster [source: PMID:40657803 "QA is a one-electron carrier that is bound to the D2 protein."]. In this protein, numbered one higher than the cyanobacterial structure, QA is bound by His-215 and Phe-262.
- **Qualifier restored.** GO:0010242 was recorded as `contributes_to`, but GOA says `enables`. The row now carries GOA's value, and the correction is explicit.
- **Cytoplasm and membrane rows are `TOO_GENERAL`, not `MODIFY`.** Both come from signature rules that do not resolve a location, and GO places the plastid under cytoplasm. ARBA00026971 assigns cytoplasm to any eukaryotic protein matching IPR005868 and PTHR33149:SF12.
- **One repeated quote was a paraphrase.** It is replaced, and its entry was removed from `conf/local_quote_baseline.yaml`.
- **The oxygen-evolving reaction belongs to the complex.** GO:0010242 is now defined as the full reaction, 2 plastoquinone + 4 photons + 2 H2O = 2 plastoquinol + O2 (EC 1.10.3.9), and sits under GO:0016682. GOA asserts it with `enables`. The rows are `MODIFY`, paired with a `NEW` `contributes_to` row, the same pattern as human SDHB.
- **GOA and UniProt were refreshed.** The 12 GOA rows are the same terms as before; only dates changed.
- **Comparator check for the NEW binding rows.** QuickGO has no GO:0048038 (quinone binding) or GO:0030145 (manganese ion binding) row on P83755, P56761, P0A444, P09192 or D0VWR8. The same query returns GO:0030145 for E. coli sodA, so it can find a positive. The only binding terms the HAMAP rules for D1 and D2 emit are iron and chlorophyll binding. The rows are proposed because the subunit itself binds the ligand in the structure [PMID:36826741, PMID:24678671].
- **No GO-CAM applies.** A search of `gocams/` for the Arabidopsis accessions and locus codes (P83755, P56761, AtCg00020, AtCg00270) and for the photosystem II terms found no model.
- **The NEW rows are IC, not ISS.** Synechocystis D2 (P09192) has GO:0010242 only as an electronic row and has no GO:0048038 row, so there is no experimental annotation to transfer.
