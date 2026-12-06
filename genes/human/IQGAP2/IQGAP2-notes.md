# IQGAP2 curation notes

## Evidence scope

`just deep-research-openai human IQGAP2` was skipped after the IQGAP1 attempt showed that the configured deep-research provider was unavailable locally. I used the cached IQGAP2 UniProt/GOA records, Reactome entries, and primary PMID caches.

## Key decisions

- IQGAP2 keeps the core IQGAP activities that are supported directly or by curated family Reactome/PAINT evidence: active CDC42/RAC binding without GAP activation, F-actin binding, calmodulin binding, and PtdInsP3 binding.
- The generic `GO:0003779` actin binding row is refined to `GO:0051015` because the platelet/COS1 paper localizes IQGAP2 with F-actin and the family mechanism is filament binding through the CH domain.
- The platelet thrombin/Arp2/3/filopodium/lamellipodium rows are supported but context-specific and therefore non-core.
- The fungal contractile-ring IBA and several electronic compartment transfers are treated as over-propagation onto a mammalian cytosolic Rho/F-actin scaffold.
- The cached IQGAP2 sources support a cytosolic/plasma-membrane Rho-effector with F-actin, calmodulin, PtdInsP3, and platelet Arp2/3 evidence; they do not directly place IQGAP2 at microvilli, secretory-granule membranes, generic leading edges, or generic plasma-membrane-bounded projections.
