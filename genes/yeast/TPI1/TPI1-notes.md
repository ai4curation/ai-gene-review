# TPI1 notes (P00942, YDR050C)

- Sole triose-phosphate isomerase in S. cerevisiae, EC 5.3.1.1 [source: file:yeast/TPI1/TPI1-uniprot.txt "Reaction=D-glyceraldehyde 3-phosphate = dihydroxyacetone phosphate;"]; homodimer [source: file:yeast/TPI1/TPI1-uniprot.txt "SUBUNIT: Homodimer."].
- Glycolysis and gluconeogenesis pathway assignments [source: file:yeast/TPI1/TPI1-uniprot.txt "PATHWAY: Carbohydrate biosynthesis; gluconeogenesis."].
- Null phenotype [source: PMID:11329176 "The Deltatpi1 null mutant was unable to grow on glucose as the sole carbon source."]; DHAP accumulation and switch to glycerol [source: PMID:11329176 "causes an accumulation of only one of the two trioses, dihydroxyacetone phosphate, and this produces a shift in the final product of glucose catabolism from ethanol to glycerol"].
- Purified yeast TIM "Triosephosphate isomerase from yeast." (PMID:236471) (title only cached).
- Cytosolic GFP signal [source: PMID:27385335 "exhibited a very prominent cytosolic distribution"].
- Mitochondrial/PM detections are HTP proteomics or peripheral association [source: PMID:16962558 "all glycolytic enzymes are associated with mitochondria in yeast"].

Decisions: ACCEPT activity, glycolysis, gluconeogenesis, cytoplasm/cytosol; REMOVE bifid shunt RCA; MODIFY obsolete GO:0061620 -> GO:0006096; KEEP_AS_NON_CORE GAP biosynthetic process (IBA, step-level and direction-specific), mitochondrion, plasma membrane.
