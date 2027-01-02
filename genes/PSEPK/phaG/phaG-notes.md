# phaG curation notes

- O85207/PP_1408 is the experimentally characterized KT2440 protein connecting
  de novo fatty-acid synthesis to mcl-PHA production [source: PMID:9727022 "phenotypic complementation of these mutants"].
- Purified PhaG transfers a 3-hydroxydecanoyl acyl group between CoA and ACP in
  vitro [source: PMID:9727022 "It catalyzes the transfer of the acyl moiety from in vitro synthesized 3-hydroxydecanoyl-CoA to acyl carrier protein"]. This
  supports GO:0016747 as an in-vitro acyltransferase activity, but does not establish that
  direct ACP-to-CoA transacylation is the native route.
- The correct UPA00212 module+pathway+taxon report identifies the competing
  thioesterase-plus-ligase model and PP_0763/Q88PT5 as a candidate activation
  enzyme, while emphasizing unresolved ligase paralogy
  [source: file:projects/P_PUTIDA/deep-research/PSEPK__mcl_pha_monomer_supply_from_fas__upa00212-deep-research-openscientist.md "whether a single dedicated 3HA-CoA ligase or several acyl-CoA synthetases"].
- The reusable module therefore records only PhaG-dependent routing as optional
  upstream context. It does not assert substrates/products for PhaG or require
  PP_0763 until native chemistry is resolved.


## 2026-11-07 comparative source audit

Completed all existing annotations for phaG; preserved ordered source payloads and provider artifacts. Genuine existing provider reports were read as leads, with primary evidence and exact strain boundaries prioritized. Evidence, ontology snapshots, PAINT limits and supplementary provenance are under analysis/module_audits/bacterial_mcl_pha_synthesis_and_mobilization/psepk-consultation/. No new GO row added. PAINT target-leaf unavailable is not evidence of absence of evolutionary loss.

PMID35338129 supports forward transacylation through heterologous product-sink/FadD controls, while the original purified assay measures reverse CoA-to-ACP transfer. Native quantitative forward flux remains unmeasured. Both historical NEW rows retain original evidence/action.


## PR6194 follow-up — 2026-11-07

Removed the absence-of-forward-in-vitro-data quotation from positive core support; retained the limitation explicitly and kept positive reverse-transfer/product-sink findings. No annotation actions, source payloads or historical proposals changed.

Exact evidence, before/after payload audit and source hashes: analysis/module_audits/bacterial_mcl_pha_synthesis_and_mobilization/review-followup/implementation/.
