# TPD52 notes

Manual literature synthesis for the PTHR19307 family after the configured
Falcon and Perplexity-lite deep-research providers were unavailable.

## Cached GOA papers

- PMID:9484778 reports the original human D52/D53/D54 interaction analysis.
  Its abstract says paired D52-like constructs interacted in homo- and
  heteromeric fashions through their predicted coiled-coil domains, which
  supports `GO:0042803 protein homodimerization activity` and generic family
  assembly, but not separate bare `GO:0005515 protein binding` rows.
- PMID:15576473 is abstract-only. The abstract identifies TPD52 as the B28p
  28-kDa B-cell/plasma-cell antigen and reports Ca(2+)-dependent association
  with annexin VI in Thiel myeloma cells. That is usable for the TPD52-annexin
  VI interaction and a vesicle/secretion lead, but not proof that TPD52 binds
  calcium directly or executes plasma-cell secretion.
- PMID:8632896 is abstract-only and describes cloning/expression of N8/TPD52.
  Its embryonic and adult tissue expression pattern supports only a development
  lead, not direct participation in anatomical structure morphogenesis.
- PMID:10942595 is abstract-only and describes a PROLOC localization pilot
  that found several structures, including ER, but the abstract does not name
  TPD52 or show an ER-residence assay.
- PMID:16112108 is abstract-only and is primarily a TPD52L1/D53 G2/M paper;
  the abstract mentions D52 overexpression causing multinucleation but does not
  state the TPD52 cytoplasm or perinuclear localization assay.

## Curation decisions

- Keep homodimerization as the clearest specific molecular function.
- Remove every bare `GO:0005515` row as uninformative while preserving each
  GOA row and its `supporting_entities` list.
- Leave direct calcium binding, ER, and the D53-paper TPD52 localization rows
  undecided because the cached records do not expose the figure-level evidence.
- Treat B-cell differentiation, anatomical morphogenesis, secretion and synapse
  calls as over-annotated relative to the cached evidence.
