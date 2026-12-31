# fdx (P0A9R4, E. coli K-12) notes

Provider deep research could not run: `just deep-research-falcon` failed with Edison API 403 (auth), 2026-10-23. These notes are from the cached publications and the UniProt record.

## Function
- Adrenodoxin-type [2Fe-2S] ferredoxin "Escherichia coli ferredoxin, an iron-sulfur protein of the adrenodoxin type." (PMID:4375562)
- Donates an electron to IscS [source: PMID:23682711 "These results (1) show that reduced Fdx supplies one electron to the IscS complex as S(0) is produced by the enzymatic conversion of Cys to Ala and (2) explain the role of Fdx as a member of the isc operon."]; [source: PMID:23682711 "These results indicate that donation of an electron from reduced Fdx is essential to cluster assembly on IscU."]
- Competes with IscU and CyaY for binding to IscS [source: PMID:23682711 "We found that Fdx, IscU, and CyaY (the bacterial frataxin) compete for overlapping binding sites on IscS."]
- Genetics [source: PMID:11432781 "Strains with mutations in the iscU, hscB, hscA, and fdx genes also exhibited conspicuous phenotypical consequences almost identical to one another."]
- Fdx is the acceptor of an IscA-derived cluster [source: PMID:11319236 "The metal form but not the apoform of IscA binds ferredoxin, another member of the isc operon, selectively, allowing transfer of iron and sulfide from IscA to ferredoxin and formation of the [2Fe-2S] holoferredoxin."]

## Curation decisions
- Core MF is GO:0009055, in GO:0016226. This matches the module.
- GO:0140647 (P450 electron transport chain) is removed because E. coli K-12 has no P450. GO:0022900 is marked as over-annotated. GO:0051536 is changed to GO:0051537.


## 2026-11-07 ISC whole-gene re-review

PMID25688831 directly reconstitutes E. coli NADPH→FNR(P28861)→Fdx→IscS/IscU electron delivery. FNR was codon-optimized and expressed from a His6/TEV construct. GO0022900 does not require respiration or energy conservation, so the old rejection is corrected. This does not establish unique native donor use or every-condition necessity. PMID33712431 was acquired to check cold/iron-loading behavior; no new temperature-response or iron-binding annotation was manufactured from the additional biochemical context.

All original ordered annotation payloads and historical NEW actions were preserved. Existing raw/provider/publication files were not refreshed. A genuine new default Falcon attempt returned HTTP 403; no provider report was fabricated. Manual source review is recorded here and in `analysis/module_audits/bacterial_isc_iron_sulfur_cluster_assembly/ecoli-consultation/`. The normal PAINT lineage-loss check found no IRD or IKR; donor-list length and target self-inclusion were not used as evidence against the ancestral assertion. Focused validation, render, and append-only helper-history results are recorded in the final handoff.


## 2026-12-14 PANTHER 19.0 IBA phylogenetic audit

- Generated `fdx-phylo.yaml` against PANTHER 19.0 (`PTHR23426`, 354 leaves in 111 species and 18 subfamilies; `P0A9R4` leaf `PTN000603659` in `PTHR23426:SF65` lies 5 steps below Eubacteria root `PTN002511924` across `HORIZONTAL_TRANSFER` node `PTN007756782` before `[Eukaryota, Proteobacteria]`, reflecting the alphaproteobacterial/mitochondrial endosymbiotic origin of eukaryotic `FDX2` and `FDX1`, and 3 steps below Proteobacteria speciation node `PTN002361620`).
- Audited all 3 GOA `IBA` rows (`GO:0005829`, `GO:0009055`, `GO:0022900`), recording `propagation_review` (`NO_FAILURE_CORE`, aligned with `PTHR23426-review.yaml` `SOUND` node assessments): `UniProtKB:P0A9R4` is an expected self-seed (`SUPPORTS_TRANSFER`) on `GO:0005829` ([PMID:18304323]) and `GO:0009055` ([PMID:23682711]), while `GO:0022900` (3 eukaryotic seeds under `PTN000603547`, nearest *Arabidopsis* `MFDX1` `AT4G05450` at 44.4% identity over 90 columns) is directly supported in *E. coli* by reconstituted NADPH–Fpr(`P28861`)–Fdx–IscS/IscU electron transfer ([PMID:25688831]).
