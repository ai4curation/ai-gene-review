# LIMK1 curation notes

Deep research from the external providers was not available for this batch; this review was built from the cached GOA/UniProt records, the PANTHER PAINT placement for PTHR46485, Reactome event summaries, and primary PubMed caches fetched with `just fetch-pmid`.

LIMK1 and LIMK2 are LIM-domain serine/threonine protein kinases in the Rho GTPase effector network. The founding human LIMK1/LIMK2 paper cloned both family members and showed that Myc-tagged LIMK1 and LIMK2 had serine/threonine-specific kinase activity against myelin basic protein and histone in vitro, with tagged LIMK1/2 mainly in the cytoplasm [PMID:8537403]. Later work established cofilin as the physiological actin substrate for LIMK1 and showed the activating Thr-508 switch that controls cofilin phosphorylation and actin cytoskeletal aggregation [PMID:10196227]. PAK4 can phosphorylate LIMK1 and increase its ability to phosphorylate cofilin [PMID:11413130], and MAPKAPK2/MK2 activates LIMK1 at Ser-323 in a VEGF-actin-remodeling pathway [PMID:16456544].

LIMK1 rows for actin cytoskeleton organization are core: LIMK1 inactivates ADF/cofilin by Ser-3 phosphorylation, shifting actin turnover and stress-fiber/lamellipodial dynamics. More context-specific rows, including Fc-gamma/phagocytosis Reactome rows, axon/neuron-projection localization, postsynaptic localization and stress-fiber or actin-bundle processes, are plausible but peripheral to the conserved kinase activity.

LIMK1 has solid cytoplasm and nucleus evidence. An MDA-MB-231 fractionation/imaging study tested GFP-LIMK1 targeted to the nucleus or cytoplasm and concluded that both pools can activate downstream FAK/paxillin/Src/AKT/ERK signaling and tumor-cell invasion [PMID:21682918]. Nucleus and cytoplasm should therefore be kept, but cytosol-specific Reactome rows should be checked carefully against whether the event itself places LIMK1 in cytosol rather than using "cytoplasm" loosely.

Bare protein-binding rows to interactors such as PRKCA, TPPP, parkin, CUL1, HSPA8/HSP90, and high-throughput partners are not informative molecular functions and should be removed under the protein-binding policy. The exception is the BHF-UCL parkin paper, where the existing rows to ubiquitin-ligase binding and ubiquitin ligase inhibitor activity capture a more specific functional interaction and are kept as non-core [PMID:17512523].

## 2026-12-01 AI review follow-up

- Addressed the first AI review round by tightening action/reason consistency, rechecking exact primary-paper or curated UniProt support for rows touched in the review, and avoiding directional ciliogenesis claims where the cached PMID:25849865 abstract does not state the specific direction or localization step.
