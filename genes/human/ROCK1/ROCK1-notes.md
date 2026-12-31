# ROCK1 notes

Per-provider deep research was attempted with `perplexity`, but the local deep-research client reported that only the unavailable `claude_code` provider was installed. This review therefore uses the fetched UniProt, GOA, Reactome, PAINT and PMID caches as the evidence base.

ROCK1 is the first human ROCK isoform in the PTHR22988 AGC kinase family slice. Manual review should prioritize its core RhoA-regulated serine/threonine kinase activity, contractile actin cytoskeleton outputs, and the many high-throughput protein-binding and localization rows that need to stay distinct by evidence row and WITH/FROM where present.

## Curation summary

The completed review keeps ROCK1's Rho-dependent serine/threonine kinase activity, direct actin/actomyosin/stress-fiber outputs, and experimentally supported Golgi, ruffle, bleb, plasma-membrane and cytoskeletal pools. Generic protein-binding rows were removed unless the row named RHOA and could be refined to small GTPase binding. Reactome cytosol rows and phenotype-specific rows whose cached summaries did not directly support the exact ROCK1 assertion were left `UNDECIDED` rather than promoted from incomplete evidence.

## Matrix stiffness and ROCK1

Htwe et al. compared soft and stiff gelatin methacryloyl hydrogels. The pathway inhibitor attenuated the stiffness response [source: PMID:28225294 "attenuates stiffness-induced αSMA expression and fiber assembly in myofibroblasts"]. ROCK1 depletion reduced αSMA expression on soft matrix. On stiff matrix, single knockdown did not lower expression, and complete loss of fiber assembly required combined depletion [source: PMID:28225294 "complete loss of αSMA fiber assembly was seen only in the absence of both ROCK isoforms"].

In SCC-61 carcinoma cells, Jerrell and Parekh varied gel stiffness and measured two phosphorylation readouts (Figure 3) [source: PMID:26826790 "both pMLC and pLIMK levels increased with matrix rigidity"]. ROCK1 depletion reduced traction on soft gel (Figure 1) and myosin light chain phosphorylation on glass (Figure 4B) [source: PMID:26826790 "pMLC average intensity levels were significantly decreased with ROCK1 but not ROCK2 KD in SCC-61 cells"]. The kinase-depletion assays used fixed substrates, so they leave open how the size of the ROCK1 effect changes across stiffnesses.

The human MAPK3 GOA record (P27361, PMID:19593445, IEP) assigns GO:0071260 to a downstream kinase. A separate shear-flow example is human GAB1. In endothelial cells, GAB1 transmits a signal downstream of a flow-sensitive PECAM1 complex [source: PMID:26706435 "flow-stimulated Gab1 (Grb2-associated binder-1) tyrosine phosphorylation mediates eNOS activation in ECs"]. The ROCK annotation uses the same process term for a downstream contribution to the response to matrix stiffness.
