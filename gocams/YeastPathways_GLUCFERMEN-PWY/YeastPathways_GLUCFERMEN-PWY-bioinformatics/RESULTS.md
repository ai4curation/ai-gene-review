# GO-CAM YeastPathways_GLUCFERMEN-PWY compared with yeast genome-scale metabolic models

Run `uv run python gem_compartments.py [CACHE_DIR]` to regenerate
`gem_compartments.md`. The script downloads iMM904 (BiGG) and yeast-GEM (tag
v9.1.1) into a cache outside the repository; the models are not committed. It
uses the same model sources as the YeastPathways_PWY-5177 and
YeastPathways_YEAST-FAO-PWY comparisons. The PFK complex is listed through its
subunits PFK1 and PFK2.

## Question

The GO-CAM places all 34 glucose fermentation activities in the cytosol and
includes fructose-1,6-bisphosphatase (FBP1) running from fructose 6-phosphate
to fructose 1,6-bisphosphate. Where do the two curated reconstructions put
these gene products, and which way do they run FBP1?

## Findings (from gem_compartments.md)

1. **The glycolytic, pyruvate decarboxylase and main alcohol dehydrogenase
   reactions are cytosolic in both models**: HXK1, HXK2, GLK1, PGI1, PFK1/PFK2,
   FBA1, TPI1, TDH1-3, PGK1, GPM1, ENO1/2, CDC19, PYK2, PDC1/5/6, ADH1, ADH2,
   ADH5, ALD2 and ALD6.
2. **ADH3 is mitochondrial in both models** (all reactions in [m]), matching
   its experimental matrix location and its gene review.
3. **ADH4 is placed differently**: mitochondrion in yeast-GEM, cytosol in
   iMM904, which mirrors the unresolved location in its gene review.
4. **ALD4 and ALD5 are mostly mitochondrial**: all reactions in [m] in iMM904;
   in yeast-GEM 5 of 9 (ALD4) and 2 of 3 (ALD5) are in [m], the rest in [c].
5. **FBP1 runs as forward-only hydrolysis in both models**: fructose
   1,6-bisphosphate + H2O -> fructose 6-phosphate + phosphate (iMM904 FBP,
   yeast-GEM r_0449). The GO-CAM draws the reverse, which is the
   phosphofructokinase direction.

## Interpretation

Both reconstructions agree with the gene reviews: the core fermentation
enzymes are cytosolic, ADH3 and the ALD4/ALD5 pair are mitochondrial, ADH4 is
unresolved, and fructose-1,6-bisphosphatase is an irreversible gluconeogenic
hydrolase that cannot run the F6P -> F16BP step the GO-CAM assigns it.

Limitations: genes are matched by locus in the GPR string; a reaction's
compartments are those of its metabolites. Counts include every reaction the
gene enables, not only those of this pathway.
