# ROCK2 notes

Per-provider deep research was attempted for ROCK1 with `perplexity`, but the local deep-research client reported that only the unavailable `claude_code` provider was installed. This family-slice review therefore uses the fetched UniProt, GOA, Reactome, PAINT and PMID caches as the evidence base.

ROCK2 is the second human ROCK isoform in the PTHR22988 AGC kinase family slice. Manual review should keep isoform-specific ROCK2 rows separate from ROCK1, while retaining the shared RhoA-regulated serine/threonine kinase activity and actomyosin/cytoskeleton outputs that both paralogs support.

## Curation summary

The completed review keeps ROCK2's serine/threonine kinase rows, Rho-dependent kinase and signaling rows, direct actomyosin and cytoskeletal outputs, and supported nuclear, centrosomal, cytoplasmic and plasma-membrane localization rows. Broad protein-binding rows were removed under the protein-binding policy, the HCV perturbation row was marked as over-annotated, and amyloid, endothelial-barrier and other context rows without direct accessible support for the exact human ROCK2 claim were left `UNDECIDED`.

## 2026-11-28 follow-up

- PMID:24305806 full text from PMC3850036 contains the BACE1 peptide kinase assay that is missing from the local abstract-only cache: "synthetic peptides comprising BACE1 amino acids 485-501 were incubated in the presence or absence of recombinant ROCK2 protein"; LC-MS/MS then "indicated that ROCK2 can phosphorylate BACE1 S498." This supports retaining the BACE1 `GO:0002020` IPI row as a non-core protease-substrate contact.

## Matrix stiffness and ROCK2

Htwe et al. compared soft and stiff gelatin methacryloyl hydrogels. The pathway inhibitor attenuated the stiffness response [source: PMID:28225294 "attenuates stiffness-induced αSMA expression and fiber assembly in myofibroblasts"]. On stiff matrix, loss of ROCK2 enhanced αSMA expression and thick fiber assembly despite the decrease observed with pathway inhibition [source: PMID:28225294 "the absence of one isoform (particularly ROCK2) exaggerated αSMA expression and led to thick fiber assembly"].

Jerrell and Parekh varied gel rigidity for the whole-cell phosphorylation measurement in SCC-61 cells (Figure 3E), then examined isoform-specific knockdown on glass (Figure 4). The distinction between protrusions matters. The local phosphorylated LIM kinase signal fell after ROCK2 depletion alone at non-degrading invadopodia, and after depletion of either isoform at actively degrading invadopodia. Figure 4 therefore locates a ROCK2-dependent signaling step but does not measure its stiffness dependence.
[source: PMID:26826790 "Furthermore, using line scans at invadopodia (vertical red lines in Figure 4C), pLIMK maximum intensity values at non-degrading invadopodia (white arrows and outlined insets in Figure 4C) were found to be reduced by ROCK2 but not ROCK1 KD (Figure 4E)."] [source: PMID:26826790 "However, pLIMK maximum intensity values at actively degrading invadopodia (yellow arrows and outlined insets in Figure 4C) were similarly decreased for both ROCK1 and ROCK2 KDs (Figure 4F)."]

The traction assay provides a different readout. ROCK2 depletion preserved traction on soft gel. [source: PMID:26826790 "Traction force microscopy was performed on NTC and KD cells cultured overnight on soft PAAs (Figure 1C) to measure actomyosin contractility [40]."] [source: PMID:26826790 "Interestingly, we found that only ROCK1 KD led to a decrease in traction forces (Figure 1D), while KDs of ROCK2 (Figure 1E) and MLCK (Figure 1F) had no effect on cellular force generation."]

The IMP annotation rests on the single ROCK2 knockdown across matrix conditions in the fibroblast study. Joint depletion establishes a distinct fiber-assembly phenotype. The MRC-5 methods passage still needs a repository-verifiable copy.

QuickGO exact-term queries for human GO:0071260 (2026-12-31) returned GAB1 (Q13480, TAS) and PTPN11 (Q06124, IMP) from the endothelial shear study. Both are precedents for participation by downstream signaling proteins. [source: PMID:26706435 "As shown in Figure 3A–3D, SHP2 siRNA almost abrogated both flow- and HGF-induced Gab1 Y627 phosphorylation."]

Human ROCK1 (Q13464) and ROCK2 (O75116) have no imported exact hit. MAPK3 (P27361) has an IEP hit, but its cited prostate cancer paper uses total ERK as the loading control. That experiment does not establish a mechanical response. [source: PMID:19593445 "Expression of total ERK was used as loading control."]

## ROCK2 in cytoplasmic Staufen RNA granules

Villacé et al. identified ROCK2 in their affinity-purified preparation from human HEK293T cells. The affinity tag was on hStaufen. [source: PMID:15121898 "As a first step for this information-driven strategy we chose to express a TAP-tagged hStaufen protein in HEK293T human cells and use the tag as a handle to purify intracellular hStaufen complexes."]

Table 1 lists the identification by mass spectrometry and gives the ROCK2 accession and score. The last two columns are western blot and confocal immunofluorescence, respectively. Both are marked NT for ROCK2. [source: PMID:15121898 "ρ-Associated protein kinase II | gi|4759044 | + (74) | NT | NT"] (Table 1)

The IDA supports a non-core granule location. Co-purification leaves open how ROCK2 associates with the complex and whether it acts there. The neuroblast imaging of other granule components does not localize ROCK2 in dendrites.
