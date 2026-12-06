# BGLAP notes

## 2026-12-06

### Fetch and deep-research receipt

- Seeded the human BGLAP review with `just fetch-gene human BGLAP`, regenerated the
  PANTHER phylo extract after caching the PTHR14235 PAINT slice, and confirmed
  `just paint-losses human BGLAP` reports no IRD or IKR loss on the human lineage.
- Automated deep research did not produce a local report. Falcon failed because
  `templates/gene_research_go_focused.md` was missing from the sparse checkout,
  and the `perplexity-lite` fallback failed because the provider was unavailable
  in this runtime. I therefore limited the review to the fetched UniProt,
  QuickGO, PANTHER/PAINT, Reactome, GO-CAM, and cached publication records.
- Human BGLAP is the only reviewed Homo sapiens member in PTHR14235; the PANTHER
  family has one official subfamily, `PTHR14235:SF0` OSTEOCALCIN.

### Curation decisions

- The directly supported core is the carboxylated, secreted bone-matrix form of
  osteocalcin. Poser et al. isolated the human gamma-carboxyglutamate-containing
  protein from demineralized bone [PMID:6967872, "The gamma-carboxyglutamate-containing
  protein from human bone has been isolated from proteins released upon
  demineralization of bone"], and UniProt curates the mature protein as secreted
  and apatite/calcium-binding.
- The mouse endocrine functions of undercarboxylated osteocalcin are plausible
  by similarity but were kept non-core. Oury et al. show mouse osteocalcin
  crosses the blood-brain barrier and influences monoamine and GABA synthesis
  [PMID:24074871, "the osteoblast-derived hormone osteocalcin crosses the
  blood-brain barrier"], but that text supports synthesis/behavioral endpoints,
  not the GOA `GO:0001956` neurotransmitter secretion rows.
- The older Ensembl Compara response-to-stimulus rows were marked
  `MARK_AS_OVER_ANNOTATED`. They mostly read Bglap expression in rat osteoblast
  contexts as if the mature secreted osteocalcin protein executes a response to
  zinc, estrogen, glucocorticoid, M-CSF, and similar stimuli.
- The Reactome ER-lumen and Golgi-lumen rows were marked
  `MARK_AS_OVER_ANNOTATED` rather than kept as BGLAP locations: Reactome models
  pro-osteocalcin gamma-carboxylation by GGCX in the ER, transport to the Golgi,
  and Furin cleavage in the Golgi, all transient processing of a secreted
  precursor rather than a stable subcellular residence.
- Two production GO-CAMs mention BGLAP. `645d887900000758` is the human
  osteocalcin/GPR158 brain-development model and uses the same mouse-by-similarity
  endocrine evidence kept here as non-core. `693b3c0900005183` is a broader
  SMAD6/SMURF1/RUNX2 osteoblast-differentiation model whose BGLAP activity rests
  on the GO:0001649 IBA row that this review marks over-annotated; no new
  module or full GO-CAM review was added because both models are pathway-wide
  models outside the one-member PTHR14235 family.
