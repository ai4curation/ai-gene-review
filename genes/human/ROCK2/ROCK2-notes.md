# ROCK2 notes

Per-provider deep research was attempted for ROCK1 with `perplexity`, but the local deep-research client reported that only the unavailable `claude_code` provider was installed. This family-slice review therefore uses the fetched UniProt, GOA, Reactome, PAINT and PMID caches as the evidence base.

ROCK2 is the second human ROCK isoform in the PTHR22988 AGC kinase family slice. Manual review should keep isoform-specific ROCK2 rows separate from ROCK1, while retaining the shared RhoA-regulated serine/threonine kinase activity and actomyosin/cytoskeleton outputs that both paralogs support.

## Curation summary

The completed review keeps ROCK2's serine/threonine kinase rows, Rho-dependent kinase and signaling rows, direct actomyosin and cytoskeletal outputs, and supported nuclear, centrosomal, cytoplasmic and plasma-membrane localization rows. Broad protein-binding rows were removed under the protein-binding policy, the HCV perturbation row was marked as over-annotated, and amyloid, endothelial-barrier and other context rows without direct accessible support for the exact human ROCK2 claim were left `UNDECIDED`.

## 2026-11-28 follow-up

- PMID:24305806 full text from PMC3850036 contains the BACE1 peptide kinase assay that is missing from the local abstract-only cache: "synthetic peptides comprising BACE1 amino acids 485-501 were incubated in the presence or absence of recombinant ROCK2 protein"; LC-MS/MS then "indicated that ROCK2 can phosphorylate BACE1 S498." This supports retaining the BACE1 `GO:0002020` IPI row as a non-core protease-substrate contact.

## Matrix stiffness and ROCK2

Htwe et al. compared soft and stiff gelatin methacryloyl hydrogels. The pathway inhibitor attenuated the stiffness response [source: PMID:28225294 "attenuates stiffness-induced αSMA expression and fiber assembly in myofibroblasts"]. On stiff matrix, loss of ROCK2 enhanced αSMA expression and thick fiber assembly despite the decrease observed with pathway inhibition [source: PMID:28225294 "the absence of one isoform (particularly ROCK2) exaggerated αSMA expression and led to thick fiber assembly"].

In SCC-61 carcinoma cells, Jerrell and Parekh varied gel stiffness and measured two phosphorylation readouts (Figure 3) [source: PMID:26826790 "both pMLC and pLIMK levels increased with matrix rigidity"]. ROCK2 depletion preserved traction on soft gel (Figure 1) but reduced LIM kinase phosphorylation on glass (Figure 4D) [source: PMID:26826790 "pLIMK average intensity levels were significantly decreased with ROCK2 but not ROCK1 KD in SCC-61 cells"]. The kinase-depletion assays used fixed substrates, so they leave open how the size of the ROCK2 effect changes across stiffnesses.

The human MAPK3 GOA record (P27361, PMID:19593445, IEP) assigns GO:0071260 to a downstream kinase. A separate shear-flow example is human GAB1. In endothelial cells, GAB1 transmits a signal downstream of a flow-sensitive PECAM1 complex [source: PMID:26706435 "flow-stimulated Gab1 (Grb2-associated binder-1) tyrosine phosphorylation mediates eNOS activation in ECs"]. The ROCK annotation uses the same process term for a downstream contribution to the response to matrix stiffness.
