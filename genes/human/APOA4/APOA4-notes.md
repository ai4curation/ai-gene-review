# APOA4 curation notes

- Reviewed APOA4 as the human PTHR18976:SF1 member that still lacked an ai-gene-review entry.
- Treated the root PANTHER cholesterol-transfer, cholesterol-efflux, phospholipid-efflux, HDL, VLDL, chylomicron, phospholipid-binding, acylglycerol-homeostasis and LCAT-activator rows as sound for APOA4 because human APOA4 is a PAINT seed on the major exchangeable-apolipoprotein functions and direct APOA4 literature supports LCAT activation and ABCA1-mediated cholesterol/phospholipid efflux.
- Marked the root LDL and extracellular-vesicle IBA rows as over-propagated. LDL should be blocked from the APOA4/APOA5 branch, while extracellular vesicle rests on a single APOE seed.
- Removed all bare GO:0005515 IPI rows under the protein-binding policy and retained the APOA4 homodimerization row as structural/non-core.
- Accepted the secreted/extracellular rows as consistent with mature APOA4 and treated Reactome cytosol/early-endosome retinoid routing as pathway over-propagation rather than a stable APOA4 localization.
- APOA4 innate-immunity support is the DSS colitis assay in PMID:15254593 ("apoA-IV dramatically reduced the upregulation of P-selectin on colonic endothelium during DSS-colitis"), so I kept it peripheral rather than core.
- I found no direct human APOA4 support for the Compara PNS axon regeneration, triglyceride-response, stilbenoid-response or synapse rows. Those transfers come through mouse or rat orthology rather than APOA4's directly supported extracellular lipid-transport and LCAT/efflux functions, so each is marked over-annotated instead of supported by the unrelated UniProt lipoprotein FUNCTION block.
