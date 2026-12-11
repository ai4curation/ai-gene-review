# BLMH notes

## 2026-12-10 manual review

Deep research could not be generated for BLMH in this checkout: `just deep-research-falcon human BLMH --fallback perplexity-lite` failed because neither the falcon nor the perplexity provider was available. This review therefore used the seeded GOA rows, the UniProt record, Reactome records, the PTHR10363 PAINT slice, and the cached primary-paper abstracts or full texts.

Human BLMH is well supported as a soluble C1B-family cysteine aminopeptidase. The 1996 cloning paper expressed human BLMH in Sf9 cells and reported that the recombinant 52 kDa protein forms a 310 kDa hexamer and acts strictly as a broad-specificity aminopeptidase [PMID:8639621]. A 1998 human BLMH domain paper additionally reported intrinsic endopeptidase activity on artificial substrates and tied oligomerization to the C terminus [PMID:9485374]. In contrast, the older carboxypeptidase row cites the yeast Gal6 paper, where Gal6 acts as a carboxypeptidase on its own C terminus while converting itself to an aminopeptidase and peptide ligase [PMID:9546396]. I kept human cysteine-type endopeptidase activity as non-core on the direct human paper but marked the yeast carboxypeptidase extrapolation as over-annotated.

The 2006 homocysteine paper is important because it directly changes the interpretation of the yeast-seeded `GO:0043418` IBA row. It purified an intracellular Hcy-thiolactonase from human placenta and identified it as human BLMH, and recombinant hBLH and yeast yBLH both reproduced Hcy-thiolactonase activity [PMID:16769724]. That means the PAINT term should not simply be removed from human BLMH, but the root PTHR10363 IBD is too high: the only PAINT seed is yeast LAP3 and bacterial PepC leaves should not inherit an L-homocysteine process.

BLMH also inactivates bleomycin in vitro [PMID:8639621], but that xenobiotic-detoxification process is not the normal cytosolic catalytic flux. The mouse-seeded `GO:0009636` root IBD is therefore retained as a non-core human row and moved in the family review from the bacterial root to the Euarchontoglires BLMH clade that contains the mouse seed and human BLMH leaf.

BLMH physically associates with NUDT12 in a 600 kDa dodecameric complex and is required for NUDT12 localization to discrete cytoplasmic granules distinct from P-bodies [PMID:31875550]. The direct NUDT12 IPI row is still a bare `GO:0005515` protein-binding assertion and was removed under the project protein-binding policy; the NUDT12 observation is instead recorded in the description and in the knowledge gap that asks whether BLMH contributes catalysis or scaffolding to that granule-localization mechanism.

No production GO-CAM in `gocams/index.tsv` names BLMH/Q13867, and the BLMH-NUDT12 observation is a two-protein surveillance complex without a production GO-CAM to extend here. I therefore skipped module and GO-CAM review files for this family PR.
