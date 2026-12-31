# Cyb5r3 notes

- UniProtKB:P20070 states: FUNCTION: Catalyzes the reduction of two molecules of cytochrome b5 using NADH as the electron donor. [UniProtKB:P20070].
- Core interpretation: NADH-dependent reduction of cytochrome b5.
- Accepted direct GO terms include: cytochrome-b5 reductase activity, acting on NAD(P)H, cytochrome-b5 reductase activity, acting on NADH.
- Non-core/context terms are mostly localization, binding/cofactor, inferred pathway context, or exposure-response annotations; generic parent terms are modified when a specific catalytic term is available.

## Re-review 2026-10-10

- GOA refresh added 8 ISO rows (GO_REF:0000121), all donor-splits of terms already reviewed: GO:0004128 and GO:0090524 cytochrome-b5 reductase activities from pig CYB5R3 (RGD:14151460; RGD species key 9) and human CYB5R3 (UniProtKB:P00387) -> ACCEPT; GO:0071949 FAD binding from pig, human, and human plus soluble isoform P00387-2 -> KEEP_AS_NON_CORE; GO:0005789 ER membrane (located_in) from human -> KEEP_AS_NON_CORE. Existing dog-donor rows use RGD:12254858 (RGD species key 6). Support: [source: file:rat/Cyb5r3/Cyb5r3-uniprot.txt "Catalyzes the reduction of two molecules of cytochrome b5 using NADH as the electron donor."], [source: file:rat/Cyb5r3/Cyb5r3-uniprot.txt "COFACTOR: Name=FAD;"], [source: file:rat/Cyb5r3/Cyb5r3-uniprot.txt "[Isoform 1]: Endoplasmic reticulum membrane"].
- Retired by GOA: GO:0004128 IEA (GO_REF:0000117, ARBA). Review kept with a retirement note.
- No existing actions changed. AMP/ADP binding (IDA, PMID:14609324) stay MARK_AS_OVER_ANNOTATED: the paper shows the FAD prosthetic group's own ADP moiety displaced into the NADH site in a mutant [source: PMID:14609324 "the adenosine diphosphate (ADP) moiety of the FAD prosthetic group is displaced into the corresponding ADP binding site of the physiological substrate, NADH"], not binding of free nucleotides.
- Description rewritten as standalone biology (isoforms, ER/mitochondrial outer membrane anchoring, erythroid soluble form). UniProt quotes verified (0 stale).

## ND literature-search citations (2026-11-06)

- existing_annotations[32], GO:0008150 biological_process (ND, ACCEPT): may be stale. The gene's Falcon report (section "Rat-specific evidence") cites rat studies of the native enzyme: rat erythrocyte NADH-cytochrome b5 reductase function and rat brain synaptosome/plasma-membrane electron transport involving Cb5R (via the Gutierrez-Merino 2021 review). Its only absence statement is restricted to 2023-2024 genetic/physiology studies ("Direct **rat** genetic/physiology studies of Cyb5r3 in 2023–2024 were not present in the accessible corpus"), so it does not record that no rat study identifies a process. The classic rat liver microsome literature on cytochrome b5 reductase in fatty acid desaturation should also be checked before the ND is kept. Action not changed here.

### Resolution (2026-12-13)

- existing_annotations[32], GO:0008150 ND: kept ACCEPT, `nd_case: INFERABLE` set. Checked (all abstract-only):
  rat activity/localization papers (PMID:7142181, PMID:7391131); the rat in vitro aquacobalamin reductase
  reconstitution (PMID:1552368: "By mixing the purified cytochrome b5 with cytochrome b5 reductase,
  cob(II)alamin was immediately formed from aquacobalamin and NADH." -- an activity with no shown
  physiological process); and the rat liver microsomal desaturation literature, where antibody inhibition
  implicates cytochrome b5, not the reductase (PMID:15177), and the reductase is only an interchangeable
  electron donor in reconstituted desaturase systems of unstated source (PMID:7262818, PMID:2892838).
  None ties the rat Cyb5r3 product to a specific process, so the BP ND is not stale. The Falcon report's rat
  items (erythrocyte and synaptosome electron transport via the Gutierrez-Merino 2021 review) are
  activity/location statements from a review, not process evidence.
