# DDO review notes

## Core function

DDO encodes human D-aspartate oxidase, a FAD-dependent flavoenzyme that
oxidatively deaminates acidic D-amino acids. The main core reaction is
peroxisomal D-aspartate oxidation to oxaloacetate, ammonium and hydrogen
peroxide; D-glutamate oxidation is a real but lower-priority activity captured
as non-core. The protein is paralogous to DAO but differs in substrate scope:
DDO is selective for acidic D-amino acids, whereas DAO handles neutral and basic
D-amino acids such as D-serine.

PMID:9163533 cloned the two human DDO mRNA products and showed that the DDO-1
protein selectively oxidizes D-aspartate and N-methyl-D-aspartate. Later work
on purified human DDO and the 2023 regulation study confirm D-aspartate oxidase
activity, FAD binding and the peroxisomal/cytosolic life cycle.

## Locations

Human DDO has a C-terminal SNL peroxisome-targeting signal that binds PEX5 and
directs import into the peroxisomal matrix. Direct localization evidence and
Reactome place the active enzyme in the peroxisomal matrix; the root
peroxisome rows are retained under the organelle policy because the
subcompartment is also accepted. The cytosol is kept as a non-core transient
location during the import/regulatory interval described in the DDO/pLG72 work.

## Over-annotations

- GO:0010646 regulation of cell communication and GO:0050877 nervous system
  process come from rodent neurobehavioral phenotypes. DDO degrades the NMDA
  receptor agonist D-aspartate, but these broad process rows are phenotypic
  over-annotations rather than direct gene-product work.
- The InterPro GO:0003884 D-amino-acid oxidase activity mapping is broad but
  true for DDO. The review keeps the more specific D-aspartate oxidase activity
  rows as core and marks the generic InterPro2GO row as too general.
