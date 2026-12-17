# IQGAP2 curation notes

## Evidence scope

`just deep-research-openai human IQGAP2` was skipped after the IQGAP1 attempt showed that the configured deep-research provider was unavailable locally. I used the cached IQGAP2 UniProt/GOA records, Reactome entries, and primary PMID caches.

## Key decisions

- IQGAP2 keeps the core IQGAP activities that are supported directly or by curated family Reactome/PAINT evidence: small-GTPase binding without GAP activation, F-actin binding, calmodulin binding, and PtdInsP3 binding. The review keeps IQGAP2 at the broader `GO:0031267` small GTPase binding term because primary PMID:8756646 reports nucleotide-independent Cdc42/Rac1 binding, while UniProt and Reactome describe binding to activated/GTP-bound RAC1 and CDC42.
- The generic `GO:0003779` actin binding row is refined to `GO:0051015` because the platelet/COS1 paper localizes IQGAP2 with F-actin and the family mechanism is filament binding through the CH domain.
- The platelet thrombin/Arp2/3/filopodium/lamellipodium rows are supported but context-specific and therefore non-core.
- The fungal contractile-ring IBA is treated as over-propagation onto a mammalian cytosolic Rho/F-actin scaffold.
- The cached platelet and COS1-cell data support IQGAP2 in filopodia and lamellipodia; microvillus and microtubule electronic transfers remain `UNDECIDED`.
